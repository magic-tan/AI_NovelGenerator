; Inno Setup script for the Windows installer.
#define MyAppName "Novel Generator"
#define MyAppVersion "1.5.0"
#define MyAppPublisher "Novel Generator Studio"
#define MyAppExeName "NovelGenerator.exe"

[Setup]
AppId={{B4A7E4A3-6E86-46E8-9D0B-0D7E2D4F8B10}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}
DefaultDirName={autopf}\Novel Generator
DefaultGroupName={#MyAppName}
OutputDir=..\..\dist
OutputBaseFilename=NovelGenerator-Windows-Setup
SetupIconFile=..\..\icon.ico
Compression=lzma
SolidCompression=yes
WizardStyle=modern
ArchitecturesInstallIn64BitMode=x64

[Files]
Source: "..\..\dist\NovelGenerator\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{autoprograms}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"

[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "Launch {#MyAppName}"; Flags: nowait postinstall skipifsilent
