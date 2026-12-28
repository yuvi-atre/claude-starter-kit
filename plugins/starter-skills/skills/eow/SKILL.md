---
name: eow
description: End-of-week brag sheet. Scans git commits, GitHub PRs and tickets for what the user actually did since the last run, and saves a dated, evidence-linked record for future resume bullets. Use when the user runs /eow, or asks things like "compile my brag sheet", "what did I ship this week", "log this week's work for my resume".
---

# eow

Turn a week of commits, PRs and tickets into one dated file of
verifiable raw material. This is not a resume. It is the evidence a resume
bullet gets built from later, so every line traces to something checkable.

## Core rules

1. **Never invent impact.** No "improved performance by 40%" unless a commit,
   PR or ticket says it. Then quote it and name the source.
2. **Cite everything.** Every entry carries a commit SHA, PR link or
   ticket link. If the user can't verify a line in six months, leave it out.
3. **Facts over adjectives.** "14 files, +412/-88" beats "significantly
   reworked uploads."
4. **Nest, don't duplicate.** A PR and its commits are one entry.
5. **The file stays on this machine.** Never post it, upload it or commit it to
   a shared repo unless the user asks.
6. **Don't pad.** If a source has nothing, say so.

## Step 0: Locate

Default folder is `~/brag-sheet/`. If the user keeps notes somewhere else, ask
once on the first run. Two small state files live in the folder:

- `.last-run`: one ISO date, when `/eow` last finished.
- `.repos`: optional, one absolute repo path per line. If present, scan exactly
  these.

## Step 1: Pick the window

If `.last-run` exists, the window is from that date to today. If not, use the
last 7 days and tell the user. If the user names a range, use it and leave
`.last-run` alone.

## Step 2: Find the user's identity

- GitHub login: `gh api user --jq .login`
- Per repo: `git -C <repo> config user.email`

If `gh` isn't signed in, skip PRs and say so in the report.

## Step 3: Find repos

Use `.repos` if it exists. Otherwise ask where the user keeps code on the first
run, list the git repos one level down, and save the ones they pick to `.repos`.

## Step 4: Collect commits

```bash
git -C <repo> log --all --author="<email>" --since="<start>" \
  --until="<end>" --pretty=format:"%H|%ad|%s" --date=short --shortstat
```

`--all` catches work on branches that haven't merged. Pull ticket IDs such as
`ABC-123` out of the subject lines for grouping.

## Step 5: Collect PRs

```bash
gh api graphql -f q="is:pr author:<login> updated:>=<start> repo:<owner/name> repo:<owner/name>" -f query='
query($q: String!) { search(query: $q, type: ISSUE, first: 100) { nodes {
  ... on PullRequest { title url state body mergedAt additions deletions
    changedFiles repository { nameWithOwner } } } } }'
```

List one `repo:` for each scanned repo. Quote any metric the PR body states. Match PRs to commits so they nest.

## Step 6: Collect tickets

If a tracker (Linear, Jira, GitHub Issues) is connected, pull the user's tickets
updated in the window. Tickets give context. A ticket with no work behind it is
not an achievement. If none is connected, skip this and say so.

## Step 7: Write the file

Write `YYYY-MM-DD-week-ending.md` in the folder. Never overwrite an older week.

```markdown
# Brag Sheet: Week Ending <Mon D, YYYY>

## TL;DR
<counts only: PRs, merged, commits, repos, tickets>

## Work
### <ticket ID and title, or PR title>
- **Shipped:** <factual, from the titles>
- **Scope:** <repo>, N commits, +N/-M lines, N files
- **Evidence:** <PR link and state, commit SHAs, ticket link>
- **Stated impact:** "<exact quote>" (source), or `None stated.`

## Other work
<commits with no PR or ticket, plus anything the user adds>

## Needs your input
<open PRs, unclear entries, places where a number only the user knows would help>

## Sources checked
<repos, GitHub, tracker, window>
```

Empty sections say `Nothing found in this window.`

## Step 8: Finish

Set `.last-run` to today unless the user picked a custom range. Then reply with
the file path, the TL;DR, anything skipped, and the "Needs your input" list.
