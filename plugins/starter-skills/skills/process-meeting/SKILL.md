---
name: process-meeting
description: Turn a raw meeting, call, or interview transcript into a saved verbatim record plus a condensed brief, then refresh the running worklist of what to work on now and next. Use whenever the user drops in a transcript, a recording, or raw call notes, including phrasings like "here's the transcript", "process this call", "what did I agree to", or "save this meeting". Also use to refresh the worklist on its own, for "what am I working on" or "what's next".
---

# process-meeting

Turn a conversation into three things: a verbatim record, a short brief the user
actually reads, and a running worklist that says what to pick up next.

## Core rules

1. **Say who said it.** See "Who said it" below.
2. **Three files, always.** Raw, brief, worklist.
3. **Extract, never execute.** Action items get written down, not acted on. No
   tickets filed, no emails sent, no files uploaded, no project docs rewritten.
   The user reviews and decides.
4. **Never invent an action item.** If something was vague, record it as vague
   and flag it. Do not sharpen a maybe into a task.
5. **Raw is verbatim.** No cleanup, no summarizing, no fixing the
   speech-to-text. Wrong words stay wrong.
6. **Transcripts stay local.** They can hold names, phone numbers and private
   details. Never upload one or attach it to a ticket.

## Who said it

- **Seen**: the user saw or did it themselves. This can be stated as fact.
- **Stated**: a participant said it about their own work or plans. Write it as
  their statement: "Sam said the budget is approved", not "the budget is approved".
- **Secondhand**: someone passed on what a third party said. One line, marked
  unverified.

## Step 0: Locate

If the project has its own notes layout or a `CLAUDE.md` that names one, follow
it. Otherwise:

| file | path |
|---|---|
| raw | `./transcripts/YYYY-MM-DD-<slug>.md` |
| brief | `./meeting-notes/YYYY-MM-DD-<slug>.md` |
| worklist | `./WORKLIST.md` |

If the folder is a git repo, make sure `transcripts/` is in `.gitignore` before
saving, and tell the user if you added it.

## Step 1: Save the raw transcript

Write this header, then the whole transcript untouched. If the transcript is
already a text file, write the header and append the file with `cat`. Don't
retype it.

```markdown
# Transcript: <who>, <Mon D YYYY>

**Participants:** <names and roles>
**Medium:** <call / in person / video>
**Recorded:** <yes / no, reconstructed from notes>
**Captured:** <when this file was written>

---
```

## Step 2: Write the brief

```markdown
# <Who> Call Notes, <Mon D YYYY>

Source: <link to the raw transcript>

## TL;DR

## Action items

### Immediate

### Next

### Waiting on someone

## Stated by <name>

## Secondhand, unverified

## Decisions and changes

## Open questions
```

**Sorting action items:**

- **Immediate**: due before the next meeting, blocks someone else, or they said
  to do it first.
- **Next**: a real commitment with no near deadline.
- **Waiting on someone**: say who owes what.

Each item is a bold imperative lead-in, then the detail.

**Decisions and changes.** If something replaces an earlier plan, say so in bold
and name what it replaces.

**Voice.** Short and plain. Lead with the TL;DR. Match the user's or project's
voice if one is set.

## Step 3: Refresh the worklist

One file, rewritten every run. Merge two sources:

1. Action items from this conversation and any still open from before. Check that
   an old item is still live before carrying it forward.
2. Open tickets assigned to the user, if a tracker (Linear, Jira, GitHub Issues)
   is connected. Pull them live. If none is connected, skip this.

```markdown
# Worklist

Updated: YYYY-MM-DD

## Goal of the week      (only if the user has stated one)

## Now

## Next

## Blocked

## Tickets               (only if a tracker is connected)

## To raise with <who>
```

Items are checkboxes (`- [ ]`). Each carries its source, such as
`(Sam, Sep 10 call)` or `(TICKET-123)`. Delete finished items. The briefs hold
the history.

**Runs on its own.** "What am I working on" and "what's next" run only this step.

## Step 4: Report back

- Links to the files written.
- The **Now** list in the reply.
- Anything unclear, flagged instead of guessed.
- A warning if the transcript holds something that should not leave the machine.
