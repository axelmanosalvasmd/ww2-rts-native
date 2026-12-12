#include "Net/TCPrivateInvite.h"

#if WITH_DEV_AUTOMATION_TESTS
#include "Net/TCConnection.h"
#include "Client/TCLobbySettings.h"
#include "Client/TCMatchControls.h"
#include "Client/TCPrivateGame.h"
#include "Misc/AutomationTest.h"
#include "Serialization/JsonReader.h"
#include "Serialization/JsonSerializer.h"

IMPLEMENT_SIMPLE_AUTOMATION_TEST(FTCPrivateInviteTest, "ThreeCrossroads.Session.PrivateInvite", EAutomationTestFlags::EditorContext | EAutomationTestFlags::ClientContext | EAutomationTestFlags::EngineFilter)
bool FTCPrivateInviteTest::RunTest(const FString&)
{
	FTCPrivateGame Guest;
	Guest.bGuestOnly = true;
	Guest.Page = FTCPrivateGame::EPage::Setup;
	TestTrue(TEXT("a guest can join without a local server"), Guest.Enabled() && Guest.ShowingSetup());
	Guest.Launcher = TEXT("unused");
	Guest.Addresses.Add(TEXT("127.0.0.1"));
	TestFalse(TEXT("a guest cannot start a host"), Guest.CanHost());
	FTCPrivateInvite Invite;
	const FString Code = TEXT("TC1-192.168.2.8-49152-a901bcdef234");
	TestTrue(TEXT("pasted text is case insensitive"), FTCPrivateInvite::Parse(TEXT("  ") + Code.ToUpper() + TEXT("\n"), Invite));
	TestEqual(TEXT("canonical invite"), Invite.Code(), Code);
	TestTrue(TEXT("the intended socket and room"), Invite.Matches(TEXT("ws://192.168.2.8:49152/ws"), TEXT("a901bcdef234")));
	TestFalse(TEXT("no different socket"), Invite.Matches(TEXT("ws://192.168.2.8:49153/ws"), Invite.Room));
	TestFalse(TEXT("the server compares exact room codes"), Invite.Matches(Invite.Url(), Invite.Room.ToUpper()));
	for (const TCHAR* Ip : { TEXT("127.0.0.1"), TEXT("10.9.8.7"), TEXT("172.16.0.1"), TEXT("172.31.1.5"), TEXT("100.64.0.1"), TEXT("100.127.1.1") })
		TestTrue(Ip, FTCPrivateInvite::PrivateAddress(Ip));
	for (const TCHAR* Ip : { TEXT("0.0.0.0"), TEXT("127.0.0.2"), TEXT("172.15.1.1"), TEXT("172.32.0.1"), TEXT("100.63.0.1"), TEXT("100.128.0.1"),
		TEXT("192.168.1.256"), TEXT("10.2.03.4"), TEXT("10..2.3"), TEXT("10.0.1"), TEXT("10.0.0.1."), TEXT("10.0.0.1@host"), TEXT("169.254.1.1"), TEXT("example.org") })
		TestFalse(Ip, FTCPrivateInvite::PrivateAddress(Ip));
	for (const TCHAR* Bad : { TEXT("TC2-10.0.0.1-4096-012345abcdef"), TEXT("TC1-10.0.0.1-80-012345abcdef"),
		TEXT("TC1-10.0.0.1-65536-012345abcdef"), TEXT("TC1-10.0.0.1-04096-012345abcdef"), TEXT("TC1-10.0.0.1-4096-012345abcdeg"),
		TEXT("TC1-10.0.0.1-4096-012345abcdef-extra"), TEXT("TC1-10.0.0.1-4096-012345abcde"), TEXT("ws://10.0.0.1:4096/ws") })
		TestFalse(Bad, FTCPrivateInvite::Parse(Bad, Invite));
	TestTrue(TEXT("failed parsing clears the old endpoint"), Invite.Address.IsEmpty() && Invite.Port.IsEmpty() && Invite.Room.IsEmpty());
	FTCTextFields Form;
	Form.Begin(ETCTextField::Invite, TEXT("partially typed"));
	Form.Paste(Code.ToLower());
	TestEqual(TEXT("paste replaces an incomplete invite"), Form.Buffer, Code);
	Form.Paste(TEXT("unrelated clipboard text"));
	TestTrue(TEXT("unrelated text is never shown as a code"), Form.Buffer.IsEmpty());
	const FString World = Code.Replace(TEXT("TC1-"), TEXT("TCW-"));
	Form.Paste(World.ToLower());
	TestEqual(TEXT("World invite round trip"), Form.Buffer, World);
	TestTrue(TEXT("pasting a campaign code never requests solo"), FTCPrivateInvite::Parse(World, Invite) && Invite.bWorld && !Invite.bSolo);
	Invite.bSolo = true;
	TestFalse(TEXT("solo is loopback only"), Invite.Matches(Invite.Url(), Invite.Room));
	for (const TCHAR* Prefix : {TEXT("TC3-"), TEXT("TCW3-")})
	{
		const FString Trio = Code.Replace(TEXT("TC1-"), Prefix);
		Form.Paste(Trio.ToLower());
		TestTrue(TEXT("three-seat invitation survives paste"), FTCPrivateInvite::Parse(Form.Buffer, Invite)
			&& Invite.Capacity() == 3 && !Invite.bSolo && Invite.Code() == Trio);
	}
	return true;
}

IMPLEMENT_SIMPLE_AUTOMATION_TEST(FTCPrivateAdmissionTest, "ThreeCrossroads.Session.PrivateAdmission", EAutomationTestFlags::EditorContext | EAutomationTestFlags::ClientContext | EAutomationTestFlags::EngineFilter)
bool FTCPrivateAdmissionTest::RunTest(const FString&)
{
	const FString Lobby = TEXT(R"({"t":"lobby","proto":0,"code":"012345abcdef","publicUrl":"tc1://owner-r1/012345abcdef","state":"lobby","mode":"conquest","army":"standard","mapName":"default","maps":["default"],"spawns":3,"weather":"map","sandbox":false,"listed":false,"role":"commander","amHost":true,"you":0,"host":0,"spectator":false,"spectators":[],"operatives":[],"players":[{"name":"Alder","team":0,"faction":0,"ai":false,"connected":true},{"name":"Fern","team":1,"faction":1,"ai":false,"connected":true}]})");
	const FString Start = TEXT(R"({"t":"start","matchId":1})");
	const FString View = TEXT(R"({"t":"s","tick":8})");
	const FTCPrivateInvite Invite{ TEXT("10.1.2.3"), TEXT("49152"), TEXT("012345abcdef") };
	FTCConnection::FSettings S;
	S.Url = Invite.Url(); S.Room = Invite.Room; S.PrivateInvite = Invite;
	auto Command = [](const TCHAR* Type)
	{
		const auto Message = MakeShared<FJsonObject>();
		Message->SetStringField(TEXT("t"), Type);
		return Message;
	};
	const auto C = MakeShared<FTCConnection>(S);
	C->bRunning = true;
	TArray<FString> Raw, Parsed;
	C->OnText = [&](const FString& Text) { Raw.Add(Text); };
	C->OnMessage = [&](const FJsonObject& M, int32) { Parsed.Add(M.GetStringField(TEXT("t"))); };
	for (int32 Round = 0; Round < 2; ++Round)
	{
		TestFalse(TEXT("each socket needs admission"), C->PrivateReady());
		TestTrue(TEXT("no order before admission"), C->TrySend(Command(TEXT("start"))) == ETCSendResult::ProfileRefused);
		C->ReceiveText(Start, C->Generation);
		C->ReceiveText(View, C->Generation);
		TestTrue(TEXT("neither decoder sees an early match"), Raw.IsEmpty() && Parsed.IsEmpty());
		C->ReceiveText(Lobby, C->Generation);
		TestTrue(TEXT("confirmed seat before the held match"), C->PrivateReady() && Raw == TArray<FString>{Lobby, Start, View}
			&& Parsed == TArray<FString>{TEXT("lobby"), TEXT("start"), TEXT("s")});
		TestTrue(TEXT("start reaches the socket"), C->TrySend(Command(TEXT("start"))) == ETCSendResult::NotOpen);
		for (const TCHAR* Type : { TEXT("save"), TEXT("loadSave"), TEXT("addAi"), TEXT("handAi"), TEXT("spectate"), TEXT("leave") })
			TestTrue(Type, C->TrySend(Command(Type)) == ETCSendResult::ProfileRefused);
		Raw.Reset(); Parsed.Reset();
		const uint64 Retired = C->Generation;
		C->Retire(false);
		C->ReceiveText(Lobby, Retired);
	}
	for (const FString& Rejected : { Lobby.Replace(TEXT("\"proto\":0,"), TEXT("")), Lobby.Replace(TEXT("\"proto\":0"), TEXT("\"proto\":1")),
		Lobby.Replace(TEXT("owner-r1"), TEXT("prototype")), Lobby.Replace(TEXT("publicUrl"), TEXT("absent")),
		Lobby.Replace(TEXT("012345abcdef"), TEXT("aaaaaaaaaaaa")), Lobby.Replace(TEXT("\"listed\":false"), TEXT("\"listed\":true")),
		Lobby.Replace(TEXT("\"ai\":false"), TEXT("\"ai\":true")), Lobby.Replace(TEXT("conquest"), TEXT("horde")),
		Lobby.Replace(TEXT("\"spectator\":false"), TEXT("\"spectator\":true")), Lobby.Replace(TEXT("\"you\":0"), TEXT("\"you\":3")) })
	{
		C->bRunning = true;
		C->ReceiveText(Start, C->Generation);
		C->ReceiveText(Rejected, C->Generation);
		TestTrue(TEXT("wrong lobby drops held packets and stops retries"), !C->IsRunning() && !C->PrivateReady() && Raw.IsEmpty() && Parsed.IsEmpty() && C->PendingHostMessages.IsEmpty());
	}
	TSharedPtr<FJsonObject> L;
	if (!FJsonSerializer::Deserialize(TJsonReaderFactory<>::Create(Lobby), L)) return false;
	FTCPrivateInvite World{ TEXT("127.0.0.1"), TEXT("49152"), Invite.Room, true };
	TestFalse(TEXT("World invites refuse a Rust lobby"), World.AcceptsLobby(*L));
	const FString Campaign = Lobby.Replace(TEXT("\"proto\":0,"), TEXT("")).Replace(TEXT("conquest"), TEXT("world"))
		.Replace(TEXT("\"default\",\"maps\""), TEXT("\"world\",\"worldSize\":\"huge\",\"maps\""))
		.Replace(TEXT("owner-r1"), TEXT("world")).Replace(TEXT("\"code\":\"012345abcdef\""), TEXT("\"code\":\"worldduo\""));
	TSharedPtr<FJsonObject> W;
	if (!FJsonSerializer::Deserialize(TJsonReaderFactory<>::Create(Campaign), W)) return false;
	TestTrue(TEXT("a World invite requires the corresponding host"), World.AcceptsLobby(*W) && !Invite.AcceptsLobby(*W));
	S.PrivateInvite = World;
	S.Url = World.Url();
	const auto WC = MakeShared<FTCConnection>(S);
	WC->bRunning = true;
	WC->OnText = [&](const FString& Text) { Raw.Add(Text); };
	WC->ReceiveText(Start, WC->Generation);
	WC->ReceiveText(View, WC->Generation);
	WC->ReceiveText(Campaign, WC->Generation);
	TestTrue(TEXT("the private reference path publishes its lobby before the reconnect"), WC->PrivateReady() && Raw == TArray<FString>{Campaign, Start, View});
	TestTrue(TEXT("World allows saving"), WC->TrySend(Command(TEXT("save"))) == ETCSendResult::NotOpen);
	TestTrue(TEXT("no AI in two-player World"), WC->TrySend(Command(TEXT("addAi"))) == ETCSendResult::ProfileRefused);
	// zlib level 1, a cell and its two material layers from a World start.
	const FString Explored = TEXT(R"({"t":"start","map":{"layers":{}},"tcTerrain":{"bytes":84,"zlib":"eAGrVkpOzckpVrKKjjbVUfJX0jHQMYiN1VHKTSxJLcpMBMtUKyUrWZkixJSslMrz81OUamN1lNKL8kvzUnyRVMfWAgBS5xth"}})");
	bool bTerrainRestored = false;
	WC->OnMessage = [&](const FJsonObject& M, int32)
	{
		const auto& Layers = M.GetObjectField(TEXT("map"))->GetObjectField(TEXT("layers"));
		bTerrainRestored = !M.HasField(TEXT("tcTerrain")) && M.GetArrayField(TEXT("cells")).Num() == 1 &&
			Layers->GetArrayField(TEXT("materials")).Num() == 1 && Layers->GetArrayField(TEXT("groundMaterials")).IsEmpty();
	};
	WC->ReceiveText(Explored, WC->Generation);
	TestTrue(TEXT("original wire to Rust, complete terrain to the renderer"), Raw.Last() == Explored && bTerrainRestored);
	bTerrainRestored = false;
	WC->ReceiveText(Explored.Replace(TEXT(":84,"), TEXT(":134217729,")), WC->Generation);
	TestTrue(TEXT("oversized terrain stops before touching either decoder"), !WC->IsRunning() && !bTerrainRestored && Raw.Num() == 4);
	Raw.Reset();
	W->SetStringField(TEXT("publicUrl"), TEXT("tc1://world/000000000000"));
	TestFalse(TEXT("campaign must match this launch"), World.AcceptsLobby(*W));
	W->SetStringField(TEXT("publicUrl"), TEXT("tc1://world/") + Invite.Room);
	W->SetStringField(TEXT("code"), TEXT("worldsolo"));
	W->GetArrayField(TEXT("players"))[1]->AsObject()->SetBoolField(TEXT("ai"), true);
	TestFalse(TEXT("no invite into a local campaign"), World.AcceptsLobby(*W));
	World.bSolo = true;
	TestTrue(TEXT("solo admits its AI opponent"), World.AcceptsLobby(*W));
	FTCLobbySettings WorldSettings;
	WorldSettings.SetConnectionUrl(World.Url(), 2);
	WorldSettings.ApplyLobby(*W);
	TestTrue(TEXT("campaign host starts with an AI"), WorldSettings.StartAllowed());
	W->GetArrayField(TEXT("players"))[1]->AsObject()->SetBoolField(TEXT("connected"), false);
	WorldSettings.ApplyLobby(*W);
	TestFalse(TEXT("no start with an offline seat"), WorldSettings.StartAllowed());
	W->SetStringField(TEXT("state"), TEXT("play"));
	FTCMatchControls WorldControls;
	WorldControls.SetConnectionUrl(World.Url(), 2);
	WorldControls.ApplyLobby(*W);
	TestTrue(TEXT("World host has a save button"), WorldControls.MenuControl(ETCMatchControl::Save, -1, 1).bShown);
	TestFalse(TEXT("restart waits for both seats"), WorldControls.MenuControl(ETCMatchControl::Restart, -1, 1).bEnabled);
	S.Url = Invite.Url();
	FTCLobbySettings Settings;
	Settings.SetConnectionUrl(S.Url, 2);
	Settings.ApplyLobby(*L);
	TestTrue(TEXT("private host can start with two players"), Settings.StartAllowed());
	FTCMatchControls Controls;
	Controls.SetConnectionUrl(S.Url, 2);
	L->SetStringField(TEXT("state"), TEXT("play"));
	Controls.ApplyLobby(*L);
	TestTrue(TEXT("host can restart"), Controls.MenuControl(ETCMatchControl::Restart, -1, 1).bEnabled);
	TestFalse(TEXT("private game hides saves"), Controls.MenuControl(ETCMatchControl::Save, -1, 1).bShown);
	L->SetBoolField(TEXT("amHost"), false);
	L->SetNumberField(TEXT("you"), 1);
	Controls.ApplyLobby(*L);
	TestFalse(TEXT("guest cannot restart"), Controls.MenuControl(ETCMatchControl::Restart, -1, 1).bShown);
	L->SetStringField(TEXT("state"), TEXT("lobby"));
	Settings.ApplyLobby(*L);
	TestFalse(TEXT("guest cannot start"), Settings.StartAllowed());
	L->SetBoolField(TEXT("amHost"), true);
	L->SetNumberField(TEXT("you"), 0);
	L->GetArrayField(TEXT("players"))[1]->AsObject()->SetBoolField(TEXT("connected"), false);
	Settings.ApplyLobby(*L);
	TestFalse(TEXT("no start against a disconnected opponent"), Settings.StartAllowed());
	L->GetArrayField(TEXT("players"))[1]->AsObject()->SetBoolField(TEXT("connected"), true);
	Settings.Reset();
	Settings.ApplyLobby(*L);
	TestFalse(TEXT("leaving cannot approve another room"), Settings.StartAllowed());
	FTCPrivateInvite Trio = Invite;
	Trio.bThree = true;
	L->RemoveField(TEXT("proto"));
	L->SetStringField(TEXT("code"), TEXT("conquest3"));
	L->SetStringField(TEXT("publicUrl"), TEXT("tc1://conquest3/") + Invite.Room);
	Settings.SetConnectionUrl(Trio.Url(), 3);
	Settings.ApplyLobby(*L);
	TestTrue(TEXT("a third commander can still join"), Trio.AcceptsLobby(*L) && !Settings.StartAllowed());
	L->SetStringField(TEXT("state"), TEXT("play"));
	TestFalse(TEXT("two cannot play a three-seat match"), Trio.AcceptsLobby(*L));
	L->SetStringField(TEXT("state"), TEXT("lobby"));
	TArray<TSharedPtr<FJsonValue>> Seats = L->GetArrayField(TEXT("players"));
	auto Third = MakeShared<FJsonObject>();
	Third->SetStringField(TEXT("name"), TEXT("Elm"));
	Third->SetNumberField(TEXT("team"), 2);
	Third->SetNumberField(TEXT("faction"), 2);
	Third->SetBoolField(TEXT("ai"), false);
	Third->SetBoolField(TEXT("connected"), true);
	Seats.Add(MakeShared<FJsonValueObject>(Third));
	L->SetArrayField(TEXT("players"), Seats);
	Settings.ApplyLobby(*L);
	const FTCLobbyControl Team = Settings.Control(ETCLobbySetting::Team, 2);
	TestTrue(TEXT("three human seats can start free-for-all"), Trio.AcceptsLobby(*L) && Settings.StartAllowed() && Team.bEditable && Team.Choices.Num() == 3);
	Third->SetNumberField(TEXT("team"), 0);
	Settings.ApplyLobby(*L);
	TestTrue(TEXT("two against one can start"), Settings.StartAllowed());
	Seats[1]->AsObject()->SetNumberField(TEXT("team"), 0);
	Settings.ApplyLobby(*L);
	TestFalse(TEXT("one team cannot start"), Settings.StartAllowed());
	Seats[1]->AsObject()->SetNumberField(TEXT("team"), 1);
	L->SetNumberField(TEXT("spawns"), 2);
	TestFalse(TEXT("two-spawn maps refused"), Trio.AcceptsLobby(*L));
	Trio.bWorld = true;
	W->SetStringField(TEXT("code"), TEXT("worldtrio"));
	W->SetArrayField(TEXT("players"), Seats);
	W->SetNumberField(TEXT("you"), 2);
	W->SetBoolField(TEXT("amHost"), false);
	TestTrue(TEXT("third commander can rejoin World"), Trio.AcceptsLobby(*W) && !World.AcceptsLobby(*W));
	Third->SetBoolField(TEXT("ai"), true);
	TestFalse(TEXT("three seats require three humans"), Trio.AcceptsLobby(*W));
	return true;
}
#endif
