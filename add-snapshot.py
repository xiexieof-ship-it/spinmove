"""Add daily snapshot + history calendar to SportSpinner.
1. Snapshot: every time meals/water/snack changes, save sm_snapshot_YYYY-MM-DD
2. History UI in Me page: list all dates with data, click to view
"""
import re

fp = r'd:\zhousishixun\spinmove\index.html'
html = open(fp, 'r', encoding='utf-8').read()

# ============================================
# STEP 1: Add snapshot CSS
# ============================================
snap_css = """
    /* ============ History Calendar ============ */
    .hist-date-btn {
      display:inline-block;margin:3px;padding:8px 12px;border-radius:10px;
      background:#FFF8E1;color:#5D4420;font-size:12px;font-weight:600;
      border:1px solid #E8D7B0;cursor:pointer;
    }
    .hist-date-btn:hover { background:#FFEFC2; }
    .hist-date-btn.today { background:linear-gradient(135deg,#FFD54F,#FF8A65);color:#fff;border-color:#FF8A65; }
    .hist-date-view {
      margin-top:12px;padding:12px;background:#FFF8E1;border-radius:12px;font-size:12px;line-height:1.9;color:#5D4420;
    }
    .hist-date-view .hdv-title { font-weight:800;color:#FF8A65;margin-bottom:6px; }
"""
html = html.replace('  </style>', snap_css + '\n  </style>', 1)

# ============================================
# STEP 2: Insert History Calendar HTML (after Today's Tracker, before bottom-pad)
# ============================================
hist_html = """
      <!-- 📜 History Calendar (all dates) -->
      <div class="section-title">📜 History Calendar</div>
      <div class="card">
        <div id="hist-cal-list" style="display:flex;flex-wrap:wrap;gap:4px;"></div>
        <div id="hist-cal-view" style="display:none;"></div>
        <div id="hist-cal-empty" style="font-size:12px;color:#BBA88A;text-align:center;padding:8px;">No history yet — records appear here after you use the app 📅</div>
      </div>

"""
html = html.replace('      <div class="bottom-pad"></div>', hist_html + '      <div class="bottom-pad"></div>', 1)

# ============================================
# STEP 3: Add snapshot functions + history calendar render
# INSERT before "let sports = []"
# ============================================
hist_js = """
/* =============================================
   📜 DAILY SNAPSHOT — one record per day, forever
   ============================================= */
function saveDailySnapshot() {
  const tk = todayKey();
  const snap = {
    date: tk,
    count: count,
    water: water,
    meals: {
      breakfast: meals.breakfast || { foods: [] },
      lunch:     meals.lunch     || { foods: [] },
      dinner:    meals.dinner    || { foods: [] }
    },
    snack: snack,
    calTotal: mealTotalCal(meals.breakfast) + mealTotalCal(meals.lunch) + mealTotalCal(meals.dinner),
    savedAt: new Date().toISOString()
  };
  localStorage.setItem('sm_snap_' + tk, JSON.stringify(snap));
}
function listAllSnapshots() {
  const snaps = [];
  for (let i = 0; i < localStorage.length; i++) {
    const key = localStorage.key(i);
    if (key.startsWith('sm_snap_')) {
      try { snaps.push(JSON.parse(localStorage.getItem(key))); } catch(e){}
    }
  }
  return snaps.sort((a,b) => b.date.localeCompare(a.date));  // newest first
}

/* =============================================
   📜 History Calendar UI
   ============================================= */
function renderHistoryCalendar() {
  const snaps = listAllSnapshots();
  const listEl = document.getElementById('hist-cal-list');
  const viewEl = document.getElementById('hist-cal-view');
  const emptyEl = document.getElementById('hist-cal-empty');
  if (!listEl) return;

  if (!snaps.length) {
    listEl.innerHTML = ''; viewEl.style.display = 'none';
    if (emptyEl) emptyEl.style.display = 'block';
    return;
  }
  if (emptyEl) emptyEl.style.display = 'none';

  // Show last 14 dates as buttons
  const now = todayKey();
  listEl.innerHTML = snaps.slice(0,14).map(s => {
    const isToday = s.date === now;
    const label = s.date.slice(5) + (isToday ? ' (today)' : '');  // MM-DD format
    return `<button class="hist-date-btn ${isToday?'today':''}" onclick="showHist('${s.date}')">${label}</button>`;
  }).join('');

  // Auto show today
  showHist(now);
}

function showHist(date) {
  const raw = localStorage.getItem('sm_snap_' + date);
  if (!raw) return;
  const s = JSON.parse(raw);
  const v = document.getElementById('hist-cal-view');
  const b = (n) => n ? '✅' : '—';

  function mealSum(m) {
    if (!m || !m.foods) return 0;
    return m.foods.reduce((t,f) => t + (f.calories||0), 0);
  }
  function mealFoodsHtml(m) {
    if (!m || !m.foods || !m.foods.length) return '—';
    return m.foods.map(f => `${f.name} ${f.grams}g · ${f.calories} kcal`).join('<br>');
  }

  v.innerHTML = `
    <div class="hdv-title">📅 ${date}</div>
    <div>💧 Water: ${(s.water||[0,0,0,0]).reduce((a,b)=>a+b,0)} / 4</div>
    <div>🍳 Breakfast: ${mealSum(s.meals?.breakfast||{})} kcal</div>
    <div style="margin-left:14px;">${mealFoodsHtml(s.meals?.breakfast||{})}</div>
    <div>🍱 Lunch: ${mealSum(s.meals?.lunch||{})} kcal</div>
    <div style="margin-left:14px;">${mealFoodsHtml(s.meals?.lunch||{})}</div>
    <div>🍲 Dinner: ${mealSum(s.meals?.dinner||{})} kcal</div>
    <div style="margin-left:14px;">${mealFoodsHtml(s.meals?.dinner||{})}</div>
    <div>🧋 Snack: ${s.snack===null?'—':(s.snack==='1'?'✅ Healthy':'⚠️ Indulged')}</div>
    <div style="font-weight:700;color:#FF8A65;margin-top:4px;">🔥 Total: ${s.calTotal||0} kcal</div>
  `;
  v.style.display = 'block';
}

function showToast(msg) { let t=document.getElementById('__toast'); if(!t){t=document.createElement('div');t.id='__toast';Object.assign(t.style,{position:'fixed',bottom:'140px',left:'50%',transform:'translateX(-50%)',background:'rgba(0,0,0,.85)',color:'#fff',padding:'10px 18px',borderRadius:'20px',fontSize:'13px',zIndex:'9999',pointerEvents:'none',transition:'opacity .3s'});const pf=document.querySelector('.phone-frame');(pf||document.body).appendChild(t);}t.textContent=msg;t.style.opacity='1';setTimeout(()=>t.style.opacity='0',2000);}
let sports = [];"""

html = html.replace('let sports = [];', hist_js, 1)

# ============================================
# STEP 4: Insert saveDailySnapshot() calls — every point where meals/water/snack changes
# ============================================
# After toggleMeal
html = html.replace(
    "  spSetList(K.MEALS, meals);\n  renderMealPlates();\n  renderCheckin();\n}",
    "  spSetList(K.MEALS, meals);\n  renderMealPlates();\n  renderCheckin();\n  saveDailySnapshot();\n}",
    1
)
# After removeFood
html = html.replace(
    "  renderMealPlates();\n  renderCheckin();\n  if (typeof renderMePage === 'function') renderMePage();\n}",
    "  renderMealPlates();\n  renderCheckin();\n  if (typeof renderMePage === 'function') renderMePage();\n  saveDailySnapshot();\n}",
)
# After addFood
html = html.replace(
    "  renderMealPlates();\n  renderCheckin();\n  if (typeof renderMePage === 'function') renderMePage();\n  showToast('✅ AI added ' + match.n + ' ' + grams + 'g = ' + calories + ' kcal');",
    "  renderMealPlates();\n  renderCheckin();\n  if (typeof renderMePage === 'function') renderMePage();\n  saveDailySnapshot();\n  showToast('✅ AI added ' + match.n + ' ' + grams + 'g = ' + calories + ' kcal');",
    1
)
# After water toggle
html = html.replace(
    "  spSetList(K.WATER, water);\n  renderCheckin();",
    "  spSetList(K.WATER, water);\n  renderCheckin();\n  saveDailySnapshot();",
)
# After snack toggle
html = html.replace(
    "  saveSnack();\n  renderCheckin();",
    "  saveSnack();\n  renderCheckin();\n  saveDailySnapshot();",
)

# ============================================
# STEP 5: Call renderHistoryCalendar on init
# ============================================
html = html.replace(
    "  if (typeof renderMePage === 'function') renderMePage();",
    "  if (typeof renderMePage === 'function') renderMePage();\n  renderHistoryCalendar();",
    1
)

# Also call after midnight switch  
html = html.replace(
    "    water = spGetList(K.WATER, DEFAULTS.WATER);",
    "    water = spGetList(K.WATER, DEFAULTS.WATER);\n    renderHistoryCalendar();",
    1
)

open(fp, 'w', encoding='utf-8').write(html)
print("Done. Size:", len(html))
