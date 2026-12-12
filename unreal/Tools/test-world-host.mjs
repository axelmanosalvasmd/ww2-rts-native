// Run with TC_WORLD_PACKAGE pointing to a staged Linux package and TMPDIR
// pointing to scratch. Only the packaged server and its dependencies are used.
import test from 'node:test';
import assert from 'node:assert/strict';
import { spawn } from 'node:child_process';
import { once } from 'node:events';
import { mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import { tmpdir } from 'node:os';
import { join, resolve } from 'node:path';
import { setTimeout as delay } from 'node:timers/promises';
import { pathToFileURL } from 'node:url';
import { inflateSync } from 'node:zlib';

const pkg = resolve(process.env.TC_WORLD_PACKAGE);
const WebSocket = createRequire(join(pkg, 'World/world-host.mjs'))('ws');
const token = i => i.toString(16).padStart(40, '0');

async function launch(t, home, kind, invite, size = 'huge') {
  const run = mkdtempSync(join(home, 'run-'));
  const path = ext => join(run, invite + '.' + ext);
  writeFileSync(path('host'), token(1), { mode: 0o600 });
  const serve = { solo: '--serve-world-solo', duo: '--serve-world', trio: '--serve-world-trio', conquest3: '--serve-conquest-trio' };
  const proc = spawn(join(pkg, 'play.sh'), [serve[kind], '127.0.0.1', invite], {
    cwd: run,
    env: { ...process.env, TC_USER_DIR: home, TC_PRIVATE_RUN: run, TC_WORLD_SIZE: size, TC_WORLD_SEED: '3936341' },
    stdio: 'inherit',
  });
  const sockets = new Set();
  const done = once(proc, 'exit');
  const stop = async () => {
    for (const socket of sockets) socket.terminate();
    if (proc.exitCode === null && proc.signalCode === null) proc.kill();
    await done;
  };
  t.after(stop);
  const read = ext => {
    try { return readFileSync(path(ext), 'utf8'); }
    catch (err) { if (err.code === 'ENOENT') return ''; throw err; }
  };
  let port;
  for (let i = 0; i < 500; ++i) {
    port = /^LISTENING http:\/\/127\.0\.0\.1:(\d+)\n$/.exec(read('log'))?.[1];
    if (port || proc.exitCode !== null || proc.signalCode !== null) break;
    await delay(20);
  }
  assert.ok(port, 'Host did not start. ' + read('console'));
  function connect(id, code = invite, name = 'Player' + id) {
    const socket = new WebSocket('ws://127.0.0.1:' + port + '/ws?room=' + code);
    sockets.add(socket);
    const queue = [], pending = [];
    const send = (t, props) => socket.send(JSON.stringify({ t, ...props }));
    const next = (type, predicate = () => true) => new Promise((resolve, reject) => {
      const match = msg => (Array.isArray(type) ? type.includes(msg.t) : msg.t === type) && predicate(msg);
      const index = queue.findIndex(match);
      if (index >= 0) return resolve(queue.splice(index, 1)[0]);
      const timer = setTimeout(() => reject(new Error('Waiting for ' + type + '. ' + read('console'))), 20000);
      pending.push({ match, deliver: msg => { clearTimeout(timer); resolve(msg); } });
    });
    function deliver(msg) {
      const index = pending.findIndex(item => item.match(msg));
      if (index >= 0) pending.splice(index, 1)[0].deliver(msg);
      else queue.push(msg);
    }
    socket.on('open', () => send('hello', { name, proto: 0, token: token(id) }));
    socket.on('message', data => {
      const msg = JSON.parse(data);
      if (msg.tcTerrain) msg.wireBytes = data.byteLength;
      deliver(msg);
    });
    socket.on('close', code => { sockets.delete(socket); deliver({ t: 'closed', code }); });
    return { send, next, discard: () => { queue.length = 0; }, close: () => socket.close() };
  }
  return { connect, stop };
}

function checkStart(start, seat, total) {
  assert.equal(start.you, seat);
  assert.equal(start.map.world.total, total);
  assert.equal(start.map.world.size, total === 64 ? 'huge' : 'massive');
  assert.ok(start.spawns[seat] && start.map.spawns[seat]);
  for (const [i, team] of start.teams.entries()) {
    if (team === start.teams[seat]) {
      assert.ok(start.spawns[i] && start.map.spawns[i]);
    } else {
      assert.equal(start.spawns[i], null);
      assert.equal(start.map.spawns[i], null);
    }
  }
  assert.ok(start.fog && start.cells.length > 0 && start.cells.length < start.map.w * start.map.h);
  assert.equal(start.map.world.seed, undefined);
}

test('World campaign seat privacy and persistence', async t => {
  const home = mkdtempSync(join(tmpdir(), 'world-host-'));
  t.after(() => rmSync(home, { recursive: true, force: true }));
  await t.test('two commanders, hidden terrain, reconnect and a new invite after saving', async t => {
    const room = await launch(t, home, 'duo', '0123456789ab');
    assert.equal((await room.connect(3, '012345678900').next('closed')).code, 1008);
    const host = room.connect(1);
    const lobby = await host.next('lobby');
    assert.equal(lobby.amHost, true);
    assert.equal(lobby.listed, false);
    assert.equal(lobby.mode, 'world');
    host.send('start');
    assert.equal((await host.next('deny')).reason, 'seats');
    host.send('addAi');
    const guest = room.connect(2);
    assert.equal((await guest.next('lobby')).you, 1);
    const third = room.connect(3);
    assert.equal((await third.next('full')).reason, 'seats');
    assert.equal((await third.next('closed')).code, 1008);
    guest.send('worldSize', { size: 'massive' });
    guest.send('faction', { slot: 0, v: 2 });
    guest.send('faction', { slot: 1, v: 2 });
    const roster = await host.next('lobby', l => l.players[1]?.faction === 2);
    assert.equal(roster.worldSize, 'huge');
    assert.equal(roster.players[0].faction, 0);
    host.send('start');
    const a = await host.next('start'), b = await guest.next('start');
    checkStart(a, 0, 64);
    checkStart(b, 1, 64);
    assert.notDeepEqual(a.spawn, b.spawn);
    const view = await guest.next('s');
    assert.equal(view.world.goal, 39);
    assert.ok(view.world.regions.length < 64);
    guest.close();
    await host.next('pause', p => p.reason === 'drop' && p.paused);
    const rejoined = room.connect(2);
    const returned = await rejoined.next('start');
    assert.equal(returned.matchId, b.matchId);
    checkStart(returned, 1, 64);
    await rejoined.next('s', s => s.tick > view.tick);
    host.send('pause');
    await host.next('pause', p => p.reason === 'host' && p.paused);
    host.send('save');
    const save = await host.next('saved');
    await host.next('lobby', l => l.saves.some(s => s.id === save.id));
    await room.stop();
    const fresh = await launch(t, home, 'duo', '0123456789cd', 'massive');
    const owner = fresh.connect(1);
    assert.equal((await owner.next('lobby')).saves[0].id, save.id);
    owner.send('loadSave', { id: save.id });
    assert.equal((await owner.next('deny')).reason, 'seats');
    const opponent = fresh.connect(4);
    assert.deepEqual((await opponent.next('lobby')).saves, []);
    owner.send('loadSave', { id: save.id });
    checkStart(await owner.next('start'), 0, 64);
    checkStart(await opponent.next('start'), 1, 64);
    await owner.next('pause', p => p.paused);
    owner.send('resume');
    await opponent.next('s', s => s.tick > view.tick);
  });
  await t.test('solo has separate saves, a single AI and a 128-region map', async t => {
    const room = await launch(t, home, 'solo', '1123456789ab');
    const host = room.connect(1);
    const lobby = await host.next('lobby');
    assert.deepEqual(lobby.saves, []);
    assert.equal((await room.connect(2).next('closed')).code, 1008);
    host.send('worldSize', { size: 'massive' });
    host.send('addAi');
    host.send('addAi');
    host.send('level', { slot: 1, v: 'hard' });
    const roster = await host.next('lobby', l => l.players[1]?.level === 'hard');
    assert.equal(roster.players.length, 2);
    assert.equal(roster.players[1].ai, true);
    host.send('start');
    checkStart(await host.next('start'), 0, 128);
    assert.equal((await host.next('s')).world.goal, 77);
    host.send('save');
    const save = await host.next('saved');
    await room.stop();
    const fresh = await launch(t, home, 'solo', '2123456789ab');
    const owner = fresh.connect(1);
    assert.equal((await owner.next('lobby')).saves[0].id, save.id);
    owner.send('loadSave', { id: save.id });
    checkStart(await owner.next('start'), 0, 128);
    owner.send('resume');
    await owner.next('s', s => s.tick > 0 && s.world.total === 128);
  });
});

async function fillTrio(room, kind) {
  const host = room.connect(1);
  const first = await host.next('lobby');
  assert.equal(first.code, kind);
  assert.equal(first.you, 0);
  assert.equal(first.amHost, true);
  host.send('addAi');
  const second = room.connect(2);
  assert.equal((await second.next('lobby')).you, 1);
  host.send('start');
  assert.equal((await host.next('deny')).reason, 'seats');
  const third = room.connect(3);
  const lobby = await third.next('lobby');
  assert.equal(lobby.you, 2);
  assert.equal(lobby.amHost, false);
  assert.deepEqual(lobby.players.map(p => [p.team, p.ai, p.connected]), [[0, false, true], [1, false, true], [2, false, true]]);
  const extra = room.connect(4);
  assert.equal((await extra.next('full')).reason, 'seats');
  assert.equal((await extra.next('closed')).code, 1008);
  third.send('team', { slot: 2, v: 1 });
  third.send('faction', { slot: 2, v: 0 });
  const changed = await host.next('lobby', l => l.players[2]?.faction === 0);
  assert.equal(changed.players[2].team, 2);
  return [host, second, third];
}

test('three World commanders get separate views, reconnect and resume a campaign', async t => {
  const home = mkdtempSync(join(tmpdir(), 'world-trio-'));
  t.after(() => rmSync(home, { recursive: true, force: true }));
  const room = await launch(t, home, 'trio', '3123456789ab');
  const players = await fillTrio(room, 'worldtrio');
  const [host, second, third] = players;
  host.send('start');
  for (const p of players) assert.deepEqual(await p.next('preparing'), { t: 'preparing', phase: 'generate' });
  const starts = await Promise.all(players.map(p => p.next('start')));
  starts.forEach((start, i) => {
    checkStart(start, i, 64);
    assert.deepEqual(start.teams, [0, 1, 2]);
  });
  assert.equal(new Set(starts.map(s => JSON.stringify(s.spawn))).size, 3);
  const view = await third.next('s');
  third.close();
  await host.next('pause', p => p.reason === 'drop' && p.paused);
  host.send('restart');
  assert.equal((await host.next('deny')).reason, 'seats');
  assert.equal((await room.connect(5).next('full')).reason, 'seats');
  const returned = room.connect(3);
  const rejoined = await returned.next('start');
  assert.equal(rejoined.matchId, starts[2].matchId);
  assert.deepEqual(rejoined.spawn, starts[2].spawn);
  checkStart(rejoined, 2, 64);
  await returned.next('s', s => s.tick > view.tick);
  host.send('save');
  const { id } = await host.next('saved');
  assert.ok(id.startsWith('worldtrio-'));
  await host.next('lobby', l => l.saves.some(s => s.id === id));
  assert.deepEqual((await second.next('lobby', l => l.state === 'play')).saves, []);
  await room.stop();
  const fresh = await launch(t, home, 'trio', '4123456789ab');
  const owner = fresh.connect(1);
  assert.equal((await owner.next('lobby')).saves[0].id, id);
  const next = fresh.connect(6, undefined, 'Player3');
  assert.deepEqual((await next.next('lobby')).saves, []);
  owner.send('loadSave', { id });
  assert.equal((await owner.next('deny')).reason, 'seats');
  const last = fresh.connect(7, undefined, 'Player2');
  assert.equal((await last.next('lobby')).you, 2);
  owner.send('loadSave', { id });
  const crew = [owner, last, next];
  for (const p of crew) assert.deepEqual(await p.next('preparing'), { t: 'preparing', phase: 'restore' });
  const resumed = await Promise.all(crew.map(p => p.next('start')));
  resumed.forEach((start, i) => {
    checkStart(start, i, 64);
    assert.deepEqual(start.spawn, starts[i].spawn);
  });
  await owner.next('pause', p => p.paused);
  owner.send('resume');
  await Promise.all(crew.map(p => p.next('s', s => s.tick > view.tick)));
});

test('two World allies share their discoveries while the third player has a separate view', async t => {
  const home = mkdtempSync(join(tmpdir(), 'world-allies-'));
  t.after(() => rmSync(home, { recursive: true, force: true }));
  const room = await launch(t, home, 'trio', '7123456789ab', 'massive');
  const players = await fillTrio(room, 'worldtrio');
  const [host] = players;
  host.send('team', { slot: 2, v: 0 });
  await host.next('lobby', l => l.players[2]?.team === 0);
  host.send('start');
  const starts = await Promise.all(players.map(p => p.next('start')));
  starts.forEach((start, i) => {
    checkStart(start, i, 128);
    assert.deepEqual(start.teams, [0, 1, 0]);
  });
  assert.deepEqual(starts[0].cells, starts[2].cells);
  const views = await Promise.all(players.map(p => p.next('s')));
  assert.deepEqual(views.map(s => s.world.goal), [77, 77, 77]);
  assert.deepEqual(views.map(s => s.world.owned), [2, 1, 2]);
  assert.deepEqual(views[0].world.regions, views[2].world.regions);
  assert.ok(views[1].world.regions.every(r => r.team !== 0));
});

test('the last World capture gives seat three a victory and sends all three back to the lobby', async t => {
  const home = mkdtempSync(join(tmpdir(), 'world-ending-'));
  t.after(() => rmSync(home, { recursive: true, force: true }));
  const room = await launch(t, home, 'trio', '6123456789ab');
  const players = await fillTrio(room, 'worldtrio');
  const [host] = players;
  host.send('start');
  await Promise.all(players.map(p => p.next('s', s => s.tick > 0)));
  host.send('save');
  const saved = await host.next('saved');
  // The save list is broadcast separately. Let that update finish in play
  // so it cannot queue a second ended lobby for the restored match.
  await host.next('lobby', l => l.state === 'play' && l.saves.some(s => s.id === saved.id));
  host.send('end');
  await Promise.all(players.map(p => p.next('lobby', l => l.result?.ended)));
  for (const p of players) p.discard();

  // Prepare an isolated save one capture short. Leave winner unset so the
  // packaged simulation must perform the capture and settle the match.
  const { readSave, snapshotState, writeSave } = await import(pathToFileURL(join(pkg, 'World/server/saves.js')));
  const { CELL } = await import(pathToFileURL(join(pkg, 'World/shared/sim.js')));
  const dir = join(home, 'world-saves');
  const { g, ...extra } = await readSave(dir, saved.id);
  const [target, ...neutral] = g.world.regions.filter(r => r.team < 0);
  for (const region of neutral.slice(0, 37)) Object.assign(region, { team: 2, progress: 1 });
  for (const [id, unit] of g.units) {
    const cell = Math.floor(unit.z / CELL) * g.w + Math.floor(unit.x / CELL);
    if (unit.owner === -1 && g.world.regionMap[cell] === target.id) g.units.delete(id);
    if (unit.owner === 2 && unit.type === 'rifle') Object.assign(unit, { x: target.x, z: target.z, plan: [] });
  }
  Object.assign(target, { capper: 2, progress: 0.98, locked: false });
  const owned = g.players.map(p => g.world.regions.filter(r => r.team === p.team).length);
  assert.deepEqual(owned, [1, 1, 38]);
  assert.equal(g.winner, null);
  const id = await writeSave(dir, 'worldtrio', 'manual', snapshotState(g, extra), {
    mode: 'world', minutes: 0, names: extra.seats.map(s => s.name), world: { total: 64, owned },
  });
  host.send('loadSave', { id });
  await Promise.all(players.map(async (p, seat) => {
    const start = await p.next(['start', 's']);
    assert.equal(start.t, 'start', 'a restored game cannot tick before the start');
    checkStart(start, seat, 64);
    await p.next('pause', m => m.paused);
    const paused = await p.next('s');
    assert.equal(paused.tick, g.tick, 'the restored turn stays frozen');
    assert.equal(paused.winner, null);
  }));
  host.send('loadSave', { id });
  assert.equal((await host.next('deny')).reason, 'started');
  host.send('resume');
  // The reference holds the ending for 60 simulation steps. Check progress
  // rather than imposing a single wall-clock deadline on all 60 frames.
  const results = await Promise.all(players.map(async p => {
    let tick = g.tick, revealed = false;
    for (;;) {
      const msg = await p.next(['s', 'lobby'], m => m.t === 'lobby' ? m.state === 'lobby' : m.tick > tick);
      if (msg.t === 'lobby') {
        assert.ok(revealed);
        return msg;
      }
      tick = msg.tick;
      assert.ok(tick <= g.tick + 70, 'simulation failed to settle');
      if (msg.winner == null) continue;
      assert.equal(msg.winner, 2);
      assert.equal(msg.end.reason, 'world');
      if (!revealed) {
        assert.ok(msg.wireBytes < 16 * 1024 * 1024);
        const raw = inflateSync(Buffer.from(msg.tcTerrain.zlib, 'base64'));
        assert.equal(raw.length, msg.tcTerrain.bytes);
        const { cells } = JSON.parse(raw);
        assert.ok(cells.length > g.w * g.h / 2 && cells.length <= g.w * g.h);
        assert.equal(msg.world.regions.filter(r => r.team === 2).length, 39);
        revealed = true;
      }
    }
  }));
  assert.deepEqual(results.map(l => l.result.winner), [2, 2, 2]);
  assert.deepEqual(results.map(l => l.result.you.outcome), ['defeat', 'defeat', 'victory']);
  for (const { result } of results) {
    assert.equal(result.regionTeams.length, 64);
    assert.equal(result.regionTeams.filter(team => team === 2).length, 39);
  }
  assert.deepEqual(results.map(l => l.you), [0, 1, 2]);
});

test('three-player Conquest restricts maps, rejects one team and runs two against one', async t => {
  const home = mkdtempSync(join(tmpdir(), 'conquest-trio-'));
  t.after(() => rmSync(home, { recursive: true, force: true }));
  const room = await launch(t, home, 'conquest3', '5123456789ab');
  const players = await fillTrio(room, 'conquest3');
  const [host] = players;
  host.send('map', { name: 'crossroads-village' });
  host.send('map', { name: 'bocage' });
  const map = await host.next('lobby', l => l.mapName === 'bocage');
  assert.equal(map.mode, 'conquest');
  assert.ok(map.spawns >= 3);
  for (const name of ['tutorial', 'crossroads-village', 'three-islands']) assert.ok(!map.maps.includes(name));
  host.send('team', { slot: 1, v: 0 });
  host.send('team', { slot: 2, v: 0 });
  await host.next('lobby', l => l.players.length === 3 && l.players.every(p => p.team === 0));
  host.send('start');
  assert.equal((await host.next('deny')).reason, 'teams');
  host.send('team', { slot: 2, v: 2 });
  host.send('start');
  const starts = await Promise.all(players.map(p => p.next('start')));
  starts.forEach((start, i) => {
    assert.equal(start.you, i);
    assert.deepEqual(start.teams, [0, 0, 2]);
    assert.equal(start.map.world, undefined);
    assert.equal(start.names.length, 3);
  });
  await Promise.all(players.map(p => p.next('s', s => s.tick > 0)));
  host.send('restart');
  await Promise.all(players.map(p => p.next('start', s => s.matchId > starts[0].matchId)));
  host.send('end');
  await Promise.all(players.map(p => p.next('lobby', l => l.result?.ended)));
});
