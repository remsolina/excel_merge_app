
# UPRN Excel Merge Tool

Small desktop app that merges two CSV/Excel files using an **inner join on the `UPRN` column**.

## Quick start (macOS/Linux)
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```
Then in the window:
- File 1 → pick your address file (must contain `UPRN`)
- File 2 → pick your attribute file (must contain `UPRN`)
- Output → choose a `.csv`, `.xlsx`, or `.xls` path
- Click **Merge**

Sample files for testing: `sample_address.csv` and `sample_attribute.csv` are included. Merging them should yield three rows (UPRN 1001, 1003, 1004).

## Quick start (Windows)
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py
```
Use the GUI the same way as above.

## What the app does
- Loads both files and verifies they exist and are non-empty.
- Ensures both files have a `UPRN` column (required in both inputs).
- Performs an **inner** join on `UPRN` (rows without a match are dropped).
- Saves the result to the chosen output file.

## Dependencies
- Python 3.10+
- `pandas`, `openpyxl` (for .xlsx), `xlrd` (for .xls) — installed via `pip install -r requirements.txt`

## Building a Windows EXE (on Windows)
1) Install build tooling inside your virtualenv:
```powershell
pip install -r requirements.txt
pip install pyinstaller
```
2) Build the single-file executable:
```powershell
pyinstaller --onefile --noconsole main.py
```
3) Find the exe in `dist\main.exe`. Rename it if you like (e.g., `UPRNMergeTool.exe`) and share that single file. End users just double-click it; no Python install needed. Windows may show a SmartScreen prompt; click “More info” → “Run anyway” if you trust the file.

## Using the packaged exe (for teammates)
1) Download `UPRNMergeTool.exe` (or `main.exe`) you built.
2) Double-click to launch (no install required).
3) File 1 → pick address file; File 2 → pick attribute file (both must have `UPRN`); Output → choose `.csv/.xlsx/.xls`; click **Merge**. The status box will log progress and errors.
