# Day 5 – GitHub and Documentation

This folder explains how Git and GitHub work together, lists essential beginner Git commands, documents Week 1 progress, and gives step-by-step instructions to push this project to GitHub.

## Files in This Folder

| File | Description |
| --- | --- |
| `README.md` | Beginner guide to GitHub repositories, documentation habits, and pushing code. |
| `git_command_cheatsheet.md` | Quick-reference table of common Git commands and examples. |

---

## 1. What Is a GitHub Repository?

A **GitHub repository** (repo) is an online folder that stores your project files along with a complete history of changes made using **Git**.

Why use GitHub?
- Keeps your code safely backed up in the cloud.
- Tracks every change with commit messages so you can see how your project evolved.
- Lets you showcase your learning journey to mentors, colleges, and recruiters.
- Makes teamwork easier when collaborating on code later.

Your repository: `https://github.com/pramoothkc-sys/google-ai-challenge`

---

## 2. How Git Works (Three Simple Areas)

1. **Working Directory:** The files you edit on your computer.
2. **Staging Area:** Files you select with `git add` to include in your next snapshot.
3. **Commit History (Repository):** Permanent saved snapshots created with `git commit`, uploaded to GitHub with `git push`.

---

## 3. Step-by-Step: Pushing Code to GitHub

Run these commands from inside your local repository folder (`google-ai-challenge`):

### Step 1: Check what changed
```powershell
git status
```

### Step 2: Stage your files
To stage everything in the repository:
```powershell
git add .
```
Or stage a single file/folder:
```powershell
git add week-01-foundations/day-05-github-and-documentation/
```

### Step 3: Commit your changes with a clear message
```powershell
git commit -m "Complete Week 1 Foundations (Days 1 to 6)"
```

### Step 4: Pull any latest remote changes (good habit)
```powershell
git pull origin main
```

### Step 5: Push to GitHub
```powershell
git push origin main
```

### Step 6: Confirm on GitHub
Open `https://github.com/pramoothkc-sys/google-ai-challenge` in your browser and refresh to see your folders and files.

---

## 4. Week 1 Documentation Summary

| Day | Folder | Key Focus |
| --- | --- | --- |
| Day 1 | `day-01-baseline-assessment/` | Basic Python Q&A, output prediction, logic, number & list exercises |
| Day 2 | `day-02-environment-setup/` | Verifying Python & Git, running `.py` files, setup notes |
| Day 3 | `day-03-python-fundamentals/` | Variables, data types, I/O, casting, arithmetic operators |
| Day 4 | `day-04-conditionals-and-loops/` | `if`/`elif`/`else`, `for` & `while` loops, 5 core exercises |
| Day 5 | `day-05-github-and-documentation/` | Git basics, GitHub usage, README & Week 1 progress report |
| Day 6 | `day-06-basic-python-practice/` | 6 beginner practice programs (calculator, marks, game, list & string tasks) |

See the full report at: `week-01-foundations/WEEK_01_PROGRESS_REPORT.md`

---

## 5. Screenshot Evidence

Place your genuine screenshots for Day 5 inside:
`week-01-foundations/evidence/day-05-github-and-documentation/`

Suggested screenshots to add yourself:
- Terminal showing `git status` and `git log --oneline`
- Browser screenshot of your updated GitHub repository showing `week-01-foundations/`
- *(Leave empty until you push and capture real screenshots.)*
