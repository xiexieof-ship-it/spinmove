"""Fix: add data-i18n to ALL hardcoded UI text so language switcher translates everything."""
import re

fp = r'd:\zhousishixun\spinmove\index.html'
html = open(fp, encoding='utf-8').read()

# ============================================
# 1. Replace ALL nav-bar text with data-i18n
# ============================================
nav_replacements = [
    # Home page nav bar
    ('<div class="nav-item selected"><span class="nav-icon">🏠</span>Home</div>', 
     '<div class="nav-item selected" data-i18n="app.nav.home"><span class="nav-icon">🏠</span>Home</div>'),
    ('<div class="nav-item" onclick="show(\'page-checkin\')"><span class="nav-icon">✅</span>Track</div>',
     '<div class="nav-item" onclick="show(\'page-checkin\')" data-i18n="app.nav.track"><span class="nav-icon">✅</span>Track</div>'),
    ('<div class="nav-item" onclick="show(\'page-box\')"><span class="nav-icon">🎁</span>Rewards</div>',
     '<div class="nav-item" onclick="show(\'page-box\')" data-i18n="app.nav.box"><span class="nav-icon">🎁</span>Rewards</div>'),
    ('<div class="nav-item" onclick="show(\'page-me\')"><span class="nav-icon">👤</span>Me</div>',
     '<div class="nav-item" onclick="show(\'page-me\')" data-i18n="app.nav.me"><span class="nav-icon">👤</span>Me</div>'),
]

# Just do string replacements - each page's nav bar is same pattern but different page context
# Better approach: find all nav-bar sections and replace children
# Let me just do global replacements for all 4 nav items
for pattern, repl in [
    ('<span class="nav-icon">🏠</span>Home', '<span class="nav-icon">🏠</span>Home'),
    ('<span class="nav-icon">✅</span>Track', '<span class="nav-icon">✅</span>Track'),
    ('<span class="nav-icon">🎁</span>Rewards', '<span class="nav-icon">🎁</span>Rewards'),
    ('<span class="nav-icon">👤</span>Me', '<span class="nav-icon">👤</span>Me'),
]:
    pass  # skip, handle below

# Use regex to find ALL nav-item divs and add data-i18n
def fix_nav_items(html):
    # Match: <div class="nav-item..."...>...</div> where text is like "🏠 Home"
    nav_map = {
        '🏠': 'app.nav.home',
        '✅': 'app.nav.track', 
        '🎁': 'app.nav.box',
        '👤': 'app.nav.me',
    }
    def replacer(m):
        full = m.group(0)
        icon_match = re.search(r'nav-icon">(\S)</span>(\w+)', full)
        if icon_match:
            icon = icon_match.group(1)
            key = nav_map.get(icon)
            if key and 'data-i18n' not in full:
                # Insert data-i18n before first space after class
                full = full.replace('<div class="nav-item', f'<div class="nav-item" data-i18n="{key}"')
        return full
    
    return re.sub(r'<div class="nav-item[^"]*"[^>]*>.*?</div>', replacer, html)

html = fix_nav_items(html)

# ============================================
# 2. Add data-i18n to all app-bar titles
# ============================================
title_map = {
    '🏠 Sport Spinner': 'app.wheel-record',
    '✅ Daily Tracker': 'track.title',
    '🎁 Reward Box': 'box.title',
    '👤 Me': 'me.title',
}
for eng_text, key in title_map.items():
    html = html.replace(
        f'<span class="app-bar-title">{eng_text}</span>',
        f'<span class="app-bar-title" data-i18n="{key}">{eng_text}</span>'
    )

# ============================================
# 3. Add data-i18n to section titles  
# ============================================
section_map = {
    '🔥 Sport Spinner': 'me.profile',
    '🏃 Edit Sports': 'me.edit-sports',
    '✏️ Edit Rewards': 'me.edit-rewards',
    '📋 Daily Activity': 'me.history',
    '📅 Today\'s Tracker': 'me.today',
    '🔥 Today\'s Calories': 'me.calories',
    '📅 Today\'s Summary': 'me.summary',
    '🌐 Language': 'me.lang',
}
for eng_text, key in section_map.items():
    html = html.replace(
        f'<div class="section-title">{eng_text}</div>',
        f'<div class="section-title" data-i18n="{key}">{eng_text}</div>'
    )

# Checkin page sections
checkin_sections = [
    ('💧 Drink Water', 'track.water'),
    ('🍽️ Meals', 'track.meals'),
    ('🧋 Snacks / Drinks', 'track.snacks'),
]
for eng_text, key in checkin_sections:
    html = html.replace(
        f'<div class="section-title">{eng_text}</div>',
        f'<div class="section-title" data-i18n="{key}">{eng_text}</div>'
    )

# ============================================
# 4. Update applyI18n() to also update nav-bar items  
# ============================================
# The current applyI18n already handles data-i18n globally - good!
# But nav bar items also need their text updated (icon stays, label changes)
# We need smarter handling: keep emoji, change only the label after it

new_apply_i18n = """function applyI18n() {
  document.documentElement.lang = CURRENT_LANG === 'ur' ? 'ur-PK' : (CURRENT_LANG === 'zh' ? 'zh-CN' : 'en');
  document.documentElement.dir = CURRENT_LANG === 'ur' ? 'rtl' : 'ltr';
  document.title = t('app.title');
  
  // Standard data-i18n replacement
  document.querySelectorAll('[data-i18n]').forEach(el => {
    const k = el.getAttribute('data-i18n');
    el.textContent = t(k);
  });

  // Nav bar: keep emoji icon, translate label only
  document.querySelectorAll('.nav-item').forEach(el => {
    const icon = el.querySelector('.nav-icon');
    const iconHTML = icon ? icon.outerHTML : '';
    const key = el.getAttribute('data-i18n');
    if (key && icon) {
      el.innerHTML = iconHTML + t(key).split(' ').pop();
    }
  });

  // Snack button text
  const snackText = document.getElementById('snack-text');
  const snackIcon = document.getElementById('snack-icon');
  if (snackText && typeof updateSnackUI === 'function') updateSnackUI();
  
  // Dialog texts
  const dlgTitle = document.querySelector('#dialog-yesno .dialog-title');
  if (dlgTitle) dlgTitle.textContent = t('app.dialog.yougot');
  
  // Refresh all dynamic sections
  if (typeof renderWheelLabels === 'function') renderWheelLabels();
  if (typeof updateCounter === 'function') updateCounter();
  if (typeof renderCheckin === 'function') renderCheckin();
  if (typeof renderRewards === 'function') renderRewards();
  if (typeof renderMePage === 'function') renderMePage();
  if (typeof renderMealPlates === 'function') renderMealPlates();
  
  // Re-select active lang button style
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

old_apply_pattern = re.compile(r'function applyI18n\(\) \{[^}]*\n\}.*?(?=\nfunction |\nlet )', re.DOTALL)
html = old_apply_pattern.sub(new_apply_i18n + '\n\n', html, count=1)

open(fp, 'w', encoding='utf-8').write(html)
print("i18n fix applied. Size:", len(html))
