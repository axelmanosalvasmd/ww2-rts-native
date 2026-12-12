@echo off
setlocal
cd /d "%~dp0" || exit /b 1
if not defined UE_ROOT set "UE_ROOT=%ProgramFiles%\Epic Games\UE_5.9"
set "BUILD=%UE_ROOT%\Engine\Build\BatchFiles\Build.bat"
set "EDITOR=%UE_ROOT%\Engine\Binaries\Win64\UnrealEditor.exe"
set "PROJECT=%CD%\unreal\ThreeCrossroads.uproject"
if not exist "%BUILD%" goto :engine
if not exist "%EDITOR%" goto :engine

echo Checking Three Crossroads content...
git lfs pull --include="unreal/Content/**"
if errorlevel 1 goto :content
if not exist "unreal\Content\Models\Motion\FarFigures.bin" goto :content
set "TC_TOKEN="
set "TC_REQUIRE_WW2_FFI="
echo Building the Unreal guest. The first build takes longer.
call "%BUILD%" ThreeCrossroadsEditor Win64 Development -Project="%PROJECT%" -WaitMutex -DisableUnity -NoHotReload
if errorlevel 1 goto :failed
if /i "%~1"=="--build-only" exit /b 0
"%EDITOR%" "%PROJECT%" -game -TCGuest -nosplash "-ini:EditorPerProjectUserSettings:[/Script/ModelContextProtocol.ModelContextProtocolSettings]:bAutoStartServer=False"
if errorlevel 1 goto :failed
exit /b 0

:engine
echo Install Unreal Engine 5.9 or set UE_ROOT to the folder containing Engine.
goto :failed
:content
echo Use a Git clone of the project with Git LFS installed. Check repository access and run git lfs pull.
:failed
if /i not "%~1"=="--build-only" pause
exit /b 1
