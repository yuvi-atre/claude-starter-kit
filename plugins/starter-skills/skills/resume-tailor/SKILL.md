---
name: resume-tailor
description: Tailor a LaTeX resume to a specific job posting using keywords from a Simplify screenshot or a pasted job description. Produces a per-application .tex and compiled PDF plus an honest gap report. Use this whenever the user shares a job posting, a Simplify keyword panel screenshot, a JD, or asks to tailor, customize, optimize, or keyword-match their resume for a role, company, or application, even if they don't say the word "resume" explicitly.
license: MIT
---

# Resume Tailor

Rewrite an existing LaTeX resume so it speaks the vocabulary of a specific job posting, without inventing experience the candidate doesn't have.

## The core principle

**Vocabulary matching, not fabrication.**

The candidate already did the work. The problem is that they described it in their words and the job description describes it in different words. A resume that says "checkout service used by 5 internal teams" and a JD that asks for "distributed systems experience" are describing the same thing in two dialects. Your job is translation.

What you are NOT doing is adding skills, tools, or experience that aren't there. A tailored resume that gets someone into an interview they can't survive is worse than an untailored one that doesn't. Every interview question comes from the resume — if you put Kubernetes on it, they will ask about Kubernetes.

This distinction is the whole skill. When in doubt, leave it out and report it as a gap.

## Step 0 — Locate the files and confirm scope

Look in the current directory first, then the usual folders. If nothing turns up, ask for the path instead of searching the whole home folder.

```bash
find . ~/resume ~/Documents ~/Desktop -maxdepth 4 -name "*.tex" 2>/dev/null | head -20
```

**No LaTeX resume yet?** Copy `template/resume-TEMPLATE.tex` and `template/resume.sty` from this skill's folder, fill it in with the user's real details, and use that as the master. After compiling, `template/fill.py <name>` shows which bullets wrap past one line.

**Never modify the master `.tex`.** It's the source of truth across every application. All output goes to a per-application file (Step 5).

Confirm the compiler works before doing any rewriting, so you don't discover a broken toolchain after 20 minutes of editing:

```bash
which pdflatex xelatex lualatex 2>/dev/null
```

If none exist, say so immediately and offer to produce the tailored `.tex` without compiling.

## Step 1 — Extract the requirements

Two input paths:

**Screenshot of a Simplify keyword panel.** Read the image directly. Simplify surfaces matched and missing keywords, so capture both — the "missing" list is the highest-signal input this skill gets, because it's literally the delta the ATS sees.

**Pasted job description.** Extract requirements yourself. Pull:
- Named technologies, languages, frameworks, platforms
- Methodology terms (A/B testing, experimentation, roadmapping, discovery, stakeholder management)
- Domain vocabulary (observability, payments, risk, developer tooling, ML infrastructure)
- Repeated phrases — a term used three times in a JD is what the team actually cares about

Ignore boilerplate (benefits, EEO statements, "fast-paced environment"). Ignore hard requirements the candidate structurally cannot meet, like a PhD or a security clearance, but do mention them in the report.

If the user provides both a screenshot and a JD, use both. The screenshot tells you what the ATS scores; the JD tells you what the hiring manager reads.

## Step 2 — Build the evidence ledger

This is the step that prevents fabrication. Before rewriting a single line, classify every extracted keyword into exactly one bucket, with the evidence written out.

| Bucket | Test | Action |
|---|---|---|
| **HAVE** | The resume already contains direct evidence of this | Use the JD's exact term |
| **ADJACENT** | The resume shows something that honestly falls under this term | Reframe using the JD's term, keeping the concrete detail |
| **GAP** | No honest evidence exists anywhere in the resume | Do not add. Report it. |

Write the ledger out explicitly before rewriting. It forces the judgment call into the open where the user can audit it:

```
Kafka          → GAP        (no streaming/messaging work anywhere)
distributed systems → ADJACENT (checkout service used by 5 internal teams)
Python         → HAVE       (listed in skills, used in 3 bullets)
experimentation → ADJACENT  (A/B tested email subject lines)
```

**The ADJACENT bucket is where the judgment lives.** Be strict with it. The test is: *if an interviewer asks "tell me about your distributed systems experience," can the candidate answer from real work?* If yes, it's ADJACENT. If they'd have to bluff, it's a GAP.

Some concrete calls:
- Built a REST API used by other services → ADJACENT to "distributed systems". Not ADJACENT to "microservices architecture design."
- Used AWS Lambda and S3 → ADJACENT to "cloud infrastructure". Not ADJACENT to "Kubernetes" or "infrastructure as code."
- Ran A/B tests on email subject lines → ADJACENT to "experimentation". Not ADJACENT to "causal inference."
- Interviewed stakeholders and wrote a roadmap → ADJACENT to "product discovery" and "cross-functional collaboration."

When a call is genuinely close, put it in GAP and note it as borderline in the report. The user can overrule you. You should not overrule them into a bad interview.

## Step 3 — Rewrite

Default aggressiveness is **moderate**: reword bullets and reorder them within a role. Don't swap in entirely different projects or roles unless the user asks. If the user specifies "conservative" (reword only, keep order) or "aggressive" (restructure, swap content), follow that instead.

### Hard rules

**Never alter a number.** Percentages, dollar figures, counts, durations. These are the candidate's credibility and the most likely thing to be probed. `35%` stays `35%`. `$10,000` stays `$10,000`. `20+ events` stays `20+ events`. If a rewrite would require changing a number to make sense, the rewrite is wrong.

**Never add a technology to the skills section that isn't already there**, unless the user explicitly confirms they know it. Adding to the skills list is the single easiest way to accidentally lie, because it takes no justification — that's exactly why it needs a confirmation gate.

**Preserve the resume's structure and length.** A one-page resume must stay one page. If the resume has three bullets per role, the tailored version has three bullets per role. Rewrites replace text; they don't append.

**Lead bullets with the JD's vocabulary where honest.** ATS parsers and human skimmers both weight the front of a line. "Made a checkout service" becomes "Built a distributed checkout service used by 5 internal teams" if the JD's language is distributed systems — same fact, their dialect.

**Keep every bullet a claim about outcome, not activity.** If the original says what was achieved, the rewrite must too. Don't trade a measurable result for a keyword.

**Don't over-tailor to one JD.** Bullets should read well to anyone in that field.

### LaTeX-specific handling

- Read the preamble and any custom `.sty` first. Find which macro holds a resume bullet (`\rbull{...}` in the bundled template, often `\resumeItem{...}` elsewhere). That macro's argument is the only thing you rewrite. Leave the name, contact, section and heading macros alone.
- If the resume uses a custom `.sty`, copy it into the output directory before compiling.
- Preserve the document's custom macros exactly. Rewrite the *arguments* of the bullet macro only, never the macro names.
- Escape reserved characters in inserted text: `%` `&` `_` `#` `$` `{` `}` become `\%` `\&` `\_` `\#` `\$` `\{` `\}`. An unescaped `%` silently comments out the rest of the line, which produces a resume with a missing bullet and no error.
- Leave the preamble, spacing commands, and `\vspace` tweaks alone. Those are usually load-bearing for the one-page fit.

## Step 4 — Compile and verify

```bash
cd <output-dir>
pdflatex -interaction=nonstopmode <company>-<date>.tex
```

Then verify page count. **This check is not optional** — a two-page resume from a one-page master is a silent, serious failure:

```bash
pdfinfo <company>-<date>.pdf | grep Pages
```

If it grew to two pages, tighten the rewrite rather than shrinking margins or font size. Reducing whitespace to fit padded text is how a readable resume becomes an unreadable one. Cut words instead.

If compilation fails, report the actual LaTeX error and the line number. Don't silently fall back to delivering an uncompiled file.

## Step 5 — Output

Write to a per-application path, never over the master:

```
out/<company>-<role-slug>-<YYYY-MM-DD>.tex
out/<company>-<role-slug>-<YYYY-MM-DD>.pdf
```

Keeping every version means the candidate can see what they sent to whom, which matters when the interview happens six weeks later.

## Step 6 — Report

Always produce this, in this order. The gap report is the most valuable output — more than the resume itself, because it's the thing that tells the candidate what to actually go learn.

```markdown
## Tailored for: <Company> — <Role>

### Changes made
- <original bullet> → <rewritten bullet>  [keyword: <term>]
  (repeat per change)

### Keywords matched
<HAVE and ADJACENT terms now present, comma-separated>

### Gaps — do not fake these
- <keyword>: no evidence in your background. <One line: worth learning before interviews, or safe to ignore for this role.>

### Verification
- Page count: <N> (master: <N>)
- Numbers unchanged: yes/no
- Skills section modified: yes/no
```

If the gap list is long relative to the match list, say plainly that the role may be a stretch. That's more useful than a confidently tailored resume for a job the candidate won't get.

## Worked example

**JD asks for:** observability, distributed systems, Kubernetes

**Original bullets:**
```latex
\rbull{Made a checkout service in Go used by 5 internal teams, with retries and request logging}
\rbull{Wrote a script that collects server logs every minute and posts errors to the team chat}
```

**Ledger:**
```
distributed systems  → ADJACENT (service called by 5 teams, handles retries)
observability        → ADJACENT (log collection and error alerts)
Kubernetes           → GAP      (nothing in the resume)
```

**Rewritten:**
```latex
\rbull{Built a distributed checkout service in Go used by 5 internal teams, with retries and request logging}
\rbull{Wrote observability tooling that collects server logs every minute and posts errors to the team chat}
```

Same facts. Same numbers. The JD's vocabulary. Kubernetes goes in the gap report, not the resume.
