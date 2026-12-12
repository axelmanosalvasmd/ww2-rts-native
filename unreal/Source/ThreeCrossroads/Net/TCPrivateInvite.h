#pragma once

#include "CoreMinimal.h"

class FJsonObject;

// A single, explicitly selected private game. The guest never supplies a socket
// URL, a seat token, or arguments to the host process.
struct FTCPrivateInvite
{
	FString Address, Port, Room;
	bool bWorld = false;
	bool bSolo = false; // Local launch only. A pasted code can never request a solo seat.
	bool bThree = false;

	static bool PrivateAddress(const FString& Address);
	static bool Parse(const FString& Text, FTCPrivateInvite& Out);
	int32 Capacity() const { return bThree ? 3 : 2; }
	FString Code() const
	{
		const TCHAR* Prefix = bWorld ? (bThree ? TEXT("TCW3-") : TEXT("TCW-")) : (bThree ? TEXT("TC3-") : TEXT("TC1-"));
		return Prefix + Address + TEXT("-") + Port + TEXT("-") + Room;
	}
	FString Url() const { return TEXT("ws://") + Address + TEXT(":") + Port + TEXT("/ws"); }
	bool Matches(const FString& ActiveUrl, const FString& ActiveRoom) const;
	bool AcceptsLobby(const FJsonObject& Message) const;
};
