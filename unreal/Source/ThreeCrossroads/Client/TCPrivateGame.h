#pragma once

#include "CoreMinimal.h"
#include "HAL/PlatformProcess.h"
#include "Net/TCPrivateInvite.h"

// A packaged game can change rooms without restarting the renderer. Its
// original loopback server and seat stay available for returning to Skirmish.
struct FTCPrivateGame
{
	enum class EPage : uint8 { Local, Setup, Opening, Joining, Room, Reconnecting, Failed };
	enum class EProblem : uint8 { None, Invalid, Host, Seat, Denied, Full, Incompatible, Unreachable, Replaced, Clipboard };
	EPage Page = EPage::Local;
	EProblem Problem = EProblem::None;
	FString Launcher, Directory;
	TArray<FString> Addresses;
	int32 Selected = 0;
	bool bHostWorld = false;
	bool bHostThree = true;
	bool bGuestOnly = false;
	FProcHandle Server;
	FTCPrivateInvite Invite;
	double Deadline = 0, NextPoll = 0, CopiedUntil = 0, ConfirmUntil = 0;
	double PreparingUntil = 0;
	bool bRestoring = false;
	int32 FirstWorldFrames = 0;

	bool PreparingWorld() const
	{
		return InRoom() && Invite.bWorld && (FirstWorldFrames > 0 || FPlatformTime::Seconds() < PreparingUntil);
	}

	bool Enabled() const { return bGuestOnly || !Directory.IsEmpty(); }
	bool Active() const { return Page != EPage::Local; }
	bool InRoom() const { return Page == EPage::Room; }
	bool Hosting() const { return Server.IsValid(); }
	bool Multiplayer() const { return InRoom() && !Invite.bSolo; }
	bool CanHost() const { return !bGuestOnly && !Launcher.IsEmpty() && Addresses.IsValidIndex(Selected); }
	bool ShowingSetup() const { return Active() && !InRoom(); }
	void StopHost();
	FString ProblemText(bool Spanish) const;
};
