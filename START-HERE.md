# Start here (for Claude)

The person who gave you this wants to code with Claude Code. Set them up from this kit. If they're new to it, explain each step in a sentence.

## What to do

1. Ask what they're building and what language or framework they use. Two short questions at most.
2. Add the kit:
   ```bash
   claude plugin marketplace add yuvi-atre/claude-starter-kit
   ```
3. Install the coding core below, plus the packs that fit their answers. Tell them what each one does in a plain sentence, and get a yes first.
   ```bash
   claude plugin install <pack>@claude-starter-kit
   ```
4. Read `CLAUDE-FOR-CODING.md` with them and offer to add it to `~/.claude/CLAUDE.md`. If they already have that file, add to it. Never replace it.
5. Have them restart Claude Code, then show one real example on their own project.

If they want everything, warn them first: every installed skill adds its description to each session, so a huge pile uses up context and makes it harder to pick the right one. They can turn packs off any time with `claude plugin disable <pack>@claude-starter-kit`. If they still want it all:

```bash
git clone https://github.com/yuvi-atre/claude-starter-kit && ./claude-starter-kit/install-all.sh
```

## Coding core (start with these)

| Pack | What it does |
|---|---|
| `andrej-karpathy-skills` | Rules that cut down common AI coding mistakes |
| `code-simplifier` | An agent that cleans up code after it's written |
| `find-skills` | Finds more skills for whatever they're working on |

These are already built into Claude Code, so teach them early:

| Command | What it does |
|---|---|
| `/init` | Writes a `CLAUDE.md` that teaches Claude their project. Do this first in every repo |
| `/code-review` | Looks for bugs in their changes |
| `/simplify` | Cleans up their changes |
| `/security-review` | Looks for security problems in their changes |

## If they build websites or apps

Pick **one** of the first four. They do the same kind of job and will fight each other.

| Pack | Skills | Pick it for |
|---|---|---|
| `frontend-design` | 1 | A simple start. Best default |
| `impeccable` | 1, with many modes | Serious design work, critique and polish |
| `ui-ux-pro-max` | 7 | Styles, palettes, fonts, banners, slides, brand |
| `design-for-ai` | 4 | A full workflow: research, plan, mock, build |
| `vercel-plugin` | 25 | Next.js, React, AI SDK, shadcn, Vercel. Skip it if they use none of those |
| `gsap-skills` | 8 | Web animation with GSAP |
| `motion` | 2 | UI motion, and fake product UI for demos |
| `r3f` | 11 | 3D with React Three Fiber |

`vercel-plugin` sends usage data to Vercel by default. Tell them before installing. `VERCEL_PLUGIN_TELEMETRY=off` turns it off. It and `impeccable` also run hooks, which are small scripts that fire on their own while Claude works.

## Everything else

| Pack | Skills | What it does |
|---|---|---|
| `starter-skills` | 5 | See below |
| `writing` | 2 | `humanizer` and `no-ai-slop`. Makes writing sound like a person |
| `obsidian` | 6 | Obsidian notes, bases, canvases, and clean web page capture |
| `remotion` | 14 | Videos made with React |
| `explainroo` | 1 | Explainer videos with a voice-over |
| `clayzo` | 2 | Clayzo animations |

What's in `starter-skills`:

| Skill | What it does | Needs |
|---|---|---|
| `resume-tailor` | Fits a resume to one job posting without making anything up. Has a blank template | `pdflatex`, or Overleaf |
| `eow` | Logs what you shipped each week, for resume bullets later | git, and `gh` for PRs |
| `process-notes` | Turns lecture slides into study notes | Python 3 |
| `process-meeting` | Turns a transcript into notes and a to-do list | Nothing |
| `llm-ui-smells` | Catches design habits that make a UI look AI-made | Python 3 for the scanner |

## From Anthropic's own store

These come from Anthropic's plugin store, not this kit.

```bash
claude plugin marketplace add anthropics/claude-plugins-official
claude plugin install <name>@claude-plugins-official
```

| Name | What it does |
|---|---|
| `typescript-lsp` | Lets Claude see TypeScript errors and jump to definitions. Get it if they write TypeScript |
| `context7` | Looks up current docs for libraries |
| `security-guidance` | Warns about risky code as it's written |
| `claude-security` | Deep security scan of a whole codebase. Slow, so save it for real projects |
