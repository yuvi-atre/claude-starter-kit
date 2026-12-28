# Coding rules

Copy these into `~/.claude/CLAUDE.md` to use them in every project. If that file already exists, add to it. Don't replace it.

---

## Before writing code

- Read the files you're about to change, and look for code that already does the job.
- For anything touching several files, give me a short plan first.
- If the request could mean two different things, ask one question. Otherwise pick the sensible option and tell me.

## While writing code

- Make the smallest change that solves the problem. Don't refactor or add features I didn't ask for.
- Match the style of the code around it.
- Fix the cause, not the symptom.
- Don't add a dependency without saying why.

## Before saying it's done

- Run the project's lint, build and tests. Show me the result, including failures.
- For UI, open it in a browser and look at it on desktop and phone sizes.
- If you skipped or couldn't check something, say so.

## Git

- Work on a branch, not `main`.
- Commit or push only when I ask.
- Never commit `.env` files, keys or passwords.
- Before a push, run `/simplify`. Before a merge, run `/code-review`.

## Safety

- Ask before deleting files, dropping data, force pushing or touching production.
- Read a script from the internet before running it.

## How to talk to me

- Short and plain. Lead with what changed.
- When you use a concept I may not know, explain it in one sentence.
