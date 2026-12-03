import re

fp = r'd:\zhousishixun\spinmove\index.html'
html = open(fp, encoding='utf-8').read()

# Step 1: Fix ALL double-quote bugs data-i18n="xxx"" -> data-i18n="xxx"
html = re.sub(r'data-i18n="([^"]+)""', r'data-i18n="\1"', html)
print("Fixed double-quote:", html.count('"" '), "remaining")

# Step 2: Insert language switcher at TOP of Me page (right after profile-header)
lang_html = """
      <!-- 🌐 Language Switcher -->
      <div class="section-title">🌐 Language</div>
      <div class="card" style="padding:12px;">
        <div style="font-size:11px;color:#BBA88A;margin-bottom:8px;">Tap to change · 点击切换 · اپنی زبان منتخب کریں</div>
        <div style="display:flex;gap:8px;">
          <button onclick="setLang('en')" id="lang-en-btn"
            style="flex:1;padding:14px 8px;border:2px solid;border-radius:12px;font-size:14px;font-weight:700;cursor:pointer;background:white;color:#5D4420;">
            🇬🇧 English
          </button>
          <button onclick="setLang('zh')" id="lang-zh-btn"
            style="flex:1;padding:14px 8px;border:2px solid;border-radius:12px;font-size:14px;font-weight:700;cursor:pointer;background:white;color:#5D4420;">
            🇨🇳 中文
          </button>
          <button onclick="setLang('ur')" id="lang-ur-btn"
            style="flex:1;padding:14px 8px;border:2px solid;border-radius:12px;font-size:13px;font-weight:700;cursor:pointer;background:white;color:#5D4420;">
            🇵🇰 اردو
          </button>
        </div>
      </div>
"""
# Insert after profile-header div (right before 运动项目编辑)
marker = '      <!-- 运动项目编辑（放最上面，一进页就能看到） -->'
html = html.replace(marker, lang_html + '\n' + marker, 1)
print("Language switcher inserted")

# Step 3: Update applyI18n() to also update the active language button highlight
old_apply_end = """  // Re-select active lang button style
  ['en', 'zh', 'ur'].forEach(l => {
    const btn = document.getElementById('lang-' + l + '-btn');
    if (btn) {
      if (l === CURRENT_LANG) {
        btn.style.background = 'linear-gradient(135deg,#FFD54F,#FF8A65)';
        btn.style.color = '#fff';
        btn.style.borderColor = '#FF8A65';
        btn.style.fontWeight = '700';
      } else {
        btn.style.background = '#FFEFC2';
        btn.style.color = '#8B6F47';
        btn.style.borderColor = '#E8D7B0';
      }
    }
  });
}"""
# Find this block and make sure it exists. If not, append to applyI18n

# Step 4: Add data-i18n to remaining hardcoded text
add_i18n = [
    ('<div class="section-title">🏃 Edit Sports（转盘）</div>', '<div class="section-title" data-i18n="me.edit-sports">🏃 Edit Sports</div>'),
    ('Save Sports', 'Save Sports'),  # JS string, skip here
    ('<div class="section-title">🔥 Today\'s Calories</div>', '<div class="section-title" data-i18n="me.calories">🔥 Today\'s Calories</div>'),
]
for old, new in add_i18n:
    html = html.replace(old, new, 1)

open(fp, 'w', encoding='utf-8').write(html)
print("Done. Size:", len(html))
