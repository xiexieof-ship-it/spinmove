import re
fp = r'd:\zhousishixun\spinmove\index.html'
html = open(fp, encoding='utf-8').read()

# The problem: Python script wrote JS strings with unescaped apostrophes
# JS string like: 'me.calories': '🔥 Today's Calories'  — bad
# Fix: find all such strings and escape apostrophes inside single quotes
# Easiest: replace common known broken strings
broken = [
    ("'🔥 Today's Calories'", "'🔥 Today\\'s Calories'"),
    ("'Today's Progress'", "'Today\\'s Progress'"),
    ("'Today's Summary'", "'Today\\'s Summary'"),
    ("'Healthy day — no snacks!'", "'Healthy day — no snacks!'"),
    ('"Today\'s Progress"', '"Today\\\'s Progress"'),
]

# Actually simpler approach — replace all "Today's" with "Today\'s" ONLY inside JS single-quoted strings
# Let's just use regex: find pattern '...'s...' and escape the apostrophe
def fix_apostrophes_in_js_strings(text):
    # Find JS single-quoted strings and escape apostrophes inside
    result = []
    i = 0
    in_script = False
    while i < len(text):
        # Detect <script> start
        if text[i:i+8] == '<script>':
            in_script = True
            result.append(text[i:i+8])
            i += 8
            continue
        if text[i:i+9] == '</script>':
            in_script = False
            result.append(text[i:i+9])
            i += 9
            continue
        
        if in_script and text[i] == "'":
            # Look for matching closing quote
            j = i + 1
            while j < len(text) and text[j] != "'":
                if text[j] == '\\': j += 2; continue
                j += 1
            if j < len(text):
                # Found string text[i+1:j], escape apostrophes inside
                inner = text[i+1:j].replace("'", "\\'")
                result.append("'" + inner + "'")
                i = j + 1
                continue
        
        result.append(text[i])
        i += 1
    return ''.join(result)

html = fix_apostrophes_in_js_strings(html)
open(fp,'w',encoding='utf-8').write(html)
print('Fixed apostrophes')
