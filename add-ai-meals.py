"""Add AI food calorie calculator to SportSpinner.
User reverted to old plate-row boolean structure — this script replaces it with
expandable meal-blocks with FOOD_DB, autocomplete, AI calorie calculation,
localStorage persistence, and calorie totals in "Me" page.
"""
import re

fp = r'd:\zhousishixun\spinmove\index.html'
html = open(fp, 'r', encoding='utf-8').read()

# ============================================
# STEP 1: ADD CSS for meal-block AI calorie UI
# ============================================
css_add = """
    /* ============ AI Meal Calorie ============ */
    .meal-block {
      background: #fff; border-radius: 14px; overflow: hidden;
      box-shadow: 0 2px 8px rgba(139,111,71,.12); margin-bottom: 10px;
    }
    .meal-header {
      display: flex; align-items: center; gap: 10px; padding: 12px 14px;
      cursor: pointer; user-select: none;
    }
    .meal-header:active { background: #FFEFC2; }
    .meal-icon { font-size: 36px; opacity: .4; filter: grayscale(100%); transition: all .25s; }
    .meal-block.checked .meal-icon { opacity: 1; filter: none; }
    .meal-info { flex: 1; min-width: 0; }
    .meal-title { font-size: 15px; font-weight: 700; color: #5D4420; }
    .meal-sub { font-size: 11px; color: #A88960; margin-top: 2px; }
    .meal-cal { font-size: 13px; font-weight: 700; color: #FF8A65; }
    .meal-cal.zero { color: #CCC; }
    .meal-expand-btn { font-size: 20px; color: #BBA88A; transition: transform .25s; }
    .meal-block.expanded .meal-expand-btn { transform: rotate(180deg); }
    .meal-detail { display: none; padding: 0 14px 14px; border-top: 1px dashed #F0E0C0; }
    .meal-block.expanded .meal-detail { display: block; }
    .food-list { margin-top: 8px; }
    .food-item {
      display: flex; align-items: center; gap: 8px; padding: 8px 10px;
      background: #FFF8E1; border-radius: 8px; margin-bottom: 6px; font-size: 13px;
    }
    .food-item-name { flex: 1; color: #5D4420; font-weight: 600; }
    .food-item-detail { color: #A88960; font-size: 11px; }
    .food-item-cal { color: #FF8A65; font-weight: 700; font-size: 12px; }
    .food-item-del {
      background: #FFE0B2; border: none; color: #8B6F47; border-radius: 50%;
      width: 22px; height: 22px; font-size: 14px; cursor: pointer; line-height: 1;
    }
    .add-food-row { display: flex; gap: 6px; margin-top: 8px; }
    .add-food-input {
      flex: 1; padding: 8px 10px; border: 1px solid #E8D7B0; border-radius: 8px;
      background: #fff; font-size: 13px; outline: none; color: #5D4420; min-width: 0;
    }
    .add-food-input:focus { border-color: #FF8A65; }
    .add-food-row input[type=number] {
      width: 60px; padding: 8px 6px; border: 1px solid #E8D7B0; border-radius: 8px;
      font-size: 13px; outline: none; color: #5D4420; text-align: center;
    }
    .add-food-btn {
      padding: 8px 12px; background: linear-gradient(135deg,#FFD54F,#FF8A65);
      color: #fff; border: none; border-radius: 8px; font-size: 12px; font-weight: 700;
      cursor: pointer; white-space: nowrap;
    }
    .add-food-btn:active { transform: scale(.96); }
    .autocomplete { position: relative; flex: 1; }
    .autocomplete-list {
      position: absolute; left: 0; right: 0; top: 34px; background: #fff;
      border: 1px solid #E8D7B0; border-radius: 8px; max-height: 180px; overflow-y: auto;
      z-index: 99; box-shadow: 0 4px 12px rgba(0,0,0,.15);
    }
    .autocomplete-item {
      padding: 8px 10px; font-size: 13px; color: #5D4420; cursor: pointer;
      border-bottom: 1px solid #FFEFC2;
    }
    .autocomplete-item:last-child { border-bottom: none; }
    .autocomplete-item:hover { background: #FFF3D6; }
    .autocomplete-item .food-cal { color: #FF8A65; font-size: 11px; float: right; }
    .ai-tag {
      display: inline-block; padding: 1px 6px; background: linear-gradient(135deg,#FFD54F,#FF8A65);
      color: #fff; border-radius: 4px; font-size: 10px; font-weight: 700; margin-left: 6px;
    }
    .ai-hint { font-size: 11px; color: #BBA88A; margin-top: 6px; text-align: center; }
"""

html = html.replace('  </style>', css_add + '\n  </style>', 1)

# ============================================
# STEP 2: REPLACE old plate-row HTML with meal-blocks
# ============================================
old_plate_html = """      <!-- 健康饮食打卡 -->
      <div class="section-title" data-i18n="track.meals">🍽️ Meals</div>
      <div class="card">
        <div class="plate-row" id="plate-row">
          <div class="plate-item" data-meal="breakfast" onclick="toggleMeal('breakfast')">
            <div class="plate-icon">🍳</div><div class="plate-label">Breakfast</div>
          </div>
          <div class="plate-item" data-meal="lunch" onclick="toggleMeal('lunch')">
            <div class="plate-icon">🍱</div><div class="plate-label">Lunch</div>
          </div>
          <div class="plate-item" data-meal="dinner" onclick="toggleMeal('dinner')">
            <div class="plate-icon">🍲</div><div class="plate-label">Dinner</div>
          </div>
        </div>
      </div>"""

new_plate_html = """      <!-- 健康饮食打卡 + AI 食物热量 -->
      <div class="section-title" data-i18n="track.meals">🍽️ Meals <span class="ai-tag">AI</span></div>
      <div id="meal-plates"></div>
      <div class="ai-hint">💡 AI auto-detects food · type name + grams to calculate kcal</div>"""

html = html.replace(old_plate_html, new_plate_html, 1)

# ============================================
# STEP 3: ADD FOOD_DB + all meal functions
# ============================================
# Insert right after DEFAULTS block

food_and_funcs = """};

/* =============================================
   AI 食物热量数据库（~80 常见食物，kcal/100g）
   离线可用，即时计算。支持中文 + 英文输入。
   ============================================= */
const FOOD_DB = [
  // === Staples 主食 ===
  { n: '米饭',   e: 'rice',        c: 116 },
  { n: '馒头',   e: 'steamed bun', c: 223 },
  { n: '面条',   e: 'noodles',     c: 109 },
  { n: '包子',   e: 'steamed bun', c: 227 },
  { n: '饺子',   e: 'dumpling',    c: 253 },
  { n: '饼',     e: 'pancake',     c: 256 },
  { n: '油条',   e: 'fried stick', c: 386 },
  { n: '面包',   e: 'bread',       c: 312 },
  { n: '吐司',   e: 'toast',       c: 250 },
  { n: '玉米',   e: 'corn',        c: 112 },
  { n: '红薯',   e: 'sweet potato',c: 99  },
  { n: '土豆',   e: 'potato',      c: 81  },
  { n: '燕麦',   e: 'oatmeal',     c: 377 },
  { n: '白粥',   e: 'porridge',    c: 46  },
  { n: '小米粥', e: 'millet porridge', c: 46 },
  // === Meat 肉类 ===
  { n: '猪肉',   e: 'pork',        c: 395 },
  { n: '猪肉瘦', e: 'lean pork',   c: 143 },
  { n: '牛肉',   e: 'beef',        c: 125 },
  { n: '牛肉瘦', e: 'lean beef',   c: 106 },
  { n: '羊肉',   e: 'mutton',      c: 203 },
  { n: '鸡肉',   e: 'chicken',     c: 167 },
  { n: '鸡腿',   e: 'drumstick',   c: 181 },
  { n: '鸡翅',   e: 'chicken wing',c: 194 },
  { n: '鸡胸',   e: 'chicken breast', c: 133 },
  { n: '鸭肉',   e: 'duck',        c: 240 },
  { n: '培根',   e: 'bacon',       c: 181 },
  { n: '香肠',   e: 'sausage',     c: 508 },
  // === Seafood 水产 ===
  { n: '草鱼',   e: 'grass carp',  c: 113 },
  { n: '鲫鱼',   e: 'crucian carp',c: 108 },
  { n: '带鱼',   e: 'hairtail',    c: 127 },
  { n: '三文鱼', e: 'salmon',      c: 139 },
  { n: '虾',     e: 'shrimp',      c: 93  },
  { n: '虾仁',   e: 'shrimp meat', c: 48  },
  { n: '螃蟹',   e: 'crab',        c: 103 },
  // === Veg 蔬菜 ===
  { n: '白菜',   e: 'cabbage',     c: 15  },
  { n: '菠菜',   e: 'spinach',     c: 23  },
  { n: '西红柿', e: 'tomato',      c: 20  },
  { n: '番茄',   e: 'tomato',      c: 20  },
  { n: '黄瓜',   e: 'cucumber',    c: 15  },
  { n: '冬瓜',   e: 'winter melon',c: 11  },
  { n: '茄子',   e: 'eggplant',    c: 23  },
  { n: '南瓜',   e: 'pumpkin',     c: 22  },
  { n: '胡萝卜', e: 'carrot',      c: 37  },
  { n: '青椒',   e: 'pepper',      c: 22  },
  { n: '土豆熟', e: 'cooked potato', c: 77 },
  { n: '洋葱',   e: 'onion',       c: 40  },
  { n: '芹菜',   e: 'celery',      c: 20  },
  { n: '豆芽',   e: 'bean sprout', c: 18  },
  { n: '生菜',   e: 'lettuce',     c: 13  },
  // === Soy 豆制品 ===
  { n: '豆腐',   e: 'tofu',        c: 82  },
  { n: '豆皮',   e: 'tofu skin',   c: 409 },
  { n: '豆浆',   e: 'soy milk',    c: 31  },
  { n: '黄豆',   e: 'soybean',     c: 359 },
  // === Dairy 蛋奶 ===
  { n: '鸡蛋',   e: 'egg',         c: 144 },
  { n: '鸭蛋',   e: 'duck egg',    c: 180 },
  { n: '牛奶',   e: 'milk',        c: 54  },
  { n: '酸奶',   e: 'yogurt',      c: 72  },
  { n: '奶酪',   e: 'cheese',      c: 328 },
  // === Fruit 水果 ===
  { n: '苹果',   e: 'apple',       c: 52  },
  { n: '香蕉',   e: 'banana',      c: 89  },
  { n: '橙子',   e: 'orange',      c: 47  },
  { n: '橘子',   e: 'tangerine',   c: 43  },
  { n: '西瓜',   e: 'watermelon',  c: 25  },
  { n: '葡萄',   e: 'grape',       c: 44  },
  { n: '梨',     e: 'pear',        c: 44  },
  { n: '草莓',   e: 'strawberry',  c: 32  },
  { n: '芒果',   e: 'mango',       c: 32  },
  { n: '蓝莓',   e: 'blueberry',   c: 57  },
  // === Snack/Drink ===
  { n: '饼干',   e: 'cracker',     c: 435 },
  { n: '巧克力', e: 'chocolate',   c: 586 },
  { n: '薯片',   e: 'chips',       c: 547 },
  { n: '坚果',   e: 'nuts',        c: 610 },
  { n: '花生',   e: 'peanut',      c: 563 },
  { n: '瓜子',   e: 'sunflower seeds', c: 606 },
  { n: '奶茶',   e: 'milk tea',    c: 95  },
  { n: '咖啡',   e: 'coffee',      c: 2   },
  { n: '可乐',   e: 'cola',        c: 43  },
  { n: '果汁',   e: 'juice',       c: 45  },
  // === Mixed 混合 ===
  { n: '炒饭',   e: 'fried rice',  c: 188 },
  { n: '炒面',   e: 'fried noodle',c: 179 },
  { n: '盖饭',   e: 'rice bowl',   c: 160 },
  { n: '便当',   e: 'bento',       c: 180 },
  { n: '披萨',   e: 'pizza',       c: 266 },
  { n: '汉堡',   e: 'hamburger',   c: 295 },
  { n: '炸鸡',   e: 'fried chicken', c: 279 },
  { n: '薯条',   e: 'fries',       c: 298 },
  { n: '沙拉',   e: 'salad',       c: 90  },
  { n: '寿司',   e: 'sushi',       c: 150 },
  { n: '火锅',   e: 'hot pot',     c: 180 },
  { n: '烧烤',   e: 'BBQ',         c: 200 }
];

/* 模糊匹配（中英双语）*/
function matchFood(keyword) {
  if (!keyword) return null;
  const k = keyword.trim().toLowerCase();
  let f = FOOD_DB.find(x => x.n === keyword || x.e === k);
  if (f) return f;
  f = FOOD_DB.find(x => x.n.includes(keyword) || keyword.includes(x.n));
  if (f) return f;
  f = FOOD_DB.find(x => x.e && (x.e.includes(k) || k.includes(x.e)));
  return f || null;
}
/* AI 自动建议 */
function suggestFoods(partial) {
  if (!partial) return [];
  const k = partial.trim().toLowerCase();
  return FOOD_DB.filter(x =>
    x.n.includes(partial) || k.includes(x.n.toLowerCase()) ||
    (x.e && (x.e.includes(k) || k.includes(x.e)))
  ).slice(0, 6);
}
/* 计算热量 */
function calcCalories(foodName, grams) {
  const f = matchFood(foodName);
  if (!f) return null;
  return Math.round(f.c * grams / 100);
}
/* 一顿饭总热量 */
function mealTotalCal(m) {
  if (!m || !m.foods) return 0;
  return m.foods.reduce((s, f) => s + (f.calories || 0), 0);
}
/* 今日总热量 */
function todayTotalCal() {
  return mealTotalCal(meals.breakfast) + mealTotalCal(meals.lunch) + mealTotalCal(meals.dinner);
}
/* 迁移旧数据（boolean → object with foods array）*/
function migrateMeals() {
  if (typeof meals.breakfast === 'boolean') {
    meals = {
      breakfast: { checked: !!meals.breakfast, foods: [] },
      lunch:     { checked: !!meals.lunch,     foods: [] },
      dinner:    { checked: !!meals.dinner,    foods: [] }
    };
    spSetList(K.MEALS, meals);
  } else {
    ['breakfast','lunch','dinner'].forEach(k => {
      if (!meals[k]) meals[k] = { checked: false, foods: [] };
      if (!Array.isArray(meals[k].foods)) meals[k].foods = [];
    });
  }
}

/* ============ 渲染三餐块（新结构）=========== */
function renderMealPlates() {
  const c = document.getElementById('meal-plates');
  if (!c) return;
  const meta = {
    breakfast: { icon: '🍳', t: 'Breakfast', h: 'Start your day right', tc: 'track.breakfast', hc: 'track.bf-hint' },
    lunch:     { icon: '🍱', t: 'Lunch',     h: 'Power through afternoon', tc: 'track.lunch',     hc: 'track.ln-hint' },
    dinner:    { icon: '🍲', t: 'Dinner',    h: 'Light meal before 7pm',   tc: 'track.dinner',    hc: 'track.dn-hint' }
  };
  let h = '';
  ['breakfast','lunch','dinner'].forEach(m => {
    const it = meta[m], md = meals[m] || { foods: [] };
    const total = mealTotalCal(md);
    const foods = md.foods || [];
    const foodsHtml = foods.length ? foods.map((f,i) => `
      <div class="food-item">
        <span class="food-item-name">${f.name}</span>
        <span class="food-item-detail">${f.grams}g</span>
        <span class="food-item-cal">${f.calories} kcal</span>
        <button class="food-item-del" onclick="removeFood('${m}',${i})">×</button>
      </div>`).join('')
      : '<div class="food-item" style="justify-content:center;color:#BBA88A;font-size:12px;background:transparent;">No food yet · tap expand 👇</div>';
    h += `
      <div class="meal-block ${md.checked?'checked':''}" data-meal="${m}">
        <div class="meal-header" onclick="toggleMealExpand('${m}')">
          <div class="meal-icon">${it.icon}</div>
          <div class="meal-info">
            <div class="meal-title" data-i18n="${it.tc}">${it.t}</div>
            <div class="meal-sub" data-i18n="${it.hc}">${it.h}</div>
          </div>
          <div class="meal-cal ${total===0?'zero':''}">${total} kcal</div>
          <div class="meal-expand-btn">▾</div>
        </div>
        <div class="meal-detail">
          <div class="food-list">${foodsHtml}</div>
          <div class="add-food-row">
            <div class="autocomplete">
              <input id="food-key-${m}" class="add-food-input" placeholder="Type food (e.g. rice, egg)" 
                oninput="onFoodInput('${m}')" onfocus="onFoodFocus('${m}')"
                onblur="setTimeout(()=>hideAuto('${m}'),200)">
              <div class="autocomplete-list" id="auto-${m}" style="display:none;"></div>
            </div>
            <input id="food-grams-${m}" class="add-food-input" placeholder="g" type="number" min="1" max="9999"
              style="width:55px;" onkeydown="if(event.key==='Enter')addFood('${m}')">
            <button class="add-food-btn" onclick="addFood('${m}')">AI Add</button>
          </div>
        </div>
      </div>`;
  });
  c.innerHTML = h;
  // Re-apply i18n on new elements
  if (typeof applyI18n === 'function') {
    c.querySelectorAll('[data-i18n]').forEach(el => {
      const k = el.getAttribute('data-i18n');
      if (typeof t === 'function') el.textContent = t(k);
    });
  }
}
function toggleMealExpand(m) {
  const b = document.querySelector(`.meal-block[data-meal="${m}"]`);
  if (b) b.classList.toggle('expanded');
}
function onFoodInput(m) {
  const inp = document.getElementById('food-key-' + m);
  const list = document.getElementById('auto-' + m);
  const v = inp.value.trim();
  if (!v) { list.style.display='none'; return; }
  const sug = suggestFoods(v);
  if (!sug.length) { list.style.display='none'; return; }
  list.innerHTML = sug.map(f =>
    `<div class="autocomplete-item" onmousedown="pickFood('${m}','${f.n}')">
      ${f.n} / ${f.e} <span class="food-cal">${f.c} kcal/100g</span>
    </div>`).join('');
  list.style.display = 'block';
}
function onFoodFocus(m) { onFoodInput(m); }
function hideAuto(m) { const l = document.getElementById('auto-' + m); if(l) l.style.display='none'; }
function pickFood(m, name) {
  document.getElementById('food-key-' + m).value = name;
  hideAuto(m);
  const g = document.getElementById('food-grams-' + m);
  if (g) setTimeout(() => g.focus(), 50);
}

/* AI Add: compute calories + save to localStorage */
async function addFood(m) {
  const name = document.getElementById('food-key-' + m).value.trim();
  const grams = parseInt(document.getElementById('food-grams-' + m).value) || 100;
  if (!name) { alert('Please enter a food name'); return; }

  let match = null;

  // Try API if configured (user can set window.__APINEXUS_KEY__)
  if (window.__APINEXUS_KEY__) {
    try {
      const r = await fetch('https://apinexus.pro/v1/nutrition', {
        method:'POST', headers:{'Content-Type':'application/json','Authorization':'Bearer '+window.__APINEXUS_KEY__},
        body: JSON.stringify({ query: grams + 'g ' + name })
      });
      if (r.ok) {
        const d = await r.json();
        if (d.items && d.items[0]) match = { n: d.items[0].name||name, c: Math.round(d.items[0].calories*100/grams) };
      }
    } catch(e) { /* fallback below */ }
  }

  // Fallback: built-in DB
  if (!match) {
    match = matchFood(name);
    if (!match) {
      const guess = prompt('AI doesn\'t recognize "'+name+'". Enter kcal per 100g:', '150');
      if (!guess) return;
      match = { n: name, c: parseInt(guess)||150 };
    }
  }

  const calories = calcCalories(match.n, grams);
  meals[m].foods.push({ name: match.n, grams: grams, calories: calories, per100g: match.c });
  meals[m].checked = true;
  spSetList(K.MEALS, meals);

  document.getElementById('food-key-' + m).value = '';
  document.getElementById('food-grams-' + m).value = '';
  hideAuto(m);
  renderMealPlates();
  renderCheckin();
  if (typeof renderMePage === 'function') renderMePage();
  showToast('✅ AI added ' + match.n + ' ' + grams + 'g = ' + calories + ' kcal');
}
function removeFood(m, idx) {
  meals[m].foods.splice(idx, 1);
  if (meals[m].foods.length === 0) meals[m].checked = false;
  spSetList(K.MEALS, meals);
  renderMealPlates();
  renderCheckin();
  if (typeof renderMePage === 'function') renderMePage();
}
function showToast(msg) {
  let t = document.getElementById('__toast');
  if (!t) {
    t = document.createElement('div');
    t.id = '__toast';
    Object.assign(t.style, {
      position:'fixed', bottom:'140px', left:'50%', transform:'translateX(-50%)',
      background:'rgba(0,0,0,.85)', color:'#fff', padding:'10px 18px',
      borderRadius:'20px', fontSize:'13px', zIndex:'9999', pointerEvents:'none', transition:'opacity .3s'
    });
    const pf = document.querySelector('.phone-frame');
    (pf||document.body).appendChild(t);
  }
  t.textContent = msg; t.style.opacity = '1';
  setTimeout(() => t.style.opacity = '0', 2000);
}

let sports = [];   // [{ emoji, name }] — 5 项运动""";

html = html.replace(
    'let sports = [];   // [{ emoji, name }] — 5 项运动',
    food_and_funcs,
    1
)

# ============================================
# STEP 4: PATCH toggleMeal (old boolean -> object.checked)
# ============================================
old_toggle = """function toggleMeal(meal) {
  meals[meal] = !meals[meal];
  spSetList(K.MEALS, meals);
  renderCheckin();
}"""
new_toggle = """function toggleMeal(meal) {
  meals[meal].checked = !meals[meal].checked;
  spSetList(K.MEALS, meals);
  renderMealPlates();
  renderCheckin();
}"""
html = html.replace(old_toggle, new_toggle, 1)

# ============================================
# STEP 5: PATCH init — migrateMeals + renderMealPlates + update renderCheckin plate-row loop
# ============================================
html = html.replace(
    'meals   = spGetList(K.MEALS, DEFAULTS.MEALS);',
    'meals   = spGetList(K.MEALS, DEFAULTS.MEALS); migrateMeals();',
    1
)

# After renderCheckin() call on init
html = html.replace(
    '  renderCheckin();\n\n  window.addEventListener',
    '  renderMealPlates();\n  renderCheckin();\n\n  window.addEventListener',
    1
)

# STEP 5b: replace plate-item render in renderCheckin
old_plate_render = """  document.querySelectorAll('#plate-row .plate-item').forEach(el => {
    const m = el.dataset.meal;
    el.classList.toggle('done', !!meals[m]);
  });"""
new_plate_render = """  // meal plates handled by renderMealPlates()"""
html = html.replace(old_plate_render, new_plate_render, 1)

# ============================================
# STEP 6: PATCH Me page — calorie display
# ============================================
# Find the checkin section in Me page and add calorie totals
old_me_checkin = """      <!-- 打卡记录 -->
      <div class="section-title" data-i18n="me.today">📅 Today's Tracker</div>
      <div class="card" id="me-checkin">
        <div style="font-size:13px;color:#6B5430;line-height:1.9;">
          <div>💧 Water: <span id="me-water">0 / 4</span></div>
          <div>🍳 Breakfast: <span id="me-breakfast">Not checked</span></div>
          <div>🍱 Lunch: <span id="me-lunch">Not checked</span></div>
          <div>🍲 Dinner: <span id="me-dinner">Not checked</span></div>
          <div>🧋 Snacks: <span id="me-snack">Not recorded</span></div>
        </div>
      </div>"""
new_me_checkin = """      <!-- 今日总热量 -->
      <div class="section-title">🔥 Today's Calories</div>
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
      </div>"""
html = html.replace(old_me_checkin, new_me_checkin, 1)

# ============================================
# STEP 7: PATCH renderMePage — use mealTotalCal + update totals
# ============================================
# Replace simple boolean checks with calorie-aware display
old_me_meal_render = """  document.getElementById('me-breakfast').textContent = meals.breakfast ? '✅ Done' : 'Not checked';
  document.getElementById('me-lunch').textContent = meals.lunch ? '✅ Done' : 'Not checked';
  document.getElementById('me-dinner').textContent = meals.dinner ? '✅ Done' : 'Not checked';"""
new_me_meal_render = """  const bC = mealTotalCal(meals.breakfast);
  const lC = mealTotalCal(meals.lunch);
  const dC = mealTotalCal(meals.dinner);
  document.getElementById('me-breakfast').textContent = bC > 0 ? '✅ ' + bC + ' kcal' : '—';
  document.getElementById('me-lunch').textContent     = lC > 0 ? '✅ ' + lC + ' kcal' : '—';
  document.getElementById('me-dinner').textContent    = dC > 0 ? '✅ ' + dC + ' kcal' : '—';
  // Update total calorie card
  const tot = bC + lC + dC;
  const te = document.getElementById('me-total-cal');
  if (te) te.textContent = tot;
  const tb = document.getElementById('me-total-b'); if(tb) tb.textContent = bC+'kcal';
  const tl = document.getElementById('me-total-l'); if(tl) tl.textContent = lC+'kcal';
  const td = document.getElementById('me-total-d'); if(td) td.textContent = dC+'kcal';"""
html = html.replace(old_me_meal_render, new_me_meal_render, 1)

# ============================================
# STEP 8: ensure DEFAULTS.MEALS is object structure
# ============================================
old_meals_default = "  MEALS: { breakfast: false, lunch: false, dinner: false }"
new_meals_default = """  MEALS: {
    breakfast: { checked: false, foods: [] },
    lunch:     { checked: false, foods: [] },
    dinner:    { checked: false, foods: [] }
  }"""
html = html.replace(old_meals_default, new_meals_default, 1)

open(fp, 'w', encoding='utf-8').write(html)
print("Done. Size:", len(html))
