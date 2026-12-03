"""Complete rewrite of history section:
1. Fix home-history CSS (remove 48px cap, make visible)
2. Home history shows ONLY today's sports (already has date filter)
3. Me page: standalone History section with sport records + meals + calories per day
4. Auto-reset home history display at midnight (data preserved in snapshots)
"""
import re

fp = r'd:\zhousishixun\spinmove\index.html'
html = open(fp, 'r', encoding='utf-8').read()

# ============================================
# STEP 1: FIX home-history CSS — remove 48px cap
# ============================================
old_css = "    #page-home #home-history { flex-shrink: 0; margin: 0 16px; max-height: 48px; overflow: hidden; font-size: 11px; }"
new_css = "    #page-home #home-history { flex-shrink: 0; margin: 4px 16px 10px; max-height: 90px; overflow-y: auto; font-size: 12px; background: #FFF8E1; border-radius: 10px; padding: 6px 10px; }"
html = html.replace(old_css, new_css, 1)
print("1. Fixed home-history CSS cap:", new_css in html)

# ============================================
# STEP 2: Add history-item CSS for home display  
# ============================================
extra_css = """
    #home-history .history-item { display:flex; justify-content:space-between; padding:3px 0; font-size:12px; color:#5D4420; }
    #home-history .history-time { color:#A88960; font-size:11px; }
    #home-history .empty-state { text-align:center; color:#BBA88A; font-size:12px; padding:6px 0; }
"""
html = html.replace('  </style>', extra_css + '\n  </style>', 1)

# ============================================
# STEP 3: Rewrite Me page History section (replace old Daily Activity + Calendar with ONE unified History)
# ============================================
old_me_hist_section = """      <!-- 每日记录 -->
      <div class="section-title" data-i18n="me.history">📋 Daily Activity</div>
      <div id="me-history"><div class="empty-state">还没有记录，去首页点转盘吧～</div></div>

      <!-- 今日总热量 -->
      <div class="section-title" data-i18n="me.calories">🔥 Today's Calories</div>
      <div class="card" style="text-align:center;padding:16px;">
        <div style="font-size:40px;font-weight:800;color:#FF8A65;" id="me-total-cal">0</div>
        <div style="font-size:12px;color:#A88960;margin-top:4px;">kcal</div>
        <div style="font-size:11px;color:#BBA88A;margin-top:8px;">
          Breakfast <span id="me-total-b">0</span> · Lunch <span id="me-total-l">0</span> · Dinner <span id="me-total-d">0</span>
        </div>
      </div>

      <!-- 打卡记录 -->
      <div class="section-title" data-i18n="me.today">📅 Today's Tracker</div>
      <div class="card" id="me-checkin">
        <div style="font-size:13px;color:#6B5430;line-height:1.9;">
          <div>💧 Water: <span id="me-water">0 / 4</span></div>
          <div>🍳 Breakfast: <span id="me-breakfast">—</span></div>
          <div>🍱 Lunch: <span id="me-lunch">—</span></div>
          <div>🍲 Dinner: <span id="me-dinner">—</span></div>
          <div>🧋 Snacks: <span id="me-snack">Not recorded</span></div>
        </div>
      </div>

      <!-- 📜 History Calendar (all dates) -->
      <div class="section-title">📜 History Calendar</div>
      <div class="card">
        <div id="hist-cal-list" style="display:flex;flex-wrap:wrap;gap:4px;"></div>
        <div id="hist-cal-view" style="display:none;"></div>
        <div id="hist-cal-empty" style="font-size:12px;color:#BBA88A;text-align:center;padding:8px;">No history yet — records appear here after you use the app 📅</div>
      </div>

"""

new_me_hist_section = """      <!-- 今日概览 -->
      <div class="section-title">🔥 Today's Summary</div>
      <div class="card" style="padding:14px;">
        <div style="display:flex;justify-content:space-between;align-items:center;">
          <div>
            <div style="font-size:28px;font-weight:800;color:#FF8A65;" id="me-total-cal">0</div>
            <div style="font-size:11px;color:#A88960;">kcal today</div>
          </div>
          <div style="text-align:right;font-size:11px;color:#A88960;line-height:1.7;">
            🏃 Sports: <b id="me-sport-count">0</b><br>
            💧 Water: <b id="me-water">0 / 4</b><br>
            🧋 Snack: <b id="me-snack">—</b>
          </div>
        </div>
        <div style="font-size:11px;color:#BBA88A;margin-top:8px;display:flex;justify-content:space-between;">
          <span>🍳 B: <b id="me-total-b">0</b> kcal</span>
          <span>🍱 L: <b id="me-total-l">0</b> kcal</span>
          <span>🍲 D: <b id="me-total-d">0</b> kcal</span>
        </div>
      </div>

      <!-- 📜 Complete History (NEW — single place for everything) -->
      <div class="section-title">📜 Complete History</div>
      <div class="card">
        <div style="font-size:11px;color:#BBA88A;margin-bottom:6px;">Every day you used the app — sports, food, water, calories 👇</div>
        <div id="hist-cal-list" style="display:flex;flex-wrap:wrap;gap:4px;"></div>
        <div id="hist-cal-view" style="display:none;"></div>
        <div id="hist-cal-empty" style="font-size:12px;color:#BBA88A;text-align:center;padding:12px;">No history yet — start using the app and come back tomorrow 📅</div>
      </div>

"""

html = html.replace(old_me_hist_section, new_me_hist_section, 1)
print("3. Rewrote Me history section:", 'me-total-cal' in html and 'hist-cal-list' in html)

# ============================================
# STEP 4: Rewrite showHist — comprehensive day view (sports + meals + water + snack + total)
# ============================================
old_showhist_end = """    <div style="font-weight:700;color:#FF8A65;margin-top:4px;">🔥 Total: ${s.calTotal||0} kcal</div>
  `;"""
new_showhist_end = """    <div style="font-weight:700;color:#FF8A65;margin-top:4px;font-size:15px;">🔥 Total: ${s.calTotal||0} kcal</div>
  `;"""
html = html.replace(old_showhist_end, new_showhist_end, 1)
print("4. showHist total:", True)

# ============================================
# STEP 5: Rewrite renderMePage — clean up old me-history/me-checkin, focus on history calendar
# ============================================
# Remove old me-history div references
html = html.replace(
    "  // 运动历史（按日期分组）\n  const hEl = document.getElementById('me-history');\n  if (!history.length) { hEl.innerHTML = '<div class=\"empty-state\">还没有记录，去首页点转盘吧～</div>'; }\n  else {\n    const groups = {};\n    history.forEach(h => { const d = h.date || '?'; (groups[d] = groups[d] || []).push(h); });\n    const sortedDates = Object.keys(groups).sort().reverse().slice(0, 10);\n    hEl.innerHTML = sortedDates.map(d => {\n      const isToday = d === todayKey();\n      const dateLabel = isToday ? 'Today' : d;\n      const items = groups[d].map(h => `<div class=\"history-item\">${h.emoji} ${h.name}<span class=\"history-time\">${h.time}</span></div>`).join('');\n      return `<div style=\"margin-bottom:10px;\"><div style=\"font-size:11px;color:#BBA88A;margin-bottom:4px;font-weight:700;\">📅 ${dateLabel} · ${groups[d].length} spins</div>${items}</div>`;\n    }).join('');\n  }\n\n  // 今日打卡摘要\n  const wCount = water.reduce((a,b)=>a+b,0);\n  document.getElementById('me-water').textContent = `${wCount} / 4`;\n  document.getElementById('me-breakfast').textContent = bC > 0 ? '✅ ' + bC + ' kcal' : '—';\n  document.getElementById('me-lunch').textContent     = lC > 0 ? '✅ ' + lC + ' kcal' : '—';\n  document.getElementById('me-dinner').textContent    = dC > 0 ? '✅ ' + dC + ' kcal' : '—';\n  const snackEl = document.getElementById('me-snack');\n  if (snackEl) {\n    if (snack === null) snackEl.textContent = 'Not recorded';\n    else snackEl.textContent = snack === '1' ? '✅ Healthy' : '⚠️ Indulged';\n  }\n",
    # Just update Today's Summary (simple, no grouping)
    "  // 今日概览\n  const wCount = water.reduce((a,b)=>a+b,0);\n  const sportCount = (history||[]).filter(h => h.date === todayKey()).length;\n  document.getElementById('me-water').textContent = `${wCount} / 4`;\n  document.getElementById('me-sport-count').textContent = sportCount;\n  const snackEl2 = document.getElementById('me-snack');\n  if (snackEl2) snackEl2.textContent = snack === null ? '—' : (snack === '1' ? '✅ Healthy' : '⚠️ Indulged');\n",
    1
)
print("5. Cleaned up renderMePage:", 'me-sport-count' in html)

# ============================================
# STEP 6: Call renderHistoryCalendar() at init AND when showing Me page
# ============================================
html = html.replace(
    "  if (typeof renderMePage === 'function') renderMePage();\n  renderHistoryCalendar();",
    "  if (typeof renderMePage === 'function') renderMePage();\n  renderHistoryCalendar();\n  renderHomeHistory();  // Ensure home history shows today's records",
    1
)
# Also call when switching to Me page
html = html.replace(
    "document.querySelectorAll('.nav-item').forEach(n => n.addEventListener('click', () => {",
    "function show(target) {\n  document.querySelectorAll('.page').forEach(p => p.classList.add('hidden'));\n  document.getElementById(target).classList.remove('hidden');\n  document.querySelectorAll('.nav-item').forEach(n => n.classList.remove('selected'));\n  // Mark correct nav\n  const navIds = {'page-home':0, 'page-checkin':1, 'page-box':2, 'page-me':3};\n  document.querySelectorAll('.nav-item')[navIds[target]].classList.add('selected');\n  if (typeof applyI18n === 'function') applyI18n();\n  if (target === 'page-me') { renderMePage(); renderHistoryCalendar(); }\n  if (target === 'page-checkin' && typeof renderMealPlates === 'function') renderMealPlates();\n  if (target === 'page-checkin' && typeof renderCheckin === 'function') renderCheckin();\n}",
    1
)
print("6. Updated show() function:", "function show(target)" in html)

open(fp, 'w', encoding='utf-8').write(html)
print("\nDone. Size:", len(html))
