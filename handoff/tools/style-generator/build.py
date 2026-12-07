"""Build the single-file style generator: generator.html with the homepage's shapes-phase.js inlined, so it
opens from disk and can be sent as one file.

    python3 handoff/tools/style-generator/build.py   ->  handoff/tools/comp-ai-style-generator.html
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..", "..")
TAG = '<script src="../../../homepage/assets/js/shapes-phase.js"></script>'

src = open(os.path.join(HERE, "generator.html")).read()
assert TAG in src, "generator.html does not load the homepage's shapes-phase.js"
data = open(os.path.join(ROOT, "homepage", "assets", "js", "shapes-phase.js")).read()
out = os.path.join(ROOT, "handoff", "tools", "comp-ai-style-generator.html")
with open(out, "w") as f:
    f.write(src.replace(TAG, "<script>\n" + data + "</script>"))
print(f"{os.path.relpath(out, ROOT)}: {os.path.getsize(out) // 1024} KB")
