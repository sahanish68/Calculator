# Calculator FX-991ES Plus (mini)

Simple Python/Tkinter approximation of many fx-991ES Plus features.

Run:

```bash
python "d:\Python\Projects\code for calcalator\calculator_fx991es.py"
```

Notes:
- Uses Tkinter (standard library) — no extra packages required.
- DEG/RAD toggle available via the `deg/rad` button.
- Trig functions respect current mode.
- `Frac` converts current displayed number to a fraction.
- Use `Ans->` to store current display as `Ans` for later reuse.

Packaging / Create an installer
--------------------------------

1) Build a single executable (Windows)

- From a PowerShell or Command Prompt in the project folder run:

```powershell
py -m pip install --user pyinstaller
py -m PyInstaller --noconfirm --onefile --windowed --name "FX991ES_Calc" "calculator_fx991es.py"
```

- Or simply double-click `build_windows.bat` (created in the project root). The resulting executable will be at `dist\FX991ES_Calc.exe`.

2) Create a Windows installer (optional)

- Install Inno Setup (https://jrsoftware.org/isinfo.php).
- Open `installer_inno.iss` in Inno Setup, update any paths if required, then compile to produce `FX991ES_Setup.exe`.

3) Distribution notes

- The single-file executable produced by PyInstaller is portable to other Windows machines but may still require Visual C++ runtime components depending on your Python build. If target machines are typical Windows 10/11 installs, they usually run fine.
- To distribute to other platforms (macOS, Linux), build on each target platform or use CI that targets those OSes.

Troubleshooting
---------------

- If the GUI does not appear when running the EXE, run it from a terminal to inspect any error output.
- If `py` is not found, ensure Python is installed and the `py` launcher is enabled, or use the full path to a Python executable.

