---
name: llm-ui-smells
description: Audit and avoid the visual and copy habits that make UI read as AI-generated, such as monospace eyebrows, pulsing status badges, purple gradients and aurora blobs, card-in-card grids, emoji headings, marketing verbs, and copy that leaks the build or the prompt. Use whenever building, restyling or reviewing any user-facing screen, page, component, landing page, dashboard, help site or app UI, and before shipping one. Also use when someone says a UI looks generic, templated, sloppy or "AI-made".
---

# LLM UI smells

Source: birep's gist [LLM UI Smells](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb), worth one read for the full reasoning. One rule sits under all of it:

> If a design choice only exists to announce that the creator knew how to make it, delete it.

Every flourish must orient the user, show a state, or point at the next action. If it does none of those, cut it.

## While building

1. **No eyebrows.** No tiny uppercase monospace label over headings (`01 — OVERVIEW`, `// SYSTEM STATUS`). Monospace is for real code, terminal output and serial numbers.
2. **No leakage.** Copy talks about the user's task. Never the stack, the architecture, the brief, or the prompt ("processed locally in your browser", "built with React", "real services, no mocks"). No raw server states ("in the queue") or database fields as labels.
3. **Badges only for exceptions.** `Error`, `Disconnected`, `Syncing 3 items`. Nothing for normal, permanent states (`Active`, `Live`, `Verified`). Animate a badge only while a real background process runs.
4. **No default purple or aurora.** No unasked `#6366f1`/`#8b5cf6`, no 135° gradients, no blurred glow blobs, no glassmorphism. Neutrals plus one brand accent; solid over gradient.
5. **Fewer boxes.** No card inside a card, no notch or pill tab on card tops, no grid of identical bordered cards by default. Separate with spacing, rules and type scale. Make the main work area large; keep the rest compact.
6. **No emoji in headings, buttons or nav.** Icons come from one set, one weight, and only where they add meaning.
7. **Plain copy.** No elevate, supercharge, unleash, streamline, empower, unlock, transform, seamless, intuitive, cutting-edge. No "not just X, it's Y". No hint that repeats its button. No disabled button whose label is an instruction. Login and empty screens get a title and the action, not slogans.
8. **Don't swap one cliché for another.** Cream paper, editorial serif plus JetBrains Mono, terracotta or sage, `//` headings: the "tasteful AI" look is also slop. Match the domain. A project's own brand kit always wins over this list.

## Before shipping or when reviewing

1. Run the scanner on the changed files for the mechanical smells:
   ```bash
   python3 ~/.claude/skills/llm-ui-smells/scripts/scan.py <files or dirs>
   ```
   It flags candidates, not verdicts. A hit is fine when it is motivated (a real `Syncing` pulse, a brand colour that happens to be violet).
2. Then read every user-facing string as the user would, against rules 2 and 7. The scanner can't judge leakage or redundant hints.
3. Look at the rendered screen (screenshot), not only the code, and check rules 1, 3, 5 and the motivation test.
4. Report each finding as: where, which smell, the fix. Fix what's clearly unmotivated; ask before removing anything the user or a brand kit asked for.
