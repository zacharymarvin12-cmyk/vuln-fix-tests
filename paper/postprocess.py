#!/usr/bin/env python3
from pathlib import Path
import re

p = Path("PAPER.tex")
t = p.read_text()
start = t.index("\\textbf{Code: MIT. Paper: CC BY 4.0.}")
end = t.index("\\section{Introduction}")
banner = t[start:end].strip() + "\n\n"
t = t[:start] + t[end:]
needle = "\\maketitle\n"
if needle not in t:
    raise SystemExit("maketitle not found")
t = t.replace(needle, needle + banner, 1)

def to_path(m):
    s = m.group(1)
    raw = s.replace("\\_", "_").replace("\\#", "#").replace("\\{", "{").replace("\\}", "}")
    return "\\path{" + raw + "}"

t = re.sub(r"\\texttt\{(/workspace/[^}]*)\}", to_path, t)
t = re.sub(r"\\texttt\{(repro-bundle/[^}]*)\}", to_path, t)
t = re.sub(r"\\texttt\{([0-9a-f]{16,64})\}", to_path, t)
t = re.sub(r"\\texttt\{((?:depth/)?E3\\_LABEL\\_INSTRUCTIONS\.md)}", to_path, t)
t = re.sub(r"\\texttt\{(repro/out/[^}]*)\}", to_path, t)
p.write_text(t)
print("post-processed PAPER.tex; path count", t.count("\\path{"))
