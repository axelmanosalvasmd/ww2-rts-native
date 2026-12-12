#if WITH_DEV_AUTOMATION_TESTS
#include "Client/TCLook30Dynamics.h"
#include "Client/TCAudio.h"
#include "Engine/World.h"
#include "Misc/AutomationTest.h"
#include "UObject/StrongObjectPtr.h"

IMPLEMENT_SIMPLE_AUTOMATION_TEST(FTCAudioStartupLifetime, "ThreeCrossroads.AudioStartup.WorldTeardown",
 EAutomationTestFlags::EditorContext | EAutomationTestFlags::ClientContext | EAutomationTestFlags::ProductFilter)
bool FTCAudioStartupLifetime::RunTest(const FString&)
{
 // LoadMap marks the old world's entire outer tree garbage before flushing audio commands.
 // Do not initialize world subsystems or register a real device in this synchronous lifetime test.
 UWorld* World = NewObject<UWorld>(GetTransientPackage());
 if (!TestNotNull(TEXT("startup world"), World)) return false;
 UTCAudio* Audio = NewObject<UTCAudio>(World);
 TStrongObjectPtr<USoundSubmix> Bus(TCLook30::CreateMasterDynamics(Audio));
 TWeakObjectPtr<USoundSubmix> QueuedBus(Bus.Get());
 TestEqual(TEXT("master compressor retained"), Bus->SubmixEffectChain.Num(), 1);
 TWeakObjectPtr<USoundEffectSubmixPreset> QueuedPreset(Bus->SubmixEffectChain[0]);
 World->MarkObjectsPendingKill();
 TestTrue(TEXT("queued submix remains valid after old world is marked garbage"), QueuedBus.IsValid());
 TestTrue(TEXT("queued compressor remains valid after old world is marked garbage"), QueuedPreset.IsValid());
 // Restore only test-owned garbage flags so normal deferred GC can clean the bare world.
 ForEachObjectWithOuter(World, [](UObject* Object) { Object->ClearGarbage(); }, EGetObjectsFlags::IncludeNestedObjects);
 World->ClearGarbage();
 return true;
}
#endif
