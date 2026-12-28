# Beginner Git Command Cheat Sheet

| Command | What It Does | Example |
| --- | --- | --- |
| `git --version` | Checks the installed Git version. | `git --version` |
| `git clone <url>` | Downloads a GitHub repository to your computer. | `git clone https://github.com/pramoothkc-sys/google-ai-challenge.git` |
| `git status` | Shows modified, new, and staged files. | `git status` |
| `git add <file>` | Adds a specific file to the staging area. | `git add README.md` |
| `git add .` | Adds all changed and new files to the staging area. | `git add .` |
| `git commit -m "msg"` | Saves a snapshot of staged changes with a message. | `git commit -m "Add Day 4 exercises"` |
| `git log --oneline` | Displays a short history of commits. | `git log --oneline -n 5` |
| `git branch` | Shows your current branch. | `git branch` |
| `git pull origin main` | Downloads and merges the latest changes from GitHub. | `git pull origin main` |
| `git push origin main` | Uploads your local commits to GitHub. | `git push origin main` |
| `git diff` | Shows unstaged line-by-line changes. | `git diff` |

## Good Commit Message Tips

- Keep messages short and clear (start with a verb like `Add`, `Update`, `Fix`).
- Commit logical chunks of work (for example, one day at a time).
- Always run `git status` before committing so you do not accidentally commit unwanted files.
