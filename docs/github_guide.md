# GitHub guide: clone, fork and publish

## What “clone” means

A **clone** is a local copy of a Git repository, including its version history and remote connection. Use `git clone <repository-url>` when a repository already exists on GitHub or another Git host and you want a working copy on your computer.

A **fork** is a GitHub-side copy of someone else’s repository under your own account. A **push** uploads commits from your local repository to its connected remote.

## This project currently exists on your D: drive

If the teacher means “upload our project to GitHub,” you do not need to clone it first. Create a new **empty** repository on GitHub, then run these commands in PowerShell:

```powershell
cd D:\Smart-Irrigation-System
git init
git add .
git status
git commit -m "Initial smart irrigation project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

Replace the URL with your own repository URL. Sign in through Git Credential Manager if Git asks. Do not place your password or personal access token directly in the URL or source files.

Before committing, check `git status`. The project `.gitignore` excludes `.venv`, Python caches and SQLite database files. Do not force-add those. The synthetic CSV, source code, documentation, and trained model files are project artifacts; confirm with your teacher whether the repository should include the generated model and report.

If the teacher gave you an existing GitHub repository URL, clone that repository instead:

```powershell
cd D:\
git clone https://github.com/OWNER/REPOSITORY.git
```

That creates a new folder from the remote repository. Only push to it if you have permission to contribute. If you are unsure which meaning the teacher intended, ask whether they want a new repository for your local project or a fork/clone of a repository they supplied.
