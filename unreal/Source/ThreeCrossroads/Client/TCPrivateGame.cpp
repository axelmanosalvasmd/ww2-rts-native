#include "Client/TCPrivateGame.h"
#include "Client/TCGameMode.h"
#include "ThreeCrossroads.h"
#include "HAL/FileManager.h"
#include "Misc/FileHelper.h"
#include "Misc/Paths.h"

using EPrivatePage = FTCPrivateGame::EPage;
using EPrivateProblem = FTCPrivateGame::EProblem;

FString FTCPrivateGame::ProblemText(bool Spanish) const
{
	switch (Problem)
	{
	case EProblem::Invalid: return Spanish ? TEXT("Copia la invitación completa del anfitrión.") : TEXT("Copy the entire invite from the host.");
	case EProblem::Host:
		if (Invite.bSolo) return Spanish ? TEXT("No se pudo iniciar la campaña local.") : TEXT("The local campaign could not start.");
		return Spanish ? TEXT("No se pudo abrir la sala. Revisa la red elegida.") : TEXT("Could not open the room. Check the selected network.");
	case EProblem::Seat: return Spanish ? TEXT("No se pudo abrir tu asiento. Cierra la otra copia del juego.") : TEXT("Could not open your seat. Close any other copy using this invite.");
	case EProblem::Denied: return Spanish ? TEXT("Invitación incorrecta o sala ocupada. Consulta al anfitrión.") : TEXT("Invalid invite or occupied seat. Check with the host.");
	case EProblem::Full: return Spanish ? TEXT("La sala está llena.") : TEXT("The room is full.");
	case EProblem::Incompatible: return Spanish ? TEXT("Sala incompatible. Usen la misma versión del juego.") : TEXT("Incompatible room. All players need the same build.");
	case EProblem::Unreachable: return Spanish ? TEXT("Sin respuesta. Comprueba la red y que la sala siga abierta.") : TEXT("No reply. Check your network and ask if the room is still open.");
	case EProblem::Replaced: return Spanish ? TEXT("Tu asiento se abrió en otro equipo.") : TEXT("Your seat was opened on another computer.");
	case EProblem::Clipboard: return Spanish ? TEXT("No se pudo copiar. Comparte el código que aparece arriba.") : TEXT("Copy failed. Share the code shown above.");
	default: return FString();
	}
}

void FTCPrivateGame::StopHost()
{
	if (!Server.IsValid()) return;
	if (FPlatformProcess::IsProcRunning(Server)) FPlatformProcess::TerminateProc(Server, false);
	FPlatformProcess::WaitForProc(Server);
	FPlatformProcess::CloseProc(Server);
	Server.Reset();
	IFileManager::Get().Delete(*FPaths::Combine(Directory, TEXT("invite")));
}

bool ATCGameMode::PrivateStartup()
{
	FTCPrivateGame& Game = PrivateGame;
	if (FParse::Param(FCommandLine::Get(), TEXT("TCGuest")))
	{
		// A source-built guest needs no host process or local credentials.
		Game.bGuestOnly = true;
		Game.Page = EPrivatePage::Setup;
		BaseSettings.Url.Reset();
		ServerUrl.Reset();
		return true;
	}
	if (!FTCConnection::LocalSkirmishEnabled(BaseSettings.Url) || FParse::Param(FCommandLine::Get(), TEXT("TCTutorial"))) return false;
	Game.Directory = FPlatformMisc::GetEnvironmentVariable(TEXT("TC_PRIVATE_RUN"));
	if (!Game.Enabled()) return false;
	Game.Launcher = FPlatformMisc::GetEnvironmentVariable(TEXT("TC_PRIVATE_LAUNCHER"));
	FPlatformMisc::GetEnvironmentVariable(TEXT("TC_PRIVATE_ADDRESSES")).ParseIntoArrayLines(Game.Addresses);
	Game.Addresses.RemoveAll([](const FString& Address) { return !FTCPrivateInvite::PrivateAddress(Address); });
	const FString Action = FPlatformMisc::GetEnvironmentVariable(TEXT("TC_PRIVATE_ACTION"));
	const FString Target = FPlatformMisc::GetEnvironmentVariable(TEXT("TC_PRIVATE_TARGET"));
	if (Action != TEXT("host") && Action != TEXT("join") && Action != TEXT("world") && Action != TEXT("host-world")) return false;
	Game.Page = EPrivatePage::Setup;
	if (Action == TEXT("world")) PrivateControl(TEXT("Private.SoloWorld"));
	else if (Action != TEXT("join"))
	{
		Game.bHostWorld = Action == TEXT("host-world");
		Game.bHostThree = FPlatformMisc::GetEnvironmentVariable(TEXT("TC_PRIVATE_SEATS")) != TEXT("2");
		if (!Target.IsEmpty()) Game.Selected = Game.Addresses.IndexOfByKey(Target);
		PrivateControl(TEXT("Private.Host"));
	}
	else
	{
		FTCPrivateInvite Parsed;
		if (FTCPrivateInvite::Parse(Target, Parsed)) Form.Invite = Parsed.Code();
		PrivateControl(TEXT("Private.Join"));
	}
	return true;
}

void ATCGameMode::DisconnectRoom()
{
	PrivateGame.PreparingUntil = 0;
	PrivateGame.FirstWorldFrames = 0;
	PrivateGame.bRestoring = false;
	SaveMatchView();
	if (Connection)
	{
		Connection->OnMessage = nullptr;
		Connection->OnOpened = nullptr;
		Connection->OnText = nullptr;
		Connection->Stop();
		Connection.Reset();
	}
	RustShadow.End();
	TokenStore.Reset();
	Backdrop.Hide();
	State.ClearMatch();
	State.RoomState.Reset(); State.RoomCode.Reset(); State.Roster.Reset(); State.Spectators.Reset();
	State.bSpectator = false; State.bAmHost = false; State.LobbySeat = -1;
	// Each fresh server starts its match counter at one. Never treat a room
	// change as a reconnect or keep the previous opponent's report.
	State.MatchId = -1; State.LastMatch = FTCMatchResult(); State.LastResult.Reset();
	State.LobbyMap.Reset(); State.Mode.Reset(); State.LobbyPlayers = 0;
	State.OnSocketOpened();
	ClearMatchPresentation();
	Controls.Reset(); Lobby.Reset(); Options.Reset(); Persistence.Reset();
	RustRulesWarning.Reset(); NoticeText.Reset(); SetupError.Reset(); LastSendProblemText.Reset();
	Rtt = -1; LastPing = 0; LobbySeenAt = MatchSeenAt = -1;
	Form.Active = ETCTextField::None;
	bLocalReport = false;
	LocalSavePage = 0;
	HostStartAi = -1;
	bHostStartPending = false;
}

void ATCGameMode::LeavePrivate()
{
	const bool bSolo = PrivateGame.Invite.bSolo;
	DisconnectRoom();
	PrivateGame.StopHost();
	PrivateGame.Invite = {};
	PrivateGame.Problem = EPrivateProblem::None;
	PrivateGame.ConfirmUntil = PrivateGame.CopiedUntil = 0;
	PrivateGame.Page = bSolo ? EPrivatePage::Local : EPrivatePage::Setup;
	ServerUrl = BaseSettings.Url;
	if (bSolo) Connect(BaseSettings, BaseTokenRequest);
	UE_LOG(LogTC, Log, TEXT("private game: returned to %s"), bSolo ? TEXT("skirmish") : TEXT("setup"));
}

void ATCGameMode::PrivateConnect()
{
	FTCPrivateGame& Game = PrivateGame;
	FTCConnection::FSettings Settings;
	Settings.Url = ServerUrl = Game.Invite.Url();
	Settings.Room = Game.Invite.Room;
	Settings.Name = BaseSettings.Name;
	Settings.PrivateInvite = Game.Invite;
	FTCTokenRequest Seat;
	Seat.Seat = Game.Hosting() ? TEXT("host") : TEXT("guest");
	if (!Game.Hosting() && Game.Invite.bThree && !BaseTokenRequest.Seat.IsEmpty())
		Seat.Seat += TEXT("-") + BaseTokenRequest.Seat;
	// The host's server dies with this process. Only guests need a durable seat.
	if (Game.Hosting()) Seat.TokenFile = FPaths::Combine(Game.Directory, Game.Invite.Room + TEXT(".host"));
	Game.Deadline = FPlatformTime::Seconds() + 12;
	Game.Page = EPrivatePage::Joining;
	Game.Problem = EPrivateProblem::None;
	if (!Connect(Settings, Seat))
	{
		Game.StopHost();
		Game.Problem = EPrivateProblem::Seat;
		Game.Page = EPrivatePage::Failed;
	}
}

bool ATCGameMode::PrivateControl(const FString& Key, bool bBack)
{
	FTCPrivateGame& Game = PrivateGame;
	if (!Game.Enabled()) return false;
	const double Now = FPlatformTime::Seconds();
	const bool bSolo = Key == TEXT("Private.SoloWorld");
	if (Game.bGuestOnly && (bSolo || Key == TEXT("Private.Host"))) return false;
	if ((Key == TEXT("Private.Open") || bSolo) && !Game.Active() && Lobby.InLobby() && Lobby.IsLocalSkirmish())
	{
		Game.Page = EPrivatePage::Setup;
		Game.Problem = EPrivateProblem::None;
		bLocalReport = false;
		if (!bSolo) return true;
	}
	if (!Game.Active()) return false;
	if (Key == TEXT("Private.Back"))
	{
		if (Game.Page == EPrivatePage::Setup)
		{
			if (Game.bGuestOnly)
			{
				FPlatformMisc::RequestExit(false, TEXT("Private.Quit"));
				return true;
			}
			Game.Page = EPrivatePage::Local;
			if (!Connection) Connect(BaseSettings, BaseTokenRequest);
		}
		else if (Game.Multiplayer() && Game.Hosting() && State.Roster.Num() > 1 && Now >= Game.ConfirmUntil)
			Game.ConfirmUntil = Now + 3;
		else LeavePrivate();
		return true;
	}
	if (Key == TEXT("Private.Copy") && Game.Multiplayer() && Game.Hosting())
	{
		const bool bCopied = FTCMatchControls::Clipboard && FTCMatchControls::Clipboard(Game.Invite.Code());
		Game.CopiedUntil = bCopied ? Now + 3 : 0;
		Game.Problem = bCopied ? EPrivateProblem::None : EPrivateProblem::Clipboard;
		return true;
	}
	if (Key == TEXT("Private.Retry") && Game.Page == EPrivatePage::Failed && Connection && Game.Problem == EPrivateProblem::Unreachable)
	{
		Game.Page = EPrivatePage::Reconnecting;
		Game.Problem = EPrivateProblem::None;
		Game.Deadline = Now + 20;
		Connection->Start();
		return true;
	}
	if (Game.Page != EPrivatePage::Setup) return false;
	Game.Problem = EPrivateProblem::None;
	if (Key == TEXT("Private.Mode")) Game.bHostWorld = !Game.bHostWorld;
	else if (Key == TEXT("Private.Seats")) Game.bHostThree = !Game.bHostThree;
	else if (Key == TEXT("Private.Network") && Game.Addresses.Num())
	{
		const int32 Count = Game.Addresses.Num();
		Game.Selected = (Game.Selected + (bBack ? -1 : 1) + Count) % Count;
	}
	else if (Key == TEXT("Private.Paste"))
	{
		FTCPrivateInvite Parsed;
		if (FTCTextFields::ClipboardText && FTCPrivateInvite::Parse(FTCTextFields::ClipboardText(), Parsed)) Form.Invite = Parsed.Code();
		else { Form.Invite.Reset(); Game.Problem = EPrivateProblem::Invalid; }
	}
	else if (Key == TEXT("Private.Clear")) Form.Invite.Reset();
	else if (Key == TEXT("Private.Join"))
	{
		if (!FTCPrivateInvite::Parse(Form.Invite, Game.Invite) || FTCConnection::LocalSkirmishEnabled(Game.Invite.Url()))
		{
			Game.Problem = EPrivateProblem::Invalid;
			return true;
		}
		Form.Invite = Game.Invite.Code();
		if (Connection) DisconnectRoom();
		PrivateConnect();
	}
	else if (Key == TEXT("Private.Host") || bSolo)
	{
		if (!bSolo && !Game.CanHost()) { Game.Problem = EPrivateProblem::Host; return true; }
		if (Connection) DisconnectRoom();
		Game.Invite = { bSolo ? FString(TEXT("127.0.0.1")) : Game.Addresses[Game.Selected], FString(),
			FTCTokenStore::NewToken().Left(12).ToLower(), bSolo || Game.bHostWorld, bSolo, !bSolo && Game.bHostThree };
		Game.Page = EPrivatePage::Failed;
		if (Game.Invite.Room.Len() != 12 || Game.Launcher.IsEmpty()) { Game.Problem = EPrivateProblem::Host; return true; }
		const TCHAR* Launch = bSolo ? TEXT("--serve-world-solo ") :
			Game.bHostWorld ? (Game.bHostThree ? TEXT("--serve-world-trio ") : TEXT("--serve-world ")) :
			Game.bHostThree ? TEXT("--serve-conquest-trio ") : TEXT("--serve-private ");
		const FString Args = Launch + Game.Invite.Address + TEXT(" ") + Game.Invite.Room;
		Game.Server = FPlatformProcess::CreateProc(*Game.Launcher, *Args, false, true, true, nullptr, 0, nullptr, nullptr);
		if (!Game.Hosting()) { Game.Problem = EPrivateProblem::Host; return true; }
		Game.Page = EPrivatePage::Opening;
		Game.Deadline = Now + 6;
		Game.NextPoll = Now;
	}
	else return false;
	return true;
}

void ATCGameMode::PrivateFrame(double Now)
{
	FTCPrivateGame& Game = PrivateGame;
	if (Game.Page == EPrivatePage::Setup || Game.Page == EPrivatePage::Failed) return;
	auto Fail = [&](EPrivateProblem Problem)
	{
		if (Connection) Connection->Stop();
		if (Problem != EPrivateProblem::Unreachable) Game.StopHost();
		Game.Page = EPrivatePage::Failed;
		Game.Problem = Problem;
		UE_LOG(LogTC, Log, TEXT("private game: %s"), *Game.ProblemText(false));
	};
	if (Game.Hosting() && Now >= Game.NextPoll)
	{
		Game.NextPoll = Now + (Game.Page == EPrivatePage::Opening ? .05 : .5);
		if (!FPlatformProcess::IsProcRunning(Game.Server)) { Fail(EPrivateProblem::Host); return; }
		if (Game.Page == EPrivatePage::Opening)
		{
			FString Banner, First, Rest;
			const FString File = FPaths::Combine(Game.Directory, Game.Invite.Room + TEXT(".log"));
			if (FPaths::FileExists(File) && FFileHelper::LoadFileToString(Banner, *File) && Banner.Split(TEXT("\n"), &First, &Rest))
			{
				if (!First.RemoveFromStart(TEXT("LISTENING http://") + Game.Invite.Address + TEXT(":"), ESearchCase::CaseSensitive))
				{ Fail(EPrivateProblem::Host); return; }
				Game.Invite.Port = First.TrimEnd();
				if (!Game.Invite.Matches(Game.Invite.Url(), Game.Invite.Room)) { Fail(EPrivateProblem::Host); return; }
				PrivateConnect();
			}
		}
	}
	if (Game.Page == EPrivatePage::Opening)
	{
		if (Now >= Game.Deadline) Fail(EPrivateProblem::Host);
		return;
	}
	if (!Connection) return;
	if (!Connection->IsRunning())
	{
		using EFailure = FTCConnection::EPrivateFailure;
		if (Connection->Notice().bReplaced) Fail(EPrivateProblem::Replaced);
		else if (Connection->PrivateFailure() == EFailure::Full) Fail(EPrivateProblem::Full);
		else if (Connection->PrivateFailure() == EFailure::Denied) Fail(EPrivateProblem::Denied);
		else Fail(EPrivateProblem::Incompatible);
		return;
	}
	if (Connection->PrivateReady() && Lobby.HasLobby())
	{
		if (!Game.InRoom())
		{
			if (Game.Hosting() && Game.Page == EPrivatePage::Joining)
			{
				if (!State.bAmHost || State.LobbySeat != 0) { Fail(EPrivateProblem::Denied); return; }
				// Available to local launchers only after the host owns its seat.
				if (!Game.Invite.bSolo)
					FFileHelper::SaveStringToFile(Game.Invite.Code() + TEXT("\n"), *FPaths::Combine(Game.Directory, TEXT("invite")), FFileHelper::EEncodingOptions::ForceUTF8WithoutBOM);
			}
			UE_LOG(LogTC, Log, TEXT("private game: %s admitted, seat %d"), Game.Hosting() ? TEXT("host") : TEXT("guest"), State.LobbySeat);
			Game.Page = EPrivatePage::Room;
		}
		return;
	}
	if (Game.InRoom())
	{
		Game.Page = EPrivatePage::Reconnecting;
		Game.PreparingUntil = 0;
		Game.FirstWorldFrames = 0;
		Game.Deadline = Now + 25;
		Game.ConfirmUntil = 0;
	}
	if (Now >= Game.Deadline) Fail(EPrivateProblem::Unreachable);
}
