import re
html = open(r'd:\zhousishixun\spinmove\index.html', encoding='utf-8').read()

# Strategy: any sequence of = chars with spaces mixed in, followed by space or identifier
# Convert back all messed-up equality operators
html = re.sub(r'={2,}\s*=\s*', '=== ', html)  # === = or ==== -> ===
html = re.sub(r'==\s*=\s*([a-zA-Z0-9_\'"(])', r'=== \1', html)

open(r'd:\zhousishixun\spinmove\index.html','w',encoding='utf-8').write(html)
print('Fixed')
