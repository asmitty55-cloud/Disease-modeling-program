from pathlib import Path
import html
import re

path = Path("model.html")

if not path.exists():
    raise SystemExit("model.html not found.")

s = path.read_text(encoding="utf-8")

# Decode pasted HTML entities repeatedly.
previous = None
while previous != s:
    previous = s
    s = html.unescape(s)

begin = "/* === BEGIN local override: Delia threshold scaling + blight calendar matrix === */"
end = "/* === END local override === */"
marker = "loadSites()\n  .then(loadModel)"

# Remove corrupted local override block.
if begin in s:
    b = s.index(begin)

    if end in s[b:]:
        e = s.index(end, b) + len(end)
    elif marker in s[b:]:
        e = s.index(marker, b)
    else:
        e = len(s)

    s = s[:b] + "\n" + s[e:]

# Remove any visibly corrupted JavaScript fragments, just in case.
bad_patterns = [
    r"function selectVisibleThreshold\*.*?\n",
    r".*const\*sorted.*?\n",
    r".*f\*r \(const threshold.*?\n",
    r".*conti\*ue.*?\n",
]

for pattern in bad_patterns:
    s = re.sub(pattern, "", s)

# Ensure URL strings use a real ampersand.
s = s.replace("&amp;model=", "&model=")
s = s.replace("&amp;", "&")

# Fix navigation header.
clean_header = """<header>
  <h1>Model Output</h1>
  <nav>
    /Model selection</a>
    /statusStatus</a>
  </nav>
</header>"""

s = re.sub(
    r"<header>.*?</header>",
    clean_header,
    s,
    count=1,
    flags=re.S
)

# Ensure Chart.js script tags are present once.
s = re.sub(r".*cdn\.jsdelivr\.net/npm/chart\.js.*\n?", "", s)
s = re.sub(r".*cdn\.jsdelivr\.net/npm/hammerjs.*\n?", "", s)
s = re.sub(r".*cdn\.jsdelivr\.net/npm/chartjs-plugin-zoom.*\n?", "", s)

script_tags = """<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.3/dist/chart.umd.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/hammerjs@2.0.8/hammer.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/chartjs-plugin-zoom@2.2.0/dist/chartjs-plugin-zoom.min.js"></script>
"""

s = re.sub(
    r'(<meta name="viewport" content="width=device-width, initial-scale=1">\s*)',
    r'\1\n' + script_tags + "\n",
    s,
    count=1
)

path.write_text(s, encoding="utf-8")

templates_path = Path("templates") / "model.html"
if templates_path.parent.exists():
    templates_path.write_text(s, encoding="utf-8")
    print("Also wrote templates/model.html")

print("Restored model.html by removing corrupted override block.")
print("BEGIN override still present:", begin in s)
print("Unexpected star fragment present:", "selectVisibleThreshold*" in s)
print("api/sites present:", "/api/sites" in s)
print("api/model present:", "/api/model" in s)
print("Chart.js present:", "chart.umd.min.js" in s)