#!/usr/bin/env python3
"""Flag mechanical LLM UI smells in source files. Candidates only; judge each hit."""
import os, re, sys, pathlib

EXTS = {".html", ".htm", ".css", ".scss", ".js", ".jsx", ".ts", ".tsx", ".vue", ".svelte", ".astro", ".mdx", ".md", ".swift", ".kt", ".json"}
SKIP = {"node_modules", ".git", "dist", "build", ".next", "out", "coverage", "vendor", "Pods"}

RULES = [
    ("purple default", re.compile(r"#(6366f1|8b5cf6|7c3aed|a855f7|4f46e5)\b|\b(indigo|violet|purple)-[4-7]00\b", re.I)),
    ("gradient", re.compile(r"(linear|radial|conic)-gradient\(|\bbg-gradient-to-|\bfrom-\w+-\d{3}\b.*\bto-\w+-\d{3}\b")),
    ("blur / glass", re.compile(r"backdrop-filter(?!:\s*none)|backdrop-blur(?!-none)|\bblur-(2xl|3xl)\b|filter:\s*blur\(\s*[4-9]\d")),
    ("pulse / ping", re.compile(r"\banimate-(pulse|ping)\b|animation:[^;]*\bpulse\b")),
    ("eyebrow", re.compile(r"(uppercase[^\"'`]*tracking-(wide|wider|widest)[^\"'`]*font-mono|font-mono[^\"'`]*uppercase[^\"'`]*tracking-)|>\s*(\d{2}\s*[—–-]|//)\s*[A-Z][A-Z ]{3,}")),
    ("status badge", re.compile(r">\s*(LIVE|ACTIVE|VERIFIED|SYNCED|SYSTEM READY|ONLINE|OPERATIONAL)\s*<")),
    ("marketing verb", re.compile(r"\b(elevate|supercharge|unleash|streamline|empower|unlock|revolutioni[sz]e|seamless(ly)?|cutting-edge|next-generation|game-?chang\w*)\b", re.I)),
    ("not just X", re.compile(r"\bnot just an?\b[^.]{0,60}[—–-]\s*it'?s\b", re.I)),
    ("leakage", re.compile(r"\b(client-side|in your browser|built with|powered by (react|next|hugo|wasm|webassembly)|webassembly|no mocks)\b", re.I)),
    ("emoji", re.compile("[\U0001F300-\U0001FAFF✨⚡⭐]")),
]

def files(args):
    for a in args or ["."]:
        p = pathlib.Path(a)
        if p.is_file():
            yield p
        elif p.is_dir():
            for root, dirs, names in os.walk(p):
                dirs[:] = [d for d in dirs if d not in SKIP]
                for name in names:
                    if os.path.splitext(name)[1] in EXTS:
                        yield pathlib.Path(root, name)

hits = 0
for f in files(sys.argv[1:]):
    try:
        lines = f.read_text(errors="ignore").splitlines()
    except OSError:
        continue
    for n, line in enumerate(lines, 1):
        if len(line) > 2000:
            continue
        for name, rx in RULES:
            if rx.search(line):
                hits += 1
                print(f"{f}:{n}: [{name}] {line.strip()[:140]}")
print(f"\n{hits} candidate(s). Each needs a motivation check; see SKILL.md.", file=sys.stderr)
