#include "Client/TCHUD.h"
#include "Client/TCGameMode.h"
#include "Client/TCPlayerController.h"
#include "Client/TCLocale.h"
#include "Client/TCStats.h"
#include "Client/TCEndReport.h"
#include "Engine/Canvas.h"

void ATCHUD::DrawSkirmish(UFont* Font, const TArray<FStatusLine>& Status)
{
	ATCGameMode* Game = GetWorld()->GetAuthGameMode<ATCGameMode>();
	ATCPlayerController* Controller = Cast<ATCPlayerController>(GetOwningPlayerController());
	if (!Game || !Controller) return;
	const FTCLobbySettings& Lobby = Game->Lobby;
	const FTCMatchState& State = Game->State;
	const FTCPrivateGame& Network = Game->PrivateGame;
	const bool Online = Network.Multiplayer();
	const bool Trio = Online && Network.Invite.bThree;
	const int32 Capacity = Network.Invite.Capacity();
	const bool Campaign = Network.InRoom() && Network.Invite.bWorld;
	const bool Solo = Network.Invite.bSolo;
	const double Now = FPlatformTime::Seconds();
	const bool Spanish = FTCLocale::Language() == ETCLanguage::Spanish;
	const float Left = (Canvas->ClipX - 1120.f) * .5f;
	const float Top = (Canvas->ClipY - 650.f) * .5f;
	const FLinearColor Ivory = TCCss::Hex(0xf4f1df), Gold = TCCss::Hex(0xeac16e);
	const FLinearColor Muted = TCCss::Hex(0xb7c4bd), Ink = TCCss::Hex(0x101b1c), Rule = TCCss::Hex(0x485752);
	const FTCMeasure Measure = FTCType::IsLoaded() ? FTCType::Measure() : FTCPaint::CanvasMeasure(Font);
	float MouseX = 0, MouseY = 0;
	const bool HasMouse = Controller->GetMousePosition(MouseX, MouseY);
	FTCPaint Sheet;
	Sheet.Gradient(0, 0, Canvas->ClipX, Canvas->ClipY, TCCss::Hex(0x1c302f), TCCss::Hex(0x0c1417));
	for (float GridX = Left - 48; GridX < Canvas->ClipX; GridX += 48)
		Sheet.Rect(GridX, 0, 1, Canvas->ClipY, TCCss::Hex(0xb8cdb6, .035f));
	for (float GridY = Top; GridY < Canvas->ClipY; GridY += 48)
		Sheet.Rect(0, GridY, Canvas->ClipX, 1, TCCss::Hex(0xb8cdb6, .035f));
	auto Label = [&](const FString& Value, float Across, float Down, float Size, FLinearColor Colour, bool Bold = false, float Limit = 650.f)
	{
		Sheet.Text(FTCPaint::Ellipsis(Value, Limit, Size, Bold, Measure), Left + Across, Top + Down, Size, Colour, Bold);
	};
	auto Choice = [&](const FString& Value, FTCUiCommand Command, float Across, float Down, float Width, float Height, bool Enabled,
		const FString& Hint, bool Primary = false, bool Cycle = false)
	{
		const float StartX = Left + Across, StartY = Top + Down;
		const FBox2D Bounds = ToScreen(FBox2D(FVector2D(StartX, StartY), FVector2D(StartX + Width, StartY + Height)));
		const bool Hot = Enabled && HasMouse && Bounds.IsInsideOrOn(FVector2D(MouseX, MouseY));
		const bool Bright = Enabled && Primary;
		const FLinearColor Fill = Bright ? (Hot ? TCCss::Hex(0xffda8e) : Gold) : TCCss::Hex(Hot ? 0x3e5350 : Enabled ? 0x283a39 : 0x1b2829);
		Sheet.Rect(StartX, StartY, Width, Height, Fill);
		Sheet.Frame(StartX, StartY, Width, Height, Hot || Bright ? Gold : Rule);
		const float Size = Primary ? 20.f : 17.f;
		const FString Shown = FTCPaint::Ellipsis(Value, Width - (Cycle ? 36 : 16), Size, true, Measure);
		Sheet.Text(Shown, StartX + (Cycle ? 12 : Width * .5f), StartY + (Height - 1.2f * Size) * .5f, Size,
			Bright ? Ink : Enabled ? Ivory : Muted, true, Cycle ? ETCPaintAlign::Left : ETCPaintAlign::Centre);
		if (Cycle && Enabled)
		{
			const FVector2D Arrow(StartX + Width - 12, StartY + Height * .5f);
			Sheet.Line(Arrow + FVector2D(-4, -4), Arrow, Gold, 1.5f);
			Sheet.Line(Arrow, Arrow + FVector2D(-4, 4), Gold, 1.5f);
		}
		Buttons.Add({ Bounds, Command, Value, Enabled, Hint });
	};
	for (int32 Stripe = 0; Stripe < 3; ++Stripe)
	{
		const float Ridge = Top + 9 + Stripe * 11;
		Sheet.Line({Left, Ridge + 11}, {Left + 20, Ridge}, Gold, 5);
		Sheet.Line({Left + 20, Ridge}, {Left + 40, Ridge + 11}, Gold, 5);
	}
	Label(TEXT("THREE CROSSROADS"), 58, 3, 33, Ivory, true);
	Sheet.Rect(Left, Top + 64, 1120, 1, Rule);
	Sheet.Rect(Left, Top + 63, 125, 3, Gold);
	auto Action = [&](const TCHAR* Key) { return ControlCommand(Key, -1); };
	auto LanguageAndQuit = [&]()
	{
		Choice(TC_T(Controller->LanguageLabel()), FTCUiCommand(ETCUiAction::Language), 813, 6, 195, 40, true, TEXT("Language"));
		Choice(Spanish ? TEXT("Salir") : TEXT("Quit"), Action(TEXT("Local.Quit")), 1022, 6, 98, 40, true, FString());
	};
	auto Paragraph = [&](const FString& Text, float X, float Y, float Width, FLinearColor Colour)
	{
		const TArray<FString> Lines = FTCPaint::Wrap(Text, Width, 18, false, Measure);
		for (int32 I = 0; I < Lines.Num(); ++I) Label(Lines[I], X, Y + 23 * I, 18, Colour, false, Width);
	};
	const FString WorldTitle = Spanish ? TEXT("Conquista mundial") : TEXT("World Conquest");
	if (Network.PreparingWorld())
	{
		const bool Restoring = Network.bRestoring && !State.bHasMatch;
		const FString Caption = State.bHasMatch ? (Spanish ? TEXT("Preparando tu base") : TEXT("Preparing your base")) :
			Restoring ? (Spanish ? TEXT("Recuperando la campaña") : TEXT("Restoring campaign")) :
			(Spanish ? TEXT("Generando el continente") : TEXT("Generating continent"));
		const float CX = Left + 560, CY = Top + 300;
		Sheet.Text(WorldTitle, CX, CY - 48, 44, Ivory, true, ETCPaintAlign::Centre);
		Sheet.Text(Caption, CX, CY + 24, 23, Muted, false, ETCPaintAlign::Centre);
		Sheet.Rect(CX - 155, CY + 84, 310, 3, Rule);
		Sheet.Rect(CX - 34 + 121 * FMath::Sin(Now * 2.4), CY + 84, 68, 3, Gold);
		Panels.Add(FBox2D(FVector2D::ZeroVector, DrawnViewport));
		FTCType::Draw(Sheet, Canvas, Font, UiNow);
		return;
	}
	// The same standings stay in place from the final reveal into the
	// report. The server sends the individual story rows with the lobby.
	const FTCMatchResult& Result = State.LastMatch;
	const bool Ending = Game->ShowingWorldEnding();
	if (Campaign && (Ending || (Game->bLocalReport && Result.bHasWinner && Result.Mode == TEXT("world"))))
	{
		const auto& Names = Ending ? State.Names : Result.Names;
		const auto& Teams = Ending ? State.Teams : Result.Teams;
		const auto& Regions = Ending ? State.WorldScore.RegionTeams : Result.RegionTeams;
		const int32 Winner = Ending ? State.Winner : Result.Winner;
		const bool Won = Ending ? State.TeamOf(State.You) == Winner : Result.YouOutcome == TEXT("victory");
		const bool Played = Ending || Result.bHasYou;
		const FString Outcome = !Played ? (Spanish ? TEXT("Informe de campaña") : TEXT("Campaign report")) :
			Winner < 0 ? (Spanish ? TEXT("Empate") : TEXT("Draw")) :
			Won ? (Spanish ? TEXT("Victoria") : TEXT("Victory")) : (Spanish ? TEXT("Derrota") : TEXT("Defeat"));
		Label(WorldTitle.ToUpper(), 62, 99, 18, Gold, true);
		Label(Outcome, 60, 120, 58, Ivory, true, 580);
		if (Ending)
		{
			Label(Spanish ? TEXT("Preparando el informe") : TEXT("Preparing match report"), 726, 144, 21, Muted);
			Sheet.Rect(Left + 726, Top + 178, 312, 3, Rule);
			Sheet.Rect(Left + 848 + 121 * FMath::Sin(Now * 2.4), Top + 178, 68, 3, Gold);
		}
		else
		{
			const int32 Seconds = FMath::Max(0, Result.EndTick) / 20;
			const FString Duration = FString::Printf(TEXT("%d:%02d"), Seconds / 60, Seconds % 60);
			Sheet.Text((Spanish ? TEXT("Duración    ") : TEXT("Duration    ")) + Duration, Left + 1056, Top + 143, 23, Muted, true, ETCPaintAlign::Right);
			Choice(Spanish ? TEXT("Volver a la sala") : TEXT("Back to lobby"), Action(TEXT("Local.Report")), 895, 6, 225, 42, true, TEXT("Esc"), true);
		}
		Label(Spanish ? TEXT("REGIONES CONTROLADAS") : TEXT("REGIONS HELD"), 62, 211, 16, Gold, true);
		Sheet.Rect(Left + 62, Top + 236, 996, 1, Rule);
		TArray<int32> Sides;
		if (Winner >= 0 && Teams.Contains(Winner)) Sides.Add(Winner);
		for (int32 Team : Teams) if (Team >= 0) Sides.AddUnique(Team);
		for (int32 Row = 0; Row < FMath::Min(3, Sides.Num()); ++Row)
		{
			const int32 Team = Sides[Row];
			TArray<FString> Members;
			for (int32 I = 0; I < Teams.Num(); ++I)
				if (Teams[I] == Team && Names.IsValidIndex(I)) Members.Add(Names[I]);
			int32 Held = 0;
			for (int32 Owner : Regions) if (Owner == Team) ++Held;
			const float Down = 252 + Row * 50;
			const FLinearColor Side = TCCss::PlayerColour(Teams.IndexOfByKey(Team));
			Sheet.Rect(Left + 62, Top + Down + 3, 5, 25, Side);
			Label(FString::Join(Members, TEXT("  +  ")), 80, Down, 22, Ivory, true, 267);
			if (Team == Winner) Label(Spanish ? TEXT("GANADOR") : TEXT("WINNER"), 353, Down + 5, 15, Gold, true, 100);
			if (Regions.Num())
			{
				Sheet.Rect(Left + 463, Top + Down + 10, 466, 10, TCCss::Hex(0x364946));
				if (Held) Sheet.Rect(Left + 463, Top + Down + 10, 466.f * Held / Regions.Num(), 10, Side);
				Sheet.Text(FString::Printf(TEXT("%d / %d"), Held, Regions.Num()), Left + 1056, Top + Down, 22, Ivory, true, ETCPaintAlign::Right);
			}
		}
		if (!Ending)
		{
			const TCHAR* Labels[] = { Spanish ? TEXT("COMANDANTE") : TEXT("COMMANDER"), Spanish ? TEXT("Bajas") : TEXT("Kills"),
				Spanish ? TEXT("Pérdidas") : TEXT("Losses"), Spanish ? TEXT("Obras") : TEXT("Built"), Spanish ? TEXT("Capturas") : TEXT("Captures"),
				Spanish ? TEXT("MO gastada") : TEXT("MP spent"), Spanish ? TEXT("Apoyos") : TEXT("Support calls"), Spanish ? TEXT("Derribos") : TEXT("Planes downed") };
			const float Columns[] = { 80, 331, 430, 525, 632, 746, 880, 1000 };
			for (int32 I = 0; I < 8; ++I)
				Sheet.Text(Labels[I], Left + Columns[I], Top + 426, 16, I ? Muted : Gold, true, I ? ETCPaintAlign::Centre : ETCPaintAlign::Left);
			Sheet.Rect(Left + 62, Top + 455, 996, 1, Rule);
			int32 Row = 0;
			for (int32 I = 0; I < Result.Story.Num() && Row < 3; ++I)
			{
				const FTCStoryRow& R = Result.Story[I];
				if (!R.bPresent || !Names.IsValidIndex(I)) continue;
				const float Down = 465 + Row++ * 47;
				const bool Me = Played && I == State.LobbySeat;
				Sheet.Rect(Left + 62, Top + Down, 996, 43, TCCss::Hex(Me ? 0x304744 : 0x1b2c2c));
				Sheet.Rect(Left + 62, Top + Down, 4, 43, TCCss::PlayerColour(I));
				Label(Names[I] + (Me ? (Spanish ? TEXT("  (Tú)") : TEXT("  (You)")) : TEXT("")), 80, Down + 9, 18, Me ? Gold : Ivory, true, 202);
				const int32 Values[] = { R.Kills, R.Losses, R.Built, R.Captures, R.MpSpent, R.SupportCalls, R.PlanesDowned };
				for (int32 K = 0; K < 7; ++K)
					Sheet.Text(FString::FromInt(Values[K]), Left + Columns[K + 1], Top + Down + 9, 18, Ivory, true, ETCPaintAlign::Centre);
			}
		}
		Panels.Add(FBox2D(FVector2D::ZeroVector, DrawnViewport));
		FTCType::Draw(Sheet, Canvas, Font, UiNow);
		return;
	}
	if (Network.ShowingSetup())
	{
		using EPage = FTCPrivateGame::EPage;
		const bool Setup = Network.Page == EPage::Setup;
		LanguageAndQuit();
		if (Setup && !Network.bGuestOnly) Choice(Spanish ? TEXT("Partida local") : TEXT("Skirmish"), Action(TEXT("Private.Back")), 631, 6, 168, 40, true, TEXT("Esc"));
		Label(Solo ? (Spanish ? TEXT("CAMPAÑA LOCAL") : TEXT("SOLO CAMPAIGN")) :
			(Spanish ? TEXT("SALA PRIVADA    /    2 O 3 JUGADORES") : TEXT("PRIVATE ROOM    /    2 OR 3 PLAYERS")), 0, 98, 16, Gold, true);
		Label(Solo ? WorldTitle : (Spanish ? TEXT("Multijugador") : TEXT("Multiplayer")), 0, 120, 42, Ivory, true);
		if (Setup)
		{
			Sheet.Rect(Left, Top + 201, 1120, 1, Rule);
			Sheet.Rect(Left + 560, Top + 232, 1, 300, Rule);
			if (Network.bGuestOnly)
			{
				Label(Spanish ? TEXT("Tu comandante") : TEXT("Your commander"), 0, 230, 31, Ivory, true);
				Paragraph(Spanish ? TEXT("Elige un nombre distinto. Para retomar una campaña usa el mismo nombre que en la partida anterior.") :
					TEXT("Choose a name your friends will recognize. Use the same name when returning to a saved campaign."), 0, 288, 510, Muted);
				Label(Spanish ? TEXT("TU NOMBRE") : TEXT("YOUR NAME"), 0, 362, 15, Muted, true);
				Choice(Game->Form.Shown(ETCTextField::Name, Game->Controls.Name()), Action(TEXT("Field.Name")), 0, 386, 520, 48, true,
					Spanish ? TEXT("Editar nombre") : TEXT("Edit name"));
				if (Game->Form.Active == ETCTextField::Name) Sheet.Frame(Left, Top + 386, 520, 48, Gold, 2);
				Label(Spanish ? TEXT("El anfitrión elige el modo y el mapa.") : TEXT("The host chooses the game mode and map."), 0, 479, 17, Muted);
			}
			else
			{
				Label(Spanish ? TEXT("TU NOMBRE") : TEXT("YOUR NAME"), 841, 98, 15, Muted, true);
				Choice(Game->Form.Shown(ETCTextField::Name, Game->Controls.Name()), Action(TEXT("Field.Name")), 841, 121, 279, 45, true,
					Spanish ? TEXT("Editar nombre") : TEXT("Edit name"));
				Label(Spanish ? TEXT("MODO AL CREAR SALA") : TEXT("HOST GAME MODE"), 350, 98, 15, Muted, true);
				Choice(Network.bHostWorld ? WorldTitle : TC_T(TEXT("Conquest")), Action(TEXT("Private.Mode")), 350, 121, 250, 45,
					Network.CanHost(), Spanish ? TEXT("Cambiar modo") : TEXT("Change mode"), false, true);
				Label(Spanish ? TEXT("JUGADORES") : TEXT("PLAYERS"), 620, 98, 15, Muted, true);
				Choice(FString::FromInt(Network.bHostThree ? 3 : 2) + (Spanish ? TEXT(" jugadores") : TEXT(" players")),
					Action(TEXT("Private.Seats")), 620, 121, 200, 45, Network.CanHost(),
					Spanish ? TEXT("Incluye al anfitrión") : TEXT("Including the host"), false, true);
				// Radio mast for the host panel.
				const FVector2D Mast(Left + 19, Top + 249);
				Sheet.Line(Mast + FVector2D(-8, 16), Mast, Gold, 2);
				Sheet.Line(Mast, Mast + FVector2D(8, 16), Gold, 2);
				Sheet.Rect(Mast.X - 2, Mast.Y - 2, 4, 4, Gold);
				for (int32 D : {-1, 1}) for (float R : {9.f, 16.f})
				{
					const FVector2D Edge = Mast + FVector2D(R * D, 0);
					Sheet.Line(Edge + FVector2D(-.3f * D * R, -.65f * R), Edge, Gold, 2);
					Sheet.Line(Edge, Edge + FVector2D(-.3f * D * R, .65f * R), Gold, 2);
				}
				Label(Spanish ? TEXT("Crear sala") : TEXT("Host a game"), 53, 230, 31, Ivory, true);
				Paragraph(Spanish ? TEXT("Elige la red que comparten todos. Al abrir la sala, copia la invitación y envíala a los demás.") :
					TEXT("Choose a network you all share. When the room opens, send the same invite to everyone."), 0, 288, 510, Muted);
				Label(Spanish ? TEXT("RED DEL ANFITRIÓN") : TEXT("HOST NETWORK"), 0, 362, 15, Muted, true);
				const FString Ip = Network.Addresses.IsValidIndex(Network.Selected) ? Network.Addresses[Network.Selected] : FString();
				const FString Scope = Ip == TEXT("127.0.0.1") ? (Spanish ? TEXT("Solo este equipo") : TEXT("This computer only")) :
					Ip.StartsWith(TEXT("100.")) ? TEXT("VPN") : TEXT("LAN");
				Choice(Network.CanHost() ? Scope + TEXT("    /    ") + Ip : (Spanish ? TEXT("Se necesita setpriv") : TEXT("Hosting needs setpriv")),
					Action(TEXT("Private.Network")), 0, 386, 520, 48, Network.CanHost() && Network.Addresses.Num() > 1,
					Spanish ? TEXT("Cambiar red") : TEXT("Change network"), false, true);
				Choice(Spanish ? TEXT("CREAR SALA") : TEXT("HOST GAME"), Action(TEXT("Private.Host")), 0, 464, 520, 57, Network.CanHost(), FString(), true);
			}
			Sheet.Frame(Left + 600, Top + 238, 34, 24, Gold, 2);
			Sheet.Line({Left + 601, Top + 240}, {Left + 617, Top + 252}, Gold, 2);
			Sheet.Line({Left + 617, Top + 252}, {Left + 633, Top + 240}, Gold, 2);
			Label(Spanish ? TEXT("Unirse a una sala") : TEXT("Join a game"), 651, 230, 31, Ivory, true);
			Paragraph(Spanish ? TEXT("Pega la invitación del anfitrión. Si pierdes la conexión, vuelve a usarla en este equipo.") :
				TEXT("Paste the host’s invite. If you disconnect, use the same invite on this computer to get your seat back."), 600, 288, 520, Muted);
			Label(Spanish ? TEXT("INVITACIÓN") : TEXT("INVITE CODE"), 600, 362, 15, Muted, true);
			const FString Entered = Game->Form.Shown(ETCTextField::Invite, Game->Form.Invite);
			Choice(Entered.IsEmpty() ? (Spanish ? TEXT("Pega o escribe la invitación") : TEXT("Paste or type an invite")) : Entered,
				Action(TEXT("Field.Invite")), 600, 386, 456, 48, true, TEXT("Ctrl + V"));
			Choice(TEXT("×"), Action(TEXT("Private.Clear")), 1066, 386, 54, 48, !Entered.IsEmpty(), Spanish ? TEXT("Borrar") : TEXT("Clear"));
			if (Game->Form.Active == ETCTextField::Invite) Sheet.Frame(Left + 600, Top + 386, 456, 48, Gold, 2);
			Choice(Spanish ? TEXT("Pegar") : TEXT("Paste"), Action(TEXT("Private.Paste")), 600, 464, 158, 57, true, TEXT("Ctrl + V"));
			Choice(Spanish ? TEXT("UNIRSE") : TEXT("JOIN GAME"), Action(TEXT("Private.Join")), 770, 464, 350, 57, !Entered.IsEmpty(), TEXT("Enter"), true);
			Label(Network.ProblemText(Spanish), 0, 543, 18, Gold, true, 1120);
			Sheet.Rect(Left, Top + 592, 1120, 1, Rule);
			Label(Spanish ? TEXT("Usa una red local de confianza o una VPN privada. El juego no cifra la conexión.") :
				TEXT("Use a trusted LAN or private VPN. The game connection is unencrypted."), 0, 614, 17, Muted, false, 1120);
		}
		else
		{
			const bool Failed = Network.Page == EPage::Failed;
			const bool Recovering = Network.Page == EPage::Reconnecting;
			const bool Opening = Network.Page == EPage::Opening;
			const bool Retry = Failed && Network.Problem == FTCPrivateGame::EProblem::Unreachable;
			const FString Title = Failed ? (Spanish ? TEXT("Sin conexión") : TEXT("Connection failed")) :
				Recovering ? (Spanish ? TEXT("Reconectando...") : TEXT("Reconnecting...")) :
				Opening ? (Spanish ? TEXT("Creando sala...") : TEXT("Opening room...")) :
				(Spanish ? TEXT("Conectando...") : TEXT("Connecting..."));
			Sheet.Rect(Left, Top + 255, 1120, 1, Rule);
			Label(Title, 0, 284, 31, Ivory, true);
			if (Failed) Paragraph(Network.ProblemText(Spanish), 0, 335, 760, Muted);
			else
			{
				Label(Solo ? (Spanish ? TEXT("Preparando la campaña.") : TEXT("Preparing the campaign.")) :
					Recovering ? (Spanish ? TEXT("Intentando recuperar tu asiento.") : TEXT("Trying to restore your seat.")) :
					(Spanish ? TEXT("Esperando la sala privada.") : TEXT("Waiting for the private room.")), 0, 335, 18, Muted);
				const float Progress = 1.f - FMath::Clamp(float(Network.Deadline - Now) / (Opening ? 6.f : Recovering ? 25.f : 12.f), 0.f, 1.f);
				Sheet.Rect(Left, Top + 385, 540, 3, Rule);
				Sheet.Rect(Left, Top + 385, 540 * Progress, 3, Gold);
			}
			if (Retry) Choice(Spanish ? TEXT("Reintentar") : TEXT("Retry"), Action(TEXT("Private.Retry")), 0, 422, 258, 53, true, FString(), true);
			Choice(Failed ? (Spanish ? TEXT("Volver") : Solo ? TEXT("Back to skirmish") : TEXT("Back to multiplayer")) : (Spanish ? TEXT("Cancelar") : TEXT("Cancel")),
				Action(TEXT("Private.Back")), Retry ? 272 : 0, 422, 268, 53, true, TEXT("Esc"), !Retry);
		}
		FTCType::Draw(Sheet, Canvas, Font, UiNow);
		return;
	}
	const FTCEndReportInput Report = FTCEndReport::FromState(State);
	Game->EndReport.Sync(Report);
	if (Report.Report.bShown && Game->bLocalReport)
	{
		Choice(Spanish ? TEXT("Volver") : TEXT("Back to setup"), ControlCommand(TEXT("Local.Report"), -1), 925, 6, 195, 40, true, FString());
		FTCType::Draw(Sheet, Canvas, Font, UiNow);
		DrawMatchReport(Font, Top + 82, 0, Left + 100);
		return;
	}
	if (Report.Report.bShown)
		Choice(Spanish ? TEXT("Informe") : TEXT("Match report"), Action(TEXT("Local.Report")), 385, 6, 130, 40, true, Report.ResultLine);
	const bool Tutorial = FParse::Param(FCommandLine::Get(), TEXT("TCTutorial"));
	LanguageAndQuit();
	if (Online)
	{
		const FString Back = Now < Network.ConfirmUntil ? (Spanish ? TEXT("¿Cerrar para todos?") : TEXT("Close for everyone?")) :
			Network.Hosting() ? (Spanish ? TEXT("Cerrar sala") : TEXT("Close room")) : (Spanish ? TEXT("Salir de la sala") : TEXT("Leave room"));
		Choice(Back, Action(TEXT("Private.Back")), 577, 6, 222, 40, true, TEXT("Esc"));
		Label(Network.Hosting() ? (Spanish ? TEXT("SALA PRIVADA   /   ANFITRIÓN") : TEXT("PRIVATE ROOM   /   HOST")) :
			(Spanish ? TEXT("SALA PRIVADA   /   INVITADO") : TEXT("PRIVATE ROOM   /   GUEST")), 0, 86, 15, Gold, true);
	}
	else if (Solo)
	{
		Choice(Spanish ? TEXT("Partida local") : TEXT("Skirmish"), Action(TEXT("Private.Back")), 631, 6, 168, 40, true, TEXT("Esc"));
		Label(Spanish ? TEXT("CAMPAÑA LOCAL") : TEXT("SOLO CAMPAIGN"), 0, 86, 15, Gold, true);
	}
	else
	{
		if (Network.Enabled())
		{
			Choice(Spanish ? TEXT("Multijugador") : TEXT("Multiplayer"), Action(TEXT("Private.Open")), 528, 6, 151, 40, true, Spanish ? TEXT("2 o 3 jugadores") : TEXT("2 or 3 players"));
			Choice(WorldTitle, Action(TEXT("Private.SoloWorld")), 444, 99, 206, 40, Network.CanHost(),
				Spanish ? TEXT("Campaña contra la IA") : TEXT("Campaign against AI"), false, true);
		}
		Choice(Tutorial ? (Spanish ? TEXT("Partida local") : TEXT("Skirmish")) : TEXT("Tutorial"),
			Action(TEXT("Local.Switch")), Tutorial ? 665 : 692, 6, Tutorial ? 134 : 107, 40, true, FString());
		Label(Spanish ? TEXT("PARTIDA LOCAL") : TEXT("LOCAL SKIRMISH"), 0, 86, 15, Gold, true);
	}
	Label(Campaign ? WorldTitle : TC_T(FTCLobbySettings::ModeName(Lobby.Room().Mode)), 0, 105, 34, Ivory, true);
	FString Objective = TC_T(FTCLobbySettings::ModeInfo(Lobby.Room().Mode));
	if (Campaign) Objective = Spanish ?
		TEXT("Explora el continente. Destruye las bases regionales y ocupa el territorio con infantería. Gana al controlar el 60 % de las regiones o al eliminar a tus rivales.") :
		TEXT("Scout the continent. Destroy regional bases and claim territory with infantry. Hold 60% of the regions or outlast every rival to win.");
	if (Lobby.Room().Mode == TEXT("horde")) Objective += FTCHudFit::HordeRecordText(State);
	const TArray<FString> Description = FTCPaint::Wrap(Objective, 650, 17, false, Measure);
	for (int32 Index = 0; Index < FMath::Min(3, Description.Num()); ++Index)
		Label(Description[Index], 0, 150 + Index * 20, 17, Muted);

	auto SettingTitle = [Spanish](const FTCLobbyControl& Control) -> FString
	{
		if (Spanish && Control.Kind == ETCLobbySetting::WorldSize) return TEXT("Tamaño del mundo");
		return TC_T(Control.Title);
	};
	auto Setting = [&](const FTCLobbyControl& Control, float Across, float Down, float Width)
	{
		FTCUiCommand Command(ETCUiAction::LobbySetting);
		Command.Unit = LexToString(Control.Kind);
		Command.Group = Control.Slot;
		const FTCLobbyChoice* Pending = Control.bPending ? Control.Find(Control.PendingValue) : nullptr;
		FString Value = Pending ? Pending->Label : Control.CurrentLabel;
		if (Control.Kind == ETCLobbySetting::WorldSize)
		{
			const bool Massive = (Pending ? Pending->Value : Control.CurrentValue) == TEXT("massive");
			Value = Massive ? (Spanish ? TEXT("Inmenso  /  128 regiones") : TEXT("Massive  /  128 regions")) :
				(Spanish ? TEXT("Enorme  /  64 regiones") : TEXT("Huge  /  64 regions"));
		}
		Choice(TC_T(Value), Command, Across, Down, Width, 38, Control.bEditable, Control.bEditable ? SettingTitle(Control) : Control.Why, false, true);
	};
	auto Field = [&](ETCLobbySetting Kind, float Across, float Down, float Width)
	{
		const FTCLobbyControl Control = Lobby.Control(Kind);
		if (!Control.bShown) return;
		Label(SettingTitle(Control).ToUpper(), Across, Down, 14, Muted, true);
		Setting(Control, Across, Down + 21, Width);
	};
	if (Campaign) Field(ETCLobbySetting::WorldSize, 0, 218, 307);
	else if (Online) Field(ETCLobbySetting::Map, 0, 218, 307);
	else
	{
		Field(ETCLobbySetting::Mode, 0, 218, 210);
		Field(ETCLobbySetting::Map, 222, 218, 250);
		Field(ETCLobbySetting::Army, 484, 218, 166);
	}
	const FTCOptionControl Weather = Game->Options.Control(ETCMatchOption::Weather);
	if (Weather.bShown)
	{
		FTCUiCommand Command(ETCUiAction::MatchOption);
		Command.Unit = LexToString(ETCMatchOption::Weather);
		Label(TC_T(Weather.Title).ToUpper(), Network.InRoom() ? 320 : 0, Network.InRoom() ? 218 : 289, 14, Muted, true);
		Choice(TC_T(Weather.CurrentLabel), Command, Network.InRoom() ? 320 : 0, Network.InRoom() ? 239 : 310, Network.InRoom() ? 330 : 307, 38, Weather.bEditable, Weather.Tooltip, false, true);
	}
	int32 Connected = 0;
	for (const FTCLobbyPlayer& Player : State.Roster) if (Player.bConnected) ++Connected;
	const bool Ready = State.Roster.Num() == Capacity && Connected == Capacity;
	const bool NeedTeams = Trio && Ready && Lobby.TeamsInUse().Num() < 2;
	const FTCSaveListView Saves = Game->Persistence.SaveList(State);
	const bool ShowSaves = Saves.bShown && (!Online || (Campaign && Network.Hosting() && Ready));
	const FString Copy = Now < Network.CopiedUntil ? (Spanish ? TEXT("Copiada") : TEXT("Copied")) :
		(Spanish ? TEXT("Copiar invitación") : TEXT("Copy invite"));
	if (Trio)
	{
		Label(Spanish ? TEXT("Tres equipos o dos aliados contra un rival.") :
			TEXT("Three teams for free-for-all. Pair two players for 2 vs 1."), 0, 291, 16, Muted, false, ShowSaves ? 440 : 650);
		if (ShowSaves) Choice(Copy, Action(TEXT("Private.Copy")), 454, 284, 196, 34, true, TEXT("Ctrl + C"));
	}
	else if (Campaign)
	{
		Label(Spanish ? TEXT("Sin límite de tiempo. Guardado automático cada 2 minutos.") :
			TEXT("No time limit. Autosaves every 2 minutes."), 0, 304, 17, Muted, false, ShowSaves && Online ? 435 : 650);
		if (ShowSaves && Online) Choice(Copy, Action(TEXT("Private.Copy")), 454, 294, 196, 40, true, TEXT("Ctrl + C"));
	}
	else if (Online)
	{
		Label(TC_T(Weather.Tooltip), 0, 294, 17, Muted);
		Label(Spanish ? TEXT("Ejército estándar    /    Cada comandante elige su facción.") :
			TEXT("Standard army    /    Each commander chooses their faction."), 0, 321, 17, Muted);
	}
	else if (Lobby.Room().Mode == TEXT("assault")) Field(ETCLobbySetting::Defender, 319, 289, 331);
	else
	{
		Label(Spanish ? TEXT("Clic izquierdo para avanzar.") : TEXT("Left click for the next option."), 328, 300, 16, Muted);
		Label(Spanish ? TEXT("Clic derecho para retroceder.") : TEXT("Right click to go back."), 328, 321, 16, Muted);
	}
	const float FirstRow = Trio ? 349 : 396;
	Label(Spanish ? TEXT("COMANDANTES") : TEXT("COMMANDERS"), 0, FirstRow - 28, 15, Gold, true);
	Sheet.Rect(Left + 132, Top + FirstRow - 18, 518, 1, Rule);
	for (int32 Slot = 0; Slot < (Online ? Capacity : FMath::Min(2, State.Roster.Num())); ++Slot)
	{
		const float Down = FirstRow + Slot * 47;
		if (!State.Roster.IsValidIndex(Slot))
		{
			Sheet.Rect(Left, Top + Down, 4, 38, Rule);
			Label((Spanish ? TEXT("Esperando al jugador ") : TEXT("Waiting for player ")) + FString::FromInt(Slot + 1) + TEXT("..."), 18, Down + 8, 18, Muted);
			continue;
		}
		const FTCLobbyPlayer& Player = State.Roster[Slot];
		Sheet.Rect(Left, Top + Down, 4, 38, TCCss::PlayerColour(Slot));
		if (Slot == State.LobbySeat)
		{
			const FString NameShown = Game->Form.Shown(ETCTextField::Name, Game->Controls.Name());
			Choice(NameShown, ControlCommand(TEXT("Field.Name"), -1), 8, Down, 160, 38, true, TEXT("Name"));
		}
		else Label(Player.Name, 18, Down + 8, 18, Ivory, true, 145);
		for (const FTCLobbyControl& Control : Lobby.SeatControls(Slot))
		{
			if (!Control.bShown) continue;
			if (Control.Kind == ETCLobbySetting::Team)
			{
				if (Network.InRoom() && !(Trio && Control.bEditable)) Label(TC_T(Control.CurrentLabel), 188, Down + 9, 17, Muted, true, 96);
				else Setting(Control, 178, Down, 103);
			}
			if (Control.Kind == ETCLobbySetting::Faction) Setting(Control, 291, Down, 131);
			if (Control.Kind == ETCLobbySetting::Level) Setting(Control, 432, Down, 118);
		}
		const FTCOptionControl Kick = Game->Options.Control(ETCMatchOption::Kick, Slot);
		if (Online)
		{
			const bool Mine = Slot == State.LobbySeat;
			const bool Ally = State.Roster.IsValidIndex(State.LobbySeat) && Player.Team == State.Roster[State.LobbySeat].Team;
			const FString Role = Mine ? (Spanish ? TEXT("Tú") : TEXT("You")) :
				Ally ? (Spanish ? TEXT("Aliado") : TEXT("Ally")) : (Spanish ? TEXT("Rival") : TEXT("Opponent"));
			const FLinearColor Light = Player.bConnected ? TCCss::Hex(0x9bdbb2) : Gold;
			Sheet.Rect(Left + 444, Top + Down + 16, 7, 7, Light);
			Label(Player.bConnected ? Role : (Spanish ? TEXT("Sin conexión") : TEXT("Offline")), 462, Down + 9, 17, Light, true, 180);
		}
		else if (Kick.bShown)
		{
			FTCUiCommand Command(ETCUiAction::MatchOption);
			Command.Unit = LexToString(ETCMatchOption::Kick);
			Command.Group = Slot;
			Choice(TC_T(Kick.Title), Command, 560, Down, 90, 38, Kick.bEditable, Kick.Tooltip);
		}
	}
	const bool CanStart = Lobby.StartAllowed() && (!Network.InRoom() || (Lobby.PendingCount() == 0 && Game->Options.PendingCount() == 0));
	const bool CanAdd = !Online && State.bAmHost && State.LobbyPlayers == 1 && State.Mode != TEXT("tutorial") && Game->Controls.SeatLimit() > 1;
	if (CanAdd)
		Choice(TC_T(TEXT("+ Add AI player")), FTCUiCommand(ETCUiAction::AddAi), 0, 443, 266, 38, true, FString(), !CanStart);
	if (Online && !ShowSaves)
	{
		Sheet.Rect(Left, Top + 503, 650, 1, Rule);
		if (Network.Hosting())
		{
			Label(Spanish ? TEXT("INVITACIÓN PRIVADA") : TEXT("PRIVATE INVITE"), 0, 525, 15, Gold, true);
			Label(Network.Invite.Code(), 0, 549, 21, Ivory, true, 444);
			Choice(Copy, Action(TEXT("Private.Copy")), 454, 526, 196, 49, true, TEXT("Ctrl + C"), !Ready);
		}
		else
		{
			Label(Spanish ? TEXT("SALA PRIVADA") : TEXT("PRIVATE ROOM"), 0, 525, 15, Gold, true);
			Label(Spanish ? TEXT("El anfitrión elige el mapa, el clima y cuándo empezar.") :
				TEXT("The host chooses the map, weather and when to start."), 0, 551, 18, Muted);
		}
	}
	else if (ShowSaves)
	{
		const int32 LastPage = (Saves.Rows.Num() - 1) / 2;
		Game->LocalSavePage = FMath::Min(LastPage, Game->LocalSavePage);
		Label(TC_T(Saves.Heading).ToUpper(), 0, 500, 15, Gold, true);
		if (LastPage > 0)
		{
			const int32 Page = Game->LocalSavePage;
			Choice(TEXT("<"), ControlCommand(TEXT("Local.Saves"), Page - 1), 501, 492, 42, 30, Page > 0, FString());
			Label(FString::Printf(TEXT("%d / %d"), Page + 1, LastPage + 1), 555, 497, 16, Ivory);
			Choice(TEXT(">"), ControlCommand(TEXT("Local.Saves"), Page + 1), 608, 492, 42, 30, Page < LastPage, FString());
		}
		for (int32 Index = 0; Index < 2; ++Index)
		{
			const int32 RowIndex = Game->LocalSavePage * 2 + Index;
			if (!Saves.Rows.IsValidIndex(RowIndex)) break;
			const FTCSaveRow& Row = Saves.Rows[RowIndex];
			FTCUiCommand Load(ETCUiAction::LoadSave);
			Load.Unit = Row.Id;
			const float Down = 528 + Index * 40;
			const FString Title = Row.bWorld ? Row.RegionsTotal + (Spanish ? TEXT(" reg.  /  ") : TEXT(" regions  /  ")) + Row.Minutes + TEXT(" min") :
				TC_T(FTCPersistence::ModeName(Row.Mode)) + TEXT(", ") + Row.Minutes + TEXT(" min");
			FString Stamp;
			if (Row.bHasSavedAt && Row.SavedAtMs >= 0 && Row.SavedAtMs < 10000000000000LL)
			{
				const FDateTime Local = FDateTime::FromUnixTimestamp(Row.SavedAtMs / 1000) + FTCPersistence::LocalUtcOffsetAt(Row.SavedAtMs);
				Stamp = Local.ToString(TEXT("%Y-%m-%d  %H:%M:%S"));
			}
			const FString Names = (Row.bAuto ? FString(TEXT("Auto  ·  ")) : FString()) + FString::Join(Row.Names, TEXT(", "));
			Label(Title, 0, Down + 6, 17, Ivory, true, 173);
			Label(Stamp, 184, Down + 7, 16, Muted, false, 161);
			Label(Names, 356, Down + 7, 16, Muted, false, 184);
			Choice(TC_T(Saves.LoadLabel), Load, 550, Down, 100, 33, Saves.bLoadButtons, Stamp + TEXT("  ·  ") + Names);
		}
	}
	else
	{
		Sheet.Rect(Left, Top + 514, 650, 1, Rule);
		Label(Spanish ? TEXT("CONDICIONES DEL TERRENO") : TEXT("FIELD CONDITIONS"), 0, 533, 15, Gold, true);
		Label(TC_T(Weather.Tooltip), 0, 558, 17, Muted);
	}
	FString Footer = Report.bResult ? TC_T(Report.ResultLine) : FString();
	if (Online)
	{
		if (Network.Problem != FTCPrivateGame::EProblem::None) Footer = Network.ProblemText(Spanish);
		else if (Network.Hosting() && !Ready)
			Footer = Network.Invite.Address == TEXT("127.0.0.1") ? (Spanish ? TEXT("Solo se puede usar en este equipo.") : TEXT("This invite works on this computer only.")) :
				(Spanish ? TEXT("Comparte esta invitación con los demás.") : TEXT("Share this invite with the other players."));
		else if (NeedTeams)
			Footer = Spanish ? TEXT("Se necesitan al menos dos equipos.") : TEXT("Choose at least two different teams.");
		else if (State.bAmHost && !CanStart && Lobby.Room().Spawns < Capacity)
			Footer = Spanish ? TEXT("Elige un mapa con más posiciones iniciales.") : TEXT("Choose a map with more starting positions.");
	}
	else if (!CanStart && !CanAdd) Footer = TC_T(Lobby.StartLine());
	if (Status.Num()) Footer = Status.Last().Shown;
	Label(Footer, 0, 621, 17, Gold);
	const FTCMapPreview Preview = Game->Options.Preview();
	const FString MapName = Preview.Info.Num() ? Preview.Info[0].Text : FTCLobbySettings::PrettyMap(Lobby.Room().MapName);
	Sheet.Rect(Left + 684, Top + 88, 1, 560, Rule);
	Label(Campaign ? (Spanish ? TEXT("MAPA GENERADO") : TEXT("GENERATED MAP")) :
		(Spanish ? TEXT("MAPA TÁCTICO") : TEXT("TACTICAL MAP")), 720, 86, 15, Gold, true);
	Label(Campaign ? (Spanish ? TEXT("Continente inexplorado") : TEXT("Uncharted continent")) : TC_T(MapName), 720, 107, 28, Ivory, true, 396);
	const FVector2D Origin(Left + 732, Top + 158);
	constexpr float Side = 376;
	Sheet.Frame(Origin.X - 6, Origin.Y - 6, Side + 12, Side + 12, Rule, 2);
	FString Details;
	for (int32 Index = 1; Index < Preview.Info.Num(); ++Index)
	{
		if (Index == 2) continue;
		const FString Detail = TC_T(Preview.Info[Index].Text);
		const FString Next = Details.IsEmpty() ? Detail : Details + TEXT("  /  ") + Detail;
		if (Measure(Next, 16, false, 0) <= 390) Details = Next;
	}
	if (Campaign)
	{
		const bool Massive = Lobby.Room().WorldSize == TEXT("massive");
		Details = Massive ? TEXT("2,048 × 1,024 m") : TEXT("1,024 × 1,024 m");
		Details += Spanish ? TEXT("    /    Explora para revelar el mapa") : TEXT("    /    Explore to reveal terrain");
	}
	Label(Details, 727, 551, 16, Muted, false, 390);
	FString StartTitle = Spanish ? TEXT("INICIAR PARTIDA") : TEXT("START MATCH");
	if (Online && !Ready)
		StartTitle = Spanish ? FString::Printf(TEXT("ESPERANDO   /   %d DE %d"), Connected, Capacity) :
			FString::Printf(TEXT("WAITING   /   %d OF %d"), Connected, Capacity);
	else if (Online && !State.bAmHost) StartTitle = Spanish ? TEXT("ESPERANDO AL ANFITRIÓN") : TEXT("WAITING FOR HOST");
	else if (NeedTeams) StartTitle = Spanish ? TEXT("SEPARA LOS EQUIPOS") : TEXT("SPLIT TEAMS");
	Choice(StartTitle, FTCUiCommand(ETCUiAction::Start), 720, 591, 400, 57, CanStart, Online ? FString() : Lobby.StartLine(), true);
	FTCType::Draw(Sheet, Canvas, Font, UiNow);
	if (!Campaign) Game->Options.DrawPreview(Canvas, Font, Origin, Side, false);
	FTCPaint Grid;
	if (Campaign) Grid.Gradient(Origin.X, Origin.Y, Side, Side, TCCss::Hex(0x284945), TCCss::Hex(0x102626));
	for (int32 Index = 0; Index <= 8; ++Index)
	{
		const float Offset = Index * Side / 8;
		Grid.Rect(Origin.X + Offset, Origin.Y, 1, Side, TCCss::Hex(0xfff9db, .13f));
		Grid.Rect(Origin.X, Origin.Y + Offset, Side, 1, TCCss::Hex(0xfff9db, .13f));
		Grid.Rect(Origin.X + Offset, Origin.Y - 6, 1, 6, Gold);
		Grid.Rect(Origin.X - 6, Origin.Y + Offset, 6, 1, Gold);
	}
	if (Campaign)
	{
		// An uncharted sheet carries a compass rose. A real map would give
		// away terrain that neither commander has explored.
		const FVector2D Centre = Origin + FVector2D(Side / 2, Side / 2);
		auto Point = [&](float Degrees, float Radius)
		{
			const float A = FMath::DegreesToRadians(Degrees);
			return Centre + FVector2D(FMath::Sin(A), -FMath::Cos(A)) * Radius;
		};
		for (int32 I = 0; I < 120; ++I)
		{
			const float A = I * 3.f;
			for (float R : { 22.f, 89.f, 116.f, 130.f })
				Grid.Line(Point(A, R), Point(A + 3, R), R == 130 ? Gold : TCCss::Hex(0x93b3a0, .6f), R == 130 ? 1.5f : 1.f);
			Grid.Line(Point(A, I % 5 ? 124 : 118), Point(A, 130), I % 5 ? Muted : Gold, I % 5 ? 1.f : 2.f);
		}
		for (int32 I = 0; I < 8; ++I)
		{
			const float A = I * 45.f;
			const FVector2D Tip = Point(A, I % 2 ? 76 : 109);
			const FLinearColor Edge = I % 2 ? Muted : I == 0 ? Gold : Ivory;
			Grid.Line(Point(A - 22.5f, 22), Tip, Edge, 1.5f);
			Grid.Line(Point(A + 22.5f, 22), Tip, Edge, 1.5f);
			Grid.Line(Point(A, 22), Tip, Edge, 2.f);
			if (I % 2 == 0)
			{
				const TCHAR* Direction = I == 0 ? TEXT("N") : I == 2 ? TEXT("E") : I == 4 ? TEXT("S") : Spanish ? TEXT("O") : TEXT("W");
				const FVector2D Mark = Point(A, 154);
				Grid.Text(Direction, Mark.X, Mark.Y - 13, 22, Edge, true, ETCPaintAlign::Centre);
			}
		}
		Grid.Rect(Centre.X - 4, Centre.Y - 4, 8, 8, Gold);
	}
	FTCType::Draw(Grid, Canvas, Font, UiNow);
}
