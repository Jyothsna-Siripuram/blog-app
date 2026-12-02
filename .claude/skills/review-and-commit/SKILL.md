---
name: review-and-commit
description: Reviews uncommitted changes with the fastapi-reviewer agent, shows a summary, then commits and pushes to GitHub only after the user approves. Use when the user types /review-and-commit.
disable-model-invocation: true
---

# Review and Commit

Never commit or push before the user approves in step 4. Approval covers only the files and message shown in that run.

## Step 1: Collect changes

Run `git status --short --branch`, `git diff HEAD`, and read any untracked files.

- No changes: say so and stop.
- Not on `main`: tell the user the current branch and use it as the push target.
- Flag `.env` files, credentials, `*.db` files and uploads under `media/`. Leave them out of the proposed files unless the user explicitly asks for them.

## Step 2: Review

Start the `fastapi-reviewer` agent. Give it the list of changed files, the full diff and the contents of untracked files. Do not tell it what you expect it to find.

## Step 3: Show the result

Show the user:

1. The summary, findings and verdict
2. The exact files to be committed, and any left out with the reason
3. The proposed commit message
4. The branch and remote it would be pushed to

## Step 4: Ask for approval

Use AskUserQuestion, naming the files, message and branch in the question. Options:

- **Commit and push**
- **Commit only**
- **Fix first**: fix the findings, then restart from step 1
- **Cancel**: change nothing

If the verdict is `Needs fixes`, list **Fix first** first and recommend it.

## Step 5: Commit

1. Run `git status --short` and `git diff HEAD` again. If anything differs from what was reviewed, restart from step 1.
2. If files outside the approved list are already staged, tell the user and ask before continuing.
3. Stage only the approved files by name. Never use `git add .` or `git add -A`.
4. Commit with the approved message, plus any attribution lines the session requires.
5. If the user chose to push, run `git push origin <branch>`.
6. Report the commit hash and whether the push succeeded.

Never force-push, amend, or skip hooks. If a push is rejected or needs a login, show the error and ask the user how to proceed.
