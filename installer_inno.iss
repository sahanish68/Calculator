; Inno Setup script template for creating an installer for the FX991ES_Calc executable
; Edit the paths below as needed, then open this file with Inno Setup and compile.

[Setup]
AppName=FX991ES Calculator
AppVersion=1.0
DefaultDirName={pf}\FX991ES Calculator
DefaultGroupName=FX991ES Calculator
OutputBaseFilename=FX991ES_Setup
Compression=lzma
SolidCompression=yes

[Files]
; The built executable - make sure you build first with build_windows.bat
Source: "{src}\dist\FX991ES_Calc.exe"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\FX991ES Calculator"; Filename: "{app}\FX991ES_Calc.exe"

[Run]
Filename: "{app}\FX991ES_Calc.exe"; Description: "Launch FX991ES Calculator"; Flags: nowait postinstall skipifsilent
