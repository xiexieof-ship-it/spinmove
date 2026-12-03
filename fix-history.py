"""Fix sport history: add date, per-day filter, include in snapshots, show in calendar."""
import re

fp = r'd:\zhousishixun\spinmove\index.html'
html = open(fp, encoding='utf-8').read()

# Step 1: Add date field to history push
old_push = "  history.unshift({ emoji: sport.emoji, name: sport.name, time: `${ap} ${String(h12).padStart(2,'0')}:${mm}` });"
new_push = "  history.unshift({ emoji: sport.emoji, name: sport.name, time: `${ap} ${String(h12).padStart(2,'0')}:${mm}`, date: todayKey() });"
html = html.replace(old_push, new_push, 1)
print("1. history push with date:", new_push in html)

# Step 2: Add saveDailySnapshot() call after history push
html = html.replace(
    "  spSetList(K.HISTORY, history);\n  updateCounter();",
    "  spSetList(K.HISTORY, history);\n  saveDailySnapshot();\n  updateCounter();",
    1
)
print("2. snapshot after history:", 'saveDailySnapshot();' in html)

# Step 3: Update saveDailySnapshot() to include today's history
old_snap_break = "    calTotal: mealTotalCal(meals.breakfast) + mealTotalCal(meals.lunch) + mealTotalCal(meals.dinner),"
new_snap_break = """    calTotal: mealTotalCal(meals.breakfast) + mealTotalCal(meals.lunch) + mealTotalCal(meals.dinner),
    sportRecords: (history||[]).filter(h => h.date === tk),"""
html = html.replace(old_snap_break, new_snap_break, 1)
print("3. snapshot has sportRecords:", 'sportRecords' in html)

# Step 4: Update renderHomeHistory — filter to TODAY only
old_home_hist_render = """  if (!history.length) { el.innerHTML = '<div class="empty-state">No records yet todayTap the wheel above to start ✨</div>'; return; }
  el.innerHTML = history.map(h => `<div class="history-item">${h.emoji} ${h.name}<span class="history-time">${h.time}</span></div>`).join('');"""
new_home_hist_render = """  const tk = todayKey();
  const todayHist = history.filter(h => h.date === tk);
  if (!todayHist.length) { el.innerHTML = '<div class="empty-state">No records yet today — tap the wheel above to start ✨</div>'; return; }
  el.innerHTML = todayHist.map(h => `<div class="history-item">${h.emoji} ${h.name}<span class="history-time">${h.time}</span></div>`).join('');"""
html = html.replace(old_home_hist_render, new_home_hist_render, 1)
print("4. home history shows today only:", 'todayHist' in html)

# Step 5: Update renderMePage me-history — show date groups
old_me_hist_render = """  const total = history.length;
  // ...
  const hEl = document.getElementById('me-history');
  if (!history.length) { hEl.innerHTML = '<div class="empty-state">还没有记录，去首页点转盘吧～</div>'; }
  else {
    hEl.innerHTML = history.slice(0, 20).map(h => `<div class="history-item">${h.emoji} ${h.name}<span class="history-time">${h.time}</span></div>`).join('');
  }"""
new_me_hist_render = """  const total = history.length;
  // ...
  const hEl = document.getElementById('me-history');
  if (!history.length) {
    hEl.innerHTML = '<div class="empty-state">还没有记录，去首页点转盘吧～</div>';
  } else {
    // Group by date
    const groups = {};
    history.forEach(h => { const d = h.date || '?'; (groups[d] = groups[d] || []).push(h); });
    const sortedDates = Object.keys(groups).sort().reverse().slice(0, 10);
    hEl.innerHTML = sortedDates.map(d => {
      const isToday = d === todayKey();
      const dateLabel = isToday ? 'Today' : d;
      const items = groups[d].map(h => `
        <div class="history-item">${h.emoji} ${h.name}<span class="history-time">${h.time}</span></div>
      `).join('');
      return `<div style="margin-bottom:10px;"><div style="font-size:11px;color:#BBA88A;margin-bottom:4px;font-weight:700;">📅 ${dateLabel}</div>${items}</div>`;
    }).join('');
  }"""
html = html.replace(old_me_hist_render, new_me_hist_render, 1)
print("5. me history grouped by date:", 'groups' in html)

# Step 6: Update showHist() in calendar — also show sport records
old_hist_view_end = """    <div style="font-weight:700;color:#FF8A65;margin-top:4px;">🔥 Total: ${s.calTotal||0} kcal</div>
  `;"""
new_hist_view_end = """    ${s.sportRecords && s.sportRecords.length ? `
    <div style="margin-top:6px;font-weight:600;">🏃 Sports (${s.sportRecords.length})</div>
    ${s.sportRecords.map(r => `<div style="margin-left:14px;">${r.emoji} ${r.name} · ${r.time}</div>`).join('')}
    ` : ''}
    <div style="font-weight:700;color:#FF8A65;margin-top:4px;">🔥 Total: ${s.calTotal||0} kcal</div>
  `;"""
html = html.replace(old_hist_view_end, new_hist_view_end, 1)
print("6. calendar shows sports:", 'sportRecords' in html)

# Step 7: Migrate old history entries (no date) — add today's date
html = html.replace(
    "history = spGetList(K.HISTORY, []);",
    "history = spGetList(K.HISTORY, []); history.forEach(h => { if (!h.date) h.date = todayKey(); }); spSetList(K.HISTORY, history);",
    1
)
print("7. old history migration:", 'h.date = todayKey()' in html)

open(fp, 'w', encoding='utf-8').write(html)
print("\nDone. Size:", len(html))
