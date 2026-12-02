---
name: review-and-commit
description: Updates README.md if the uncommitted changes affect it, reviews the changes with the fastapi-reviewer agent, shows a summary, then commits and pushes to GitHub only after the user approves. Use when the user types /review-and-commit.
disable-model-invocation: true
---

# Review and Commit

Never commit or push before the user approves in step 4. Approval covers only the files, message and unpushed commits shown in that run.

## Step 1: Collect changes

Run `git fetch origin`, `git status --short --branch`, `git diff HEAD`, and read any untracked files. List unpushed commits with `git log --oneline origin/<branch>..HEAD`. If the branch is not on the remote yet, use `origin/main..HEAD`.

- No changes and no unpushed commits: say so and stop.
- No changes but unpushed commits: show each commit with its files (`git log --stat`), then ask whether to push them or cancel. If approved, check that the list is still the same, push as in step 5, report the result and stop.
- Not on `main`: tell the user the current branch and use it as the push target.
- Flag `.env` files, credentials, `*.db` files and uploads under `media/`. Leave them out of the proposed files unless the user explicitly asks for them.

### Update the README if needed

Check whether the changes make any part of `README.md` out of date:

| Change | README section |
|---|---|
| Routes in `routers/` | API |
| Page routes in `main.py` | Web pages |
| `pyproject.toml`, `.python-version` | Tech stack, Getting started |
| How the app is started or set up | Getting started |
| New, moved or removed top-level files or folders | Project structure |
| Login, uploads, migrations or tests added | Features, Current limitations |
| `.claude/agents/`, `.claude/skills/` | Claude Code commands, Project structure |

Bug fixes, refactoring and styling usually need no update. If nothing is affected, leave the README alone and say so in step 3.

Otherwise:

- Edit only the affected sections, and keep any text the user wrote.
- Check every route, path and command you add against the code. Do not describe planned features as finished.
- Never include secrets, real email addresses or data from `blog.db`.
- Collect the changes again, so the README is reviewed and listed with the other files.

## Step 2: Review

Start the `fastapi-reviewer` agent. Give it the list of changed files, the full diff and the contents of untracked files. Do not tell it what you expect it to find.

## Step 3: Show the result

Show the user:

1. The summary, findings and verdict
2. The exact files to be committed, and any left out with the reason
3. The proposed commit message
4. The branch and remote it would be pushed to
5. Any earlier unpushed commits (hash and message), which a push would also publish
6. Whether this run edited `README.md`, and which sections

## Step 4: Ask for approval

Use AskUserQuestion, naming the files, message, branch and any earlier unpushed commits in the question. Options:

- **Commit and push**
- **Commit only**
- **Fix first**: fix the findings, then restart from step 1
- **Cancel**: commit nothing and leave the files as they are. If this run edited `README.md`, say that those edits remain.

If the verdict is `Needs fixes`, list **Fix first** first and recommend it.

## Step 5: Commit

1. Run `git status --short` and `git diff HEAD` again. If anything differs from what was reviewed, restart from step 1.
2. If files outside the approved list are already staged, tell the user and ask before continuing.
3. Stage only the approved files by name. Never use `git add .` or `git add -A`.
4. Commit with the approved message, plus any attribution lines the session requires.
5. If the user chose to push, list the unpushed commits again. If there are any besides the new commit and those shown in step 3, ask before continuing. Then run `git push origin <branch>`.
6. Report the commit hash and whether the push succeeded.

Never force-push, amend, or skip hooks. If a push is rejected or needs a login, show the error and ask the user how to proceed.
