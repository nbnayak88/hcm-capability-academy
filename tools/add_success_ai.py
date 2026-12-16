#!/usr/bin/env python3
"""Add the shared Success AI assistant (one script, hosted once) to every HTML page in a folder.

Idempotent, stdlib only. Pages opt out with <meta name="sla-ai" content="off">.
Usage: python3 add_success_ai.py <folder> [--check]
"""
import re, sys
from pathlib import Path

SRC = "https://nbnayak88.github.io/learning-township/assets/success-ai.js"
BLOCK = f'<!-- sla-success-ai:begin --><script src="{SRC}" defer></script><!-- sla-success-ai:end -->'
RE_AI = re.compile(r"<!-- sla-success-ai:begin -->.*?<!-- sla-success-ai:end -->(?:\r?\n)?", re.S)
RE_HTML = re.compile(r"<html[\s>]", re.I)
RE_BODY = re.compile(r"</body\s*>", re.I)
RE_END = re.compile(r"</html\s*>", re.I)
SKIP = {".git", "node_modules", "_site", "vendor", ".venv", "dist"}

def inject(src):
    if 'sla-success-ai' in src and RE_AI.search(src) and BLOCK in src:
        return src
    src = RE_AI.sub("", src)
    if not RE_HTML.search(src):
        return src
    m = RE_BODY.search(src) or RE_END.search(src)
    off = m.start() if m else len(src)
    return src[:off] + BLOCK + "\n" + src[off:]

def main():
    root = Path(sys.argv[1]); check = "--check" in sys.argv
    n = ch = 0
    for p in sorted(root.rglob("*.html")):
        if SKIP & set(p.relative_to(root).parts):
            continue
        try:
            a = p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        b = inject(a)
        n += 1
        if a != b:
            ch += 1
            if not check:
                p.write_text(b, encoding="utf-8")
    print(f"{n} html files, {ch} {'need' if check else 'updated'}")
    if check and ch: sys.exit(1)
main()
