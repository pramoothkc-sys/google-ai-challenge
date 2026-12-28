# Day 2 – Environment Setup

This folder documents how to set up and verify Python, Git, and Visual Studio Code on Windows so you can write and run Python programs smoothly.

## Files in This Folder

| File | Description |
| --- | --- |
| `README.md` | Setup checklist, verification commands, beginner guide to running `.py` files, and troubleshooting notes. |
| `hello_big_code.py` | First minimal Python script (zero imports) to verify execution. |
| `verify_environment.py` | Simple Python script using built-in `sys` and `platform` modules to display your Python version and OS details. |

---

## 1. Tools Used

- **Python** – Programming language interpreter to run `.py` files.
- **Git** – Version control tool to track code changes.
- **GitHub** – Online platform to host repositories and share progress.
- **Visual Studio Code (VS Code)** – Code editor for writing and running Python programs.

---

## 2. Verify Python Installation

Open PowerShell or Command Prompt and run:

```powershell
python --version
```

If `python` shows a Microsoft Store prompt or fails to run on Windows, check with the Python launcher or full path:

```powershell
py --version
```

### Observed Setup Notes on This Machine

- **Python installed at:** `C:\Users\PRAMOOTH K C\AppData\Local\Programs\Python\Python314\python.exe`
- **Python version checked:** `Python 3.14.4`
- **Note on PATH:** On this machine, the bare `python` command points to the Windows Store alias (`...\AppData\Local\Microsoft\WindowsApps\python.exe`). If `python --version` fails in your terminal, add `Python314` and `Python314\Scripts` to your User `PATH`, disable the "App execution aliases" for `python.exe` / `python3.exe` in Windows Settings, or run scripts using the full path above.

---

## 3. Verify Git Installation

Run:

```powershell
git --version
```

### Observed Setup Notes on This Machine

- **Git version checked:** `git version 2.55.0.windows.4`

Check or configure your Git identity (do this once on your computer):

```powershell
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"
git config --global --list
```

---

## 4. How to Create and Run Python (`.py`) Files

1. Create a folder for your code (for example, `week-01-foundations/day-02-environment-setup/`).
2. Create a file ending in `.py` (for example, `hello_big_code.py`).
3. Write Python code inside the file and save it (`Ctrl + S`).
4. Open a terminal in the repository root (`google-ai-challenge`).
5. Run the file by passing its path to Python:

```powershell
python week-01-foundations/day-02-environment-setup/hello_big_code.py
python week-01-foundations/day-02-environment-setup/verify_environment.py
```

Using the direct path on this machine if `python` alias is not yet fixed:

```powershell
& "C:\Users\PRAMOOTH K C\AppData\Local\Programs\Python\Python314\python.exe" week-01-foundations/day-02-environment-setup/hello_big_code.py
& "C:\Users\PRAMOOTH K C\AppData\Local\Programs\Python\Python314\python.exe" week-01-foundations/day-02-environment-setup/verify_environment.py
```

### Running in VS Code
1. Open the `google-ai-challenge` folder in VS Code.
2. Install the official **Python** extension by Microsoft (if not already installed).
3. Open any `.py` file and select your Python 3.14 interpreter from the bottom-right status bar.
4. Click the **Run Python File** (`▶`) button in the top-right corner, or press `Ctrl + F5`.

---

## 5. Sample Output

For `hello_big_code.py`:

```text
Hello, Google - The Big Code!
Python is working and ready for Week 1 Foundations.
```

For `verify_environment.py` (exact executable path and OS line depend on your computer):

```text
--- Python Environment Check ---
Python version : 3.14.4 ...
Executable path: ...
Operating sys  : Windows ...
Status         : Environment check completed successfully.
```

---

## 6. Screenshot Evidence

Place your genuine screenshots for Day 2 inside:
`week-01-foundations/evidence/day-02-environment-setup/`

Suggested screenshots to add yourself:
- Terminal showing `python --version` (or `py --version`)
- Terminal showing `git --version`
- Terminal or VS Code showing `hello_big_code.py` and `verify_environment.py` output
- *(Leave empty until you capture real screenshots.)*
