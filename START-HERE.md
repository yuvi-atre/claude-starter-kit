# Start here (for Claude)

The person who gave you this is new to Claude Code. Help them pick a few skills that fit what they do. Don't install everything.

## What to do

1. Ask what they use Claude for: code, web design, writing, notes, job hunting, meetings. Ask two or three short questions at most.
2. Recommend 3 to 5 from the lists below. Say in one plain sentence what each does for them.
3. Before installing, open the source and read what it does. Skills can run commands. These all come from public repos that change over time.
4. Install only what they say yes to. Skip anything they already have.
5. Show them one real example of using each.

## Good first picks

| If they... | Start with |
|---|---|
| Write code | karpathy-guidelines, plus `/simplify` (built in) |
| Build websites or apps | frontend-design or impeccable, llm-ui-smells |
| Write essays, posts or emails | no-ai-slop or humanizer |
| Are applying for jobs | resume-tailor if their resume is LaTeX, eow if they write code |
| Sit in a lot of meetings | process-meeting |
| Use Obsidian | obsidian |
| Don't know yet | find-skills |

frontend-design, impeccable and ui-ux-pro-max overlap. Pick one. So do no-ai-slop and humanizer.

## In this folder

Copy the folder into `~/.claude/skills/`, for example:

```bash
mkdir -p ~/.claude/skills && cp -R skills/resume-tailor ~/.claude/skills/
```

| Skill | What it does | Needs |
|---|---|---|
| `resume-tailor` | Rewrites a LaTeX resume for one job posting without making anything up, and lists the gaps | A resume in LaTeX, `pdflatex` |
| `process-meeting` | Turns a transcript into a saved record, short notes and a to-do list | Nothing |
| `eow` | Logs what you shipped each week, with links, for resume bullets later | git, `gh` for PRs |
| `llm-ui-smells` | Catches the design habits that make a UI look AI-made. Based on [birep's gist](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb) | Python 3 for the scanner |

## Plugins

Run the lines in each block in a terminal. If the `claude-plugins-official` marketplace is missing, run `claude plugin marketplace add anthropics/claude-plugins-official`.

**frontend-design** (Anthropic). Better looking UI.
```bash
claude plugin install frontend-design@claude-plugins-official
```

**claude-security** (Anthropic). Scans a codebase for security problems. Heavy, so try the built-in `/security-review` first.
```bash
claude plugin install claude-security@claude-plugins-official
```

**impeccable** ([source](https://github.com/pbakaus/impeccable)). Design, critique and polish for web UI.
```bash
claude plugin marketplace add pbakaus/impeccable
claude plugin install impeccable@impeccable
```

**ui-ux-pro-max** ([source](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)). Large library of styles, palettes and fonts, plus banners, slides and brand work.
```bash
claude plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill
claude plugin install ui-ux-pro-max@ui-ux-pro-max-skill
```

**gsap-skills** ([source](https://github.com/greensock/gsap-skills)). Web animation with GSAP.
```bash
claude plugin marketplace add greensock/gsap-skills
claude plugin install gsap-skills@gsap-skills
```

**karpathy-guidelines** ([source](https://github.com/multica-ai/andrej-karpathy-skills)). Rules that cut down common AI coding mistakes.
```bash
claude plugin marketplace add multica-ai/andrej-karpathy-skills
claude plugin install andrej-karpathy-skills@karpathy-skills
```

**humanizer** ([source](https://github.com/blader/humanizer)). Rewrites text that sounds like AI.
```bash
claude plugin marketplace add blader/humanizer
claude plugin install humanizer@humanizer
```

**obsidian** ([source](https://github.com/obsidianmd/obsidian-skills)). Obsidian notes, bases, canvases, and clean web page capture.
```bash
claude plugin marketplace add obsidianmd/obsidian-skills
claude plugin install obsidian@obsidian-skills
```

## Single skills

These use the `skills` installer, which needs a recent Node.js.

**no-ai-slop** ([source](https://github.com/petergyang/no-ai-slop)). Edits drafts to sound like you, or flags the AI-sounding parts.
```bash
npx skills add petergyang/no-ai-slop -g -a claude-code
```

**find-skills** ([source](https://github.com/vercel-labs/skills)). Helps you find more skills.
```bash
npx skills add vercel-labs/skills --skill find-skills -g -a claude-code
```

**stageshow** ([source](https://github.com/benjitaylor/skills)). Fake product UI and animated demos.
```bash
npx skills add benjitaylor/skills --skill stageshow -g -a claude-code
```

**r3f** ([source](https://github.com/EnzeD/r3f-skills)). Eleven skills for 3D on the web with React Three Fiber. Only for people who do that.
```bash
npx skills add EnzeD/r3f-skills -g -a claude-code
```

**clayzo** ([source](https://github.com/Clayzo/agent-skills)). Making and shipping Clayzo animations. Only for people who use Clayzo.
```bash
npx skills add Clayzo/agent-skills -g -a claude-code
```

## Already built in

These come with Claude Code: `/code-review`, `/simplify`, `/security-review`, `/init`. Show them `/init` first. It writes a `CLAUDE.md` that teaches Claude about their project.
