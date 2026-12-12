#include "Net/TCPrivateInvite.h"
#include "Net/TCConnection.h"
#include "Dom/JsonObject.h"

namespace
{
	int32 Decimal(const FString& Digits, int32 Max)
	{
		if (Digits.IsEmpty() || Digits.Len() > 5 || (Digits.Len() > 1 && Digits[0] == '0')) return -1;
		int32 Value = 0;
		for (TCHAR Digit : Digits)
		{
			if (Digit < '0' || Digit > '9') return -1;
			Value = 10 * Value + Digit - '0';
		}
		return Value <= Max ? Value : -1;
	}
}

bool FTCPrivateInvite::PrivateAddress(const FString& Address)
{
	if (Address == TEXT("127.0.0.1")) return true;
	if (Address.Len() > 15) return false;
	TArray<FString> Parts;
	if (Address.ParseIntoArray(Parts, TEXT("."), false) != 4) return false;
	int32 Octets[4];
	for (int32 I = 0; I < 4; ++I)
	{
		Octets[I] = Decimal(Parts[I], 255);
		if (Octets[I] < 0) return false;
	}
	const int32 A = Octets[0], B = Octets[1];
	return A == 10 || (A == 172 && B >= 16 && B <= 31) || (A == 192 && B == 168)
		|| (A == 100 && B >= 64 && B <= 127);
}

bool FTCPrivateInvite::Parse(const FString& Text, FTCPrivateInvite& Out)
{
	Out = {};
	if (Text.Len() > 64) return false;
	TArray<FString> Parts;
	if (Text.TrimStartAndEnd().ToLower().ParseIntoArray(Parts, TEXT("-"), false) != 4 ||
		(Parts[0] != TEXT("tc1") && Parts[0] != TEXT("tcw") && Parts[0] != TEXT("tc3") && Parts[0] != TEXT("tcw3")) ||
		!PrivateAddress(Parts[1]) || Decimal(Parts[2], 65535) < 1024 ||
		Parts[3].Len() != 12) return false;
	for (TCHAR C : Parts[3]) if (!(C >= '0' && C <= '9') && !(C >= 'a' && C <= 'f')) return false;
	Out = { Parts[1], Parts[2], Parts[3], Parts[0].StartsWith(TEXT("tcw")), false, Parts[0].EndsWith(TEXT("3")) };
	return true;
}

bool FTCPrivateInvite::Matches(const FString& ActiveUrl, const FString& ActiveRoom) const
{
	FTCPrivateInvite Canonical;
	return (!bSolo || (bWorld && !bThree && Address == TEXT("127.0.0.1"))) &&
		Parse(Code(), Canonical) && ActiveUrl.Equals(Canonical.Url(), ESearchCase::CaseSensitive)
		&& ActiveRoom.Equals(Canonical.Room, ESearchCase::CaseSensitive);
}

bool FTCPrivateInvite::AcceptsLobby(const FJsonObject& Message) const
{
	// Each bundled host supplies a mode-specific URI. It identifies a compatible
	// room but cannot authenticate a peer.
	auto Is = [&](const TCHAR* Key, const FString& Expected)
	{
		FString Value;
		return Message.TryGetStringField(Key, Value) && Value.Equals(Expected, ESearchCase::CaseSensitive);
	};
	int32 Proto = -1, Seat = -1;
	bool Flag = true;
	const TArray<TSharedPtr<FJsonValue>>* Players = nullptr;
	const ETCHostKind Kind = FTCConnection::HostKindOf(Message, &Proto);
	if (bWorld)
	{
		const TCHAR* Collection = bSolo ? TEXT("worldsolo") : bThree ? TEXT("worldtrio") : TEXT("worldduo");
		if (Kind != ETCHostKind::Reference || !Is(TEXT("mode"), TEXT("world")) || !Is(TEXT("mapName"), TEXT("world")) ||
			!Is(TEXT("code"), Collection) || !Is(TEXT("publicUrl"), TEXT("tc1://world/") + Room) ||
			(!Is(TEXT("worldSize"), TEXT("huge")) && !Is(TEXT("worldSize"), TEXT("massive")))) return false;
	}
	else if (bThree)
	{
		int32 Spawns = 0;
		if (Kind != ETCHostKind::Reference || !Is(TEXT("mode"), TEXT("conquest")) || !Is(TEXT("code"), TEXT("conquest3")) ||
			!Is(TEXT("publicUrl"), TEXT("tc1://conquest3/") + Room) ||
			!Message.TryGetNumberField(TEXT("spawns"), Spawns) || Spawns < Capacity()) return false;
	}
	else if (Kind != ETCHostKind::Rust || Proto != FTCConnection::ProtocolVersion || !Is(TEXT("mode"), TEXT("conquest")) ||
		!Is(TEXT("code"), Room) || !Is(TEXT("publicUrl"), TEXT("tc1://owner-r1/") + Room)) return false;
	if (!Is(TEXT("role"), TEXT("commander")) || !Is(TEXT("army"), TEXT("standard")) ||
		(!Is(TEXT("state"), TEXT("lobby")) && !Is(TEXT("state"), TEXT("play"))) ||
		!Message.TryGetBoolField(TEXT("listed"), Flag) || Flag || !Message.TryGetBoolField(TEXT("sandbox"), Flag) || Flag ||
		!Message.TryGetBoolField(TEXT("spectator"), Flag) || Flag || !Message.TryGetNumberField(TEXT("you"), Seat) ||
		!Message.TryGetArrayField(TEXT("players"), Players) || Players->Num() > Capacity() || !Players->IsValidIndex(Seat) ||
		(bSolo && Seat != 0) || (Is(TEXT("state"), TEXT("play")) && Players->Num() != Capacity())) return false;
	for (int32 Index = 0; Index < Players->Num(); ++Index)
	{
		const auto& Player = (*Players)[Index];
		const TSharedPtr<FJsonObject>* Row = nullptr;
		if (!Player.IsValid() || !Player->TryGetObject(Row) || !Row->IsValid() ||
			!(*Row)->TryGetBoolField(TEXT("ai"), Flag) || Flag != (bSolo && Index == 1)) return false;
	}
	return true;
}
