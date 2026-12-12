// The game rules, world generator, AI, saves and recipient views come directly
// from the pinned server. This adapter narrows its entry points to one game.
import { randomBytes } from 'node:crypto';
import { once } from 'node:events';
import { readFileSync, writeFileSync } from 'node:fs';
import { isIPv4 } from 'node:net';
import { deflateSync } from 'node:zlib';
import { WebSocketServer } from 'ws';
import { listSaves } from './server/saves.js';

const [address, invite, kind, size] = process.argv.slice(2);
const solo = kind === 'solo';
const world = kind !== 'conquest3';
const limit = kind === 'trio' || !world ? 3 : 2;
const [a, b] = (address || '').split('.').map(Number);
const lan = a === 10 || (a === 172 && b >= 16 && b <= 31) ||
  (a === 192 && b === 168) || (a === 100 && b >= 64 && b <= 127);
if (!isIPv4(address) || (address !== '127.0.0.1' && (solo || !lan)) ||
    !/^[0-9a-f]{12}$/.test(invite) || !['solo', 'duo', 'trio', 'conquest3'].includes(kind) ||
    !['huge', 'massive'].includes(size) || !process.env.SAVES_DIR) {
  throw new Error('Invalid private game launch settings');
}

// The reference module starts a web server on import. Close it on loopback
// before opening the game socket. The public lobby, editor and static files
// are never served on the host's network.
Object.assign(process.env, {
  HOST: '127.0.0.1', PORT: '0', WW2_SHARDS: '1', MAX_ROOMS: '1',
  EDIT_PASSWORD: randomBytes(32).toString('hex'), PUBLIC_URL: (world ? 'tc1://world/' : 'tc1://conquest3/') + invite,
});
const { server, rooms, wss, mapFiles } = await import('./server.js');
server.removeAllListeners('request');
server.removeAllListeners('upgrade');
if (!server.listening) await once(server, 'listening');
await new Promise(resolve => server.close(resolve));

// Filter both the lobby list and the server's map selection check. The maps
// are immutable in a package. Three Islands is withheld pending a renderer fix.
if (!world) {
  const files = (await mapFiles.list()).filter(f => f.endsWith('.json') && f !== 'three-islands.json');
  const allowed = files.filter(f => {
    const map = JSON.parse(readFileSync(new URL('./maps/' + f, import.meta.url)));
    return map.spawns.filter(s => !s.assault).length >= limit;
  });
  mapFiles.list = async () => allowed;
}

// The random invite is valid only for this process. Separate stable save
// collections let the host resume a campaign after creating a fresh invite.
const code = world ? 'world' + kind : 'conquest3';
const room = {
  code, listed: false, title: world ? 'World Conquest' : 'Conquest', players: [], spectators: [],
  state: 'lobby', game: null, mode: world ? 'world' : 'conquest', worldSize: size, defenderTeam: 0,
  matchId: 0, mapName: 'default', mapSpawns: world ? [] : JSON.parse(await mapFiles.read('default')).spawns,
};
if (world && process.env.TC_WORLD_SEED) room.worldSeed = Number(process.env.TC_WORLD_SEED) >>> 0;
rooms.set(code, room);

const hostOnly = new Set(['start', 'restart', 'end', 'pause', 'resume', 'save', 'loadSave', 'worldSize', 'weather', 'map', 'team']);
const blocked = new Set(['mode', 'army', 'sandbox', 'handAi', 'leave', 'spectate', 'sit', 'defender',
  ...(world ? ['map'] : ['save', 'loadSave', 'worldSize'])]);
const aiSettings = new Set(['addAi', 'kick', 'level']);
const ready = () => room.players.length === limit && room.players.every((p, slot) =>
  !!p.ai === (solo && slot === 1) && (p.ai || p.ws?.readyState === 1));
// During a live match only the original token can recover a seat. Across a
// fresh invitation the reference falls back to join order. Put the two
// guests in their saved order when their distinct names match exactly.
function campaignOrder(id) {
  if (kind !== 'trio' || room.state !== 'lobby') return room.players;
  const names = listSaves(process.env.SAVES_DIR, code).find(save => save.id === id)?.names;
  const [owner, a, b] = room.players;
  return names?.length === 3 && a.name !== b.name && a.name === names[2] && b.name === names[1]
    ? [owner, b, a] : room.players;
}
const sockets = new WebSocketServer({ host: address, port: 0, path: '/ws', maxPayload: 16384 });
let loading = false, finalWorld;
// An explored start and the final reveal can exceed both decoder limits.
// Compress only this recipient's terrain, after the server has applied fog.
// Keep units, held-set hashes, tick and the fog delta in their original form.
function compactTerrain(data) {
  const frame = JSON.parse(data);
  if (!['start', 's'].includes(frame.t) || !Array.isArray(frame.cells)) return data;
  const terrain = { cells: frame.cells };
  delete frame.cells;
  if (frame.t === 'start') {
    for (const key of ['materials', 'groundMaterials']) {
      terrain[key] = frame.map.layers[key];
      delete frame.map.layers[key];
    }
  }
  const raw = Buffer.from(JSON.stringify(terrain));
  frame.tcTerrain = { bytes: raw.length, zlib: deflateSync(raw, { level: 1 }).toString('base64') };
  return JSON.stringify(frame);
}
function announcePreparation(phase) {
  // Give every commander feedback before synchronous world generation.
  // Never broadcast save IDs or the host's file names.
  const message = JSON.stringify({ t: 'preparing', phase });
  for (const p of room.players) if (p.ws?.readyState === 1) p.ws.send(message);
}
sockets.on('connection', (ws, req) => {
  ws.on('error', () => ws.terminate());
  if (req.url !== '/ws?room=' + invite) return ws.close(1008, 'incorrect invite');
  const helloTimer = setTimeout(() => ws.terminate(), 10000);
  ws.once('close', () => clearTimeout(helloTimer));
  // Keep the original reference connection and close handlers. Interpose on
  // incoming messages so an extra connection never becomes a spectator.
  wss.emit('connection', ws, { url: '/ws?room=' + code });
  const handlers = ws.listeners('message');
  if (handlers.length !== 1) return ws.close(1011, 'unsupported server');
  const dispatch = handlers[0];
  ws.off('message', dispatch);
  let joined = false, host = false;
  ws.on('message', async raw => {
    let msg;
    try { msg = JSON.parse(raw); } catch { return; }
    if (!msg || typeof msg.t !== 'string' || ws.readyState !== 1) return;
    if (!joined) {
      if (rooms.get(code) !== room) return ws.close(1008, 'campaign expired');
      if (msg.t !== 'hello' || msg.proto !== 0 || typeof msg.name !== 'string' ||
          typeof msg.token !== 'string' || !/^[a-f0-9]{40}$/.test(msg.token) ||
          msg.listing || msg.role || msg.spectate) return ws.close(1008, 'invalid commander');
      let hostToken;
      try { hostToken = readFileSync(invite + '.host', 'utf8').trim(); }
      catch { return ws.close(1008, 'host not ready'); }
      host = msg.token === hostToken;
      const returning = room.players.some(p => p.token === msg.token);
      if ((!host && (solo || !room.players.some(p => p.token === hostToken))) ||
          (!returning && (room.state !== 'lobby' || room.players.length >= limit || loading))) {
        ws.send(JSON.stringify({ t: 'full', reason: 'seats' }));
        return ws.close(1008, 'roster full');
      }
      const send = ws.send.bind(ws);
      ws.send = (data, ...args) => {
        if (typeof data === 'string') {
          // A guest has no access to the host's other campaigns or save names.
          if (world && room.game?.winner != null && finalWorld?.match !== room.matchId) {
            finalWorld = { match: room.matchId, teams: room.game.world.regions.map(r => r.team) };
          }
          if ((!host || world) && data.includes('"t":"lobby"')) {
            const lobby = JSON.parse(data);
            if (lobby.t === 'lobby') {
              if (!host) Object.assign(lobby, { saves: [], amHost: false, host: 0 });
              // The story's points timeline counts ordinary capture points.
              // Preserve the region tally for the report after a full reveal.
              if (lobby.result?.winner != null && finalWorld?.match === room.matchId) {
                lobby.result.regionTeams = finalWorld.teams;
              }
              data = JSON.stringify(lobby);
            }
          }
          if (world && data.length >= 12 * 1024 * 1024) data = compactTerrain(data);
        }
        return send(data, ...args);
      };
      clearTimeout(helloTimer);
      joined = true;
    } else {
      if (msg.t === 'hello' || blocked.has(msg.t) || (hostOnly.has(msg.t) && !host)) return;
      if (aiSettings.has(msg.t) && (!solo || !host || (msg.t === 'addAi' && room.players.length >= limit))) return;
      if (msg.t === 'team' && (limit !== 3 || !Number.isInteger(msg.v) || msg.v < 0 || msg.v >= limit)) return;
      if (msg.t === 'faction' && !solo && room.players[msg.slot]?.ws !== ws) return;
      if (loading && msg.t !== 'ping') return;
      if (msg.t === 'loadSave' && (room.state !== 'lobby' || room.starting)) {
        return ws.send(JSON.stringify({ t: 'deny', cmd: msg.t, reason: 'started' }));
      }
      const start = msg.t === 'start' || msg.t === 'restart';
      if ((start || (msg.t === 'loadSave' && !solo)) && !ready()) {
        return ws.send(JSON.stringify({ t: 'deny', cmd: msg.t, reason: 'seats' }));
      }
      if (start && new Set(room.players.map(p => p.team)).size < 2) {
        return ws.send(JSON.stringify({ t: 'deny', cmd: msg.t, reason: 'teams' }));
      }
    }
    const isLoad = msg.t === 'loadSave';
    const preparing = world && host && room.state === 'lobby' && (isLoad || msg.t === 'start');
    if (preparing) announcePreparation(isLoad ? 'restore' : 'generate');
    const previous = room.players;
    const restoring = isLoad ? {} : null;
    try {
      if (isLoad) {
        // Use the same tick barrier as a new match. beginMatch awaits the
        // lobby before pausing and sending each player's restored start.
        loading = true;
        room.starting = restoring;
        room.players = campaignOrder(msg.id);
      }
      await dispatch(raw);
    }
    catch (error) { console.error('Private game command failed', error); ws.close(1011, 'command failed'); }
    finally {
      if (preparing && room.state === 'lobby') announcePreparation('idle');
      if (isLoad) {
        if (room.starting === restoring) room.starting = null;
        if (room.state === 'lobby') room.players = previous;
        loading = false;
      }
    }
  });
});
await once(sockets, 'listening');
// Descriptor 3 is a private, short readiness file read by the game.
writeFileSync(3, 'LISTENING http://' + address + ':' + sockets.address().port + '\n');
