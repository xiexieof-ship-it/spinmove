import re
fp = r'd:\zhousishixun\spinmove\index.html'
html = open(fp, encoding='utf-8').read()

# Find JS string context: inside <script>...</script>
script_match = re.search(r'<script>(.*?)</script>', html, re.DOTALL)
if script_match:
    js = script_match.group(1)
    
    # Find all lines with problematic apostrophes
    broken_lines = []
    for i, line in enumerate(js.split('\n')):
        # Look for pattern: '...'s...'  or '...'re...' etc
        # Simplest: check for unescaped apostrophe in single-quoted strings
        stripped = line.strip()
        if stripped.startswith("'") or stripped.startswith('"'):
            # This is an object value line
            # Count quotes
            singles = stripped.count("'")
            doubles = stripped.count('"')
            if singles % 2 != 0 and doubles == 0:
                broken_lines.append((i, stripped[:100]))
    
    print(f"Lines with odd single quotes: {len(broken_lines)}")
    for ln, content in broken_lines[:20]:
        print(f"  L{ln}: {content}")
else:
    print("No script found")
