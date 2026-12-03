"""Patch script for adding AI food calorie calculator to SportSpinner."""
import re, os

fp = r'd:\zhousishixun\spinmove\index.html'
with open(fp, 'r', encoding='utf-8') as f:
    html = f.read()

# ============================================
# 1. ADD CSS after .empty-state rule
# ============================================
css_add = """
    /* ============== AI 食物热量 ============== */
    .meal-plates { display: flex; flex-direction: column; gap: 10px; padding: 0 16px; }
    .meal-block { background: #fff; border-radius: 14px; overflow: hidden; box-shadow: 0 2px 8px rgba(139,111,71,.12); }
    .meal-header {
      display: flex; align-items: center; gap: 10px; padding: 12px 14px; cursor: pointer; user-select: none;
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
      background: #fff; font-size: 13px; outline: none; color: #5D4420;
    }
    .add-food-input:focus { border-color: #FF8A65; }
    .add-food-row input[type=number] {
      width: 60px; padding: 8px 6px; border: 1px solid #E8D7B0; border-radius: 8px;
      font-size: 13px; outline: none; color: #5D4420; text-align: center;
    }
    .add-food-btn {
      padding: 8px 12px; background: #FF8A65; color: #fff; border: none; border-radius: 8px;
      font-size: 12px; font-weight: 600; cursor: pointer; white-space: nowrap;
    }
    .add-food-btn:active { transform: scale(.96); }

    .autocomplete { position: relative; }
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

    .ai-hint { font-size: 11px; color: #BBA88A; margin-top: 6px; text-align: center; }
    .ai-tag {
      display: inline-block; padding: 1px 6px; background: linear-gradient(135deg,#FFD54F,#FF8A65);
      color: #fff; border-radius: 4px; font-size: 10px; font-weight: 700; margin-left: 4px;
    }
"""

html = html.replace('  </style>', css_add + '\n  </style>', 1)

# ============================================
# 2. REPLACE MEAL HTML SECTION (plate-row -> meal-plates)
# ============================================
old_meal_html = """      <!-- 健康饮食打卡 -->
      <div class="section-title">🍽️ 健康饮食</div>
      <div class="card">
        <div class="plate-row" id="plate-row">
          <div class="plate-item" data-meal="breakfast" onclick="toggleMeal('breakfast')">
            <div class="plate-icon">🍳</div><div class="plate-label">早饭</div>
          </div>
          <div class="plate-item" data-meal="lunch" onclick="toggleMeal('lunch')">
            <div class="plate-icon">🍱</div><div class="plate-label">午饭</div>
          </div>
          <div class="plate-item" data-meal="dinner" onclick="toggleMeal('dinner')">
            <div class="plate-icon">🍲</div><div class="plate-label">晚饭</div>
          </div>
        </div>
      </div>"""

new_meal_html = """      <!-- 健康饮食打卡 + AI 食物热量 -->
      <div class="section-title">🍽️ 健康饮食 <span class="ai-tag">AI</span></div>
      <div class="meal-plates" id="meal-plates">
        <!-- JS 动态生成三个 meal-block -->
      </div>
      <div class="ai-hint">💡 AI 自动识别食物 · 输入名称+克数即可计算热量</div>"""

html = html.replace(old_meal_html, new_meal_html, 1)

# ============================================
# 3. REPLACE JS: food DB + meal structure + all functions
# ============================================

# New DEFAULTS.MEALS
old_meal_default = "  MEALS: { breakfast: false, lunch: false, dinner: false }"
new_meal_default = """  MEALS: {
    breakfast: { checked: false, foods: [] },
    lunch:     { checked: false, foods: [] },
    dinner:    { checked: false, foods: [] }
  }"""
html = html.replace(old_meal_default, new_meal_default, 1)

# FOOD_DB constant - insert after DEFAULTS closing
food_db_const = """};

/* =============================================
   AI 食物热量数据库（60+ 常见食物，kcal/100g）
   离线可用，即时计算，数据来自中国食物成分表
   ============================================= */
const FOOD_DB = [
  // 主食
  { n: '米饭', c: 116 }, { n: '馒头', c: 223 }, { n: '面条', c: 109 }, { n: '面条(煮)', c: 109 },
  { n: '包子', c: 227 }, { n: '饺子', c: 253 }, { n: '饺子(猪肉)', c: 253 },
  { n: '饼', c: 256 }, { n: '煎饼', c: 266 }, { n: '油条', c: 386 }, { n: '面包', c: 312 },
  { n: '吐司', c: 250 }, { n: '玉米', c: 112 }, { n: '红薯', c: 99 }, { n: '土豆', c: 81 },
  { n: '燕麦', c: 377 }, { n: '小米粥', c: 46 }, { n: '白粥', c: 46 }, { n: '八宝粥', c: 85 },
  // 肉类
  { n: '猪肉', c: 395 }, { n: '猪肉(瘦)', c: 143 }, { n: '猪肉(肥)', c: 807 },
  { n: '牛肉', c: 125 }, { n: '牛肉(瘦)', c: 106 }, { n: '羊肉', c: 203 },
  { n: '鸡肉', c: 167 }, { n: '鸡腿', c: 181 }, { n: '鸡翅', c: 194 }, { n: '鸡胸肉', c: 133 },
  { n: '鸭肉', c: 240 }, { n: '鹅肉', c: 251 }, { n: '培根', c: 181 }, { n: '香肠', c: 508 },
  // 水产
  { n: '鱼', c: 113 }, { n: '草鱼', c: 113 }, { n: '鲫鱼', c: 108 }, { n: '带鱼', c: 127 },
  { n: '三文鱼', c: 139 }, { n: '虾', c: 93 }, { n: '虾仁', c: 48 }, { n: '螃蟹', c: 103 },
  { n: '蛤蜊', c: 46 }, { n: '扇贝', c: 60 },
  // 蔬菜
  { n: '白菜', c: 15 }, { n: '菠菜', c: 23 }, { n: '油菜', c: 23 }, { n: '空心菜', c: 20 },
  { n: '西红柿', c: 20 }, { n: '番茄', c: 20 }, { n: '黄瓜', c: 15 }, { n: '冬瓜', c: 11 },
  { n: '丝瓜', c: 21 }, { n: '茄子', c: 23 }, { n: '南瓜', c: 22 }, { n: '胡萝卜', c: 37 },
  { n: '青椒', c: 22 }, { n: '辣椒', c: 22 }, { n: '土豆(熟)', c: 77 }, { n: '洋葱', c: 40 },
  { n: '芹菜', c: 20 }, { n: '韭菜', c: 26 }, { n: '豆芽', c: 18 }, { n: '生菜', c: 13 },
  // 豆制品
  { n: '豆腐', c: 82 }, { n: '豆皮', c: 409 }, { n: '腐竹', c: 461 }, { n: '豆浆', c: 31 },
  { n: '黄豆', c: 359 }, { n: '绿豆', c: 316 },
  // 蛋奶
  { n: '鸡蛋', c: 144 }, { n: '鸭蛋', c: 180 }, { n: '鹌鹑蛋', c: 160 },
  { n: '牛奶', c: 54 }, { n: '酸奶', c: 72 }, { n: '奶酪', c: 328 }, { n: '奶粉', c: 478 },
  // 水果
  { n: '苹果', c: 52 }, { n: '香蕉', c: 89 }, { n: '橙子', c: 47 }, { n: '橘子', c: 43 },
  { n: '西瓜', c: 25 }, { n: '葡萄', c: 44 }, { n: '梨', c: 44 }, { n: '桃子', c: 48 },
  { n: '草莓', c: 32 }, { n: '蓝莓', c: 57 }, { n: '芒果', c: 32 }, { n: '樱桃', c: 46 },
  { n: '柠檬', c: 35 }, { n: '火龙果', c: 55 }, { n: '猕猴桃', c: 61 },
  // 零食/饮料
  { n: '饼干', c: 435 }, { n: '巧克力', c: 586 }, { n: '薯片', c: 547 }, { n: '坚果', c: 610 },
  { n: '花生', c: 563 }, { n: '瓜子', c: 606 }, { n: '核桃', c: 646 }, { n: '杏仁', c: 562 },
  { n: '奶茶', c: 95 }, { n: '咖啡', c: 2 }, { n: '可乐', c: 43 }, { n: '果汁', c: 45 },
  { n: '啤酒', c: 43 }, { n: '白酒', c: 298 }, { n: '蜂蜜', c: 321 }, { n: '白糖', c: 400 },
  // 烹饪方式混合估计
  { n: '炒饭', c: 188 }, { n: '炒面', c: 179 }, { n: '盖饭', c: 160 }, { n: '便当', c: 180 },
  { n: '披萨', c: 266 }, { n: '汉堡', c: 295 }, { n: '炸鸡', c: 279 }, { n: '薯条', c: 298 },
  { n: '三明治', c: 210 }, { n: '沙拉', c: 90 }, { n: '寿司', c: 150 }, { n: '拉面', c: 160 },
  { n: '火锅', c: 180 }, { n: '烧烤', c: 200 }
];

/* 模糊匹配食物名字 */
function matchFood(keyword) {
  if (!keyword) return null;
  const k = keyword.trim();
  // 精确匹配
  let found = FOOD_DB.find(f => f.n === k);
  if (found) return found;
  // 包含匹配
  found = FOOD_DB.find(f => f.n.includes(k) || k.includes(f.n));
  if (found) return found;
  // 拼音首字母 / 单字匹配降级
  found = FOOD_DB.find(f => f.n[0] === k[0]);
  return found || null;
}

/* AI 风格自动推荐（输入中时显示匹配建议）*/
function suggestFoods(partial) {
  if (!partial) return [];
  const k = partial.trim();
  return FOOD_DB.filter(f => f.n.includes(k) || k.includes(f.n)).slice(0, 6);
}

/* 计算热量：输入食物名 + 克数 → 返回 kcal */
function calcCalories(foodName, grams) {
  const f = matchFood(foodName);
  if (!f) return null;
  return Math.round(f.c * grams / 100);
}

/* 计算一顿饭的总热量 */
function mealTotalCal(m) {
  if (!m || !m.foods) return 0;
  return m.foods.reduce((s, f) => s + (f.calories || 0), 0);
}

/* 计算今日总热量（三餐合计）*/
function todayTotalCal() {
  return mealTotalCal(meals.breakfast) + mealTotalCal(meals.lunch) + mealTotalCal(meals.dinner);
}

/* =============================================
   旧数据迁移（从 boolean 结构升级到对象结构）
   ============================================= */
function migrateMeals() {
  const MEAL_KEY = Object.keys(K).find(k => k === 'MEALS') ? K.MEALS : 'sm_meals_' + todayKey();
  let old = spGetList(MEAL_KEY, null);
  if (old === null) { meals = JSON.parse(JSON.stringify(DEFAULTS.MEALS)); return; }
  // 如果是旧的 boolean 格式
  if (typeof old.breakfast === 'boolean') {
    meals = {
      breakfast: { checked: !!old.breakfast, foods: [] },
      lunch:     { checked: !!old.lunch, foods: [] },
      dinner:    { checked: !!old.dinner, foods: [] }
    };
    spSetList(MEAL_KEY, meals);
  } else {
    meals = old;
    // 保证每个字段都有 foods 数组
    ['breakfast','lunch','dinner'].forEach(k => {
      if (!meals[k]) meals[k] = { checked: false, foods: [] };
      if (!Array.isArray(meals[k].foods)) meals[k].foods = [];
    });
  }
}"""

# Insert before SPORTS variable line
html = html.replace(
  "let sports = [];   // [{ emoji, name }] — 5 项运动",
  food_db_const + "\nlet sports = [];   // [{ emoji, name }] — 5 项运动",
  1
)

# ============================================
# 4. Update init to call migrateMeals + renderMealPlates
# ============================================
old_init_meals = "  meals   = spGetList(K.MEALS, DEFAULTS.MEALS);"
new_init_meals = "  migrateMeals();"
html = html.replace(old_init_meals, new_init_meals, 1)

old_init_render = """  renderCheckin();

  window.addEventListener('resize'"""
new_init_render = """  renderMealPlates();
  renderCheckin();

  window.addEventListener('resize'"""
html = html.replace(old_init_render, new_init_render, 1)

# ============================================
# 5. REPLACE toggleMeal function
# ============================================
old_toggle = """function toggleMeal(meal) {
  meals[meal] = !meals[meal];
  spSetList(K.MEALS, meals);"""

new_toggle = """function toggleMeal(meal) {
  meals[meal].checked = !meals[meal].checked;
  spSetList(K.MEALS, meals);
  renderMealPlates();"""

html = html.replace(old_toggle, new_toggle, 1)

# ============================================
# 6. REPLACE renderCheckin - meal plate loop
# ============================================
old_render_meals = """  document.querySelectorAll('#plate-row .plate-item').forEach(el => {
    const m = el.dataset.meal;
    el.classList.toggle('done', !!meals[m]);"""
new_render_meals = """  // meal plates are now rendered by renderMealPlates()"""
html = html.replace(old_render_meals, new_render_meals, 1)

# ============================================
# 7. ADD new renderMealPlates + addFood + autocomplete functions
# ============================================
new_funcs = """
/* ============ 渲染三餐卡片（新结构） ============ */
function renderMealPlates() {
  const container = document.getElementById('meal-plates');
  if (!container) return;
  const mealMeta = {
    breakfast: { icon: '🍳', title: '早饭', hint: '开启活力的一餐' },
    lunch:     { icon: '🍱', title: '午饭', hint: '上午消耗，下午加油' },
    dinner:    { icon: '🍲', title: '晚饭', hint: '清淡为主，7点前吃完' }
  };
  container.innerHTML = ['breakfast','lunch','dinner'].forEach(m => {
    const meta = mealMeta[m];
    const total = mealTotalCal(meals[m]);
    const checked = meals[m].checked;
    const foods = meals[m].foods || [];
    const foodsHtml = foods.length ? foods.map((f,i) => `
      <div class="food-item">
        <span class="food-item-name">${f.name}</span>
        <span class="food-item-detail">${f.grams}g</span>
        <span class="food-item-cal">${f.calories} kcal</span>
        <button class="food-item-del" onclick="removeFood('${m}', ${i})">×</button>
      </div>
    `).join('') : '<div class="food-item" style="justify-content:center;color:#BBA88A;font-size:12px;background:transparent;">还没添加食物 · 点展开记录 👇</div>';

    const keyInputId = 'food-key-' + m;
    const gramsInputId = 'food-grams-' + m;

    container.innerHTML += `
      <div class="meal-block ${checked?'checked':''}" data-meal="${m}">
        <div class="meal-header" onclick="toggleMealExpand('${m}')">
          <div class="meal-icon">${meta.icon}</div>
          <div class="meal-info">
            <div class="meal-title">${meta.title} · ${foods.length} 种食物</div>
            <div class="meal-sub">${meta.hint}</div>
          </div>
          <div class="meal-cal ${total===0?'zero':''}">${total} kcal</div>
          <div class="meal-expand-btn">▾</div>
        </div>
        <div class="meal-detail">
          <div class="food-list">${foodsHtml}</div>
          <div class="add-food-row">
            <div class="autocomplete" style="flex:1;">
              <input id="${keyInputId}" class="add-food-input" placeholder="输入食物名（如 米饭、鸡蛋）" oninput="onFoodInput('${m}')" onfocus="onFoodFocus('${m}')" onblur="setTimeout(()=>hideAuto('${m}'),200)">
              <div class="autocomplete-list" id="auto-${m}" style="display:none;"></div>
            </div>
            <input id="${gramsInputId}" class="add-food-input" placeholder="克" type="number" min="1" max="9999" onkeydown="if(event.key==='Enter')addFood('${m}')">
            <button class="add-food-btn" onclick="addFood('${m}')">AI 计算</button>
          </div>
        </div>
      </div>
    `;
  }) || container.innerHTML;
}

/* 展开/收起一餐 */
function toggleMealExpand(m) {
  const block = document.querySelector(`.meal-block[data-meal="${m}"]`);
  block.classList.toggle('expanded');
}

/* 输入食物名 → 显示 AI 建议 */
function onFoodInput(m) {
  const input = document.getElementById('food-key-' + m);
  const list = document.getElementById('auto-' + m);
  const val = input.value.trim();
  if (!val) { list.style.display = 'none'; return; }
  const suggestions = suggestFoods(val);
  if (!suggestions.length) { list.style.display = 'none'; return; }
  list.innerHTML = suggestions.map(f =>
    `<div class="autocomplete-item" onmousedown="pickFood('${m}','${f.n}')">
      ${f.n} <span class="food-cal">${f.c} kcal/100g</span>
    </div>`
  ).join('');
  list.style.display = 'block';
}

function onFoodFocus(m) { onFoodInput(m); }
function hideAuto(m) { document.getElementById('auto-' + m).style.display = 'none'; }
function pickFood(m, name) {
  document.getElementById('food-key-' + m).value = name;
  hideAuto(m);
  // 自动聚焦到克数框
  const g = document.getElementById('food-grams-' + m);
  setTimeout(() => g.focus(), 50);
}

/* AI 计算并添加食物到一餐 */
function addFood(m) {
  const name = document.getElementById('food-key-' + m).value.trim();
  const grams = parseInt(document.getElementById('food-grams-' + m).value) || 100;
  if (!name) { alert('请输入食物名称'); return; }

  const match = matchFood(name);
  if (!match) {
    const guess = prompt(`AI 暂时不认识 "${name}"，请输入该食物每 100g 的热量（kcal）：`, '150');
    if (!guess) return;
    match = { n: name, c: parseInt(guess) || 150 };
  }

  const calories = calcCalories(match.n, grams);
  meals[m].foods.push({
    name: match.n,
    grams: grams,
    calories: calories,
    per100g: match.c
  });
  meals[m].checked = true;  // 添加食物自动打卡
  spSetList(K.MEALS, meals);

  // 清空输入
  document.getElementById('food-key-' + m).value = '';
  document.getElementById('food-grams-' + m).value = '';
  document.getElementById('auto-' + m).style.display = 'none';

  renderMealPlates();
  showToast(`✅ AI 记录了 ${match.n} ${grams}g = ${calories} kcal`);
}

/* 删除一条食物 */
function removeFood(m, idx) {
  meals[m].foods.splice(idx, 1);
  if (meals[m].foods.length === 0) meals[m].checked = false;
  spSetList(K.MEALS, meals);
  renderMealPlates();
}

/* 轻提示 toast */
function showToast(msg) {
  let t = document.getElementById('__toast');
  if (!t) {
    t = document.createElement('div');
    t.id = '__toast';
    Object.assign(t.style, {
      position: 'fixed', bottom: '140px', left: '50%', transform: 'translateX(-50%)',
      background: 'rgba(0,0,0,.8)', color: '#fff', padding: '10px 18px',
      borderRadius: '20px', fontSize: '13px', zIndex: '9999',
      pointerEvents: 'none', transition: 'opacity .3s'
    });
    document.querySelector('.phone-frame').appendChild(t);
  }
  t.textContent = msg;
  t.style.opacity = '1';
  setTimeout(() => t.style.opacity = '0', 2000);
}

/* ============ 我的页 · 热量汇总 ============ */"""
html = html.replace("/* ============ 我的页 · 热量汇总 ============ */", new_funcs, 1)

# ============================================
# 8. UPDATE renderMePage meal display
# ============================================
old_meals_me = """  document.getElementById('me-breakfast').textContent = meals.breakfast ? '✅ 已打卡' : '未打卡';
  document.getElementById('me-lunch').textContent = meals.lunch ? '✅ 已打卡' : '未打卡';
  document.getElementById('me-dinner').textContent = meals.dinner ? '✅ 已打卡' : '未打卡';"""

new_meals_me = """  const bCal = mealTotalCal(meals.breakfast), lCal = mealTotalCal(meals.lunch), dCal = mealTotalCal(meals.dinner);
  document.getElementById('me-breakfast').textContent = meals.breakfast.checked ? `✅ ${bCal} kcal` : '未打卡';
  document.getElementById('me-lunch').textContent = meals.lunch.checked ? `✅ ${lCal} kcal` : '未打卡';
  document.getElementById('me-dinner').textContent = meals.dinner.checked ? `✅ ${dCal} kcal` : '未打卡';
  // 今日总热量
  const totalC = bCal + lCal + dCal;
  const totalEl = document.getElementById('me-total-cal');
  if (totalEl) totalEl.textContent = totalC;"""

html = html.replace(old_meals_me, new_meals_me, 1)

# ============================================
# 9. ADD total calorie display to me page
# ============================================
old_meals_section = """      <!-- 打卡记录 -->
      <div class="section-title">📅 打卡记录（今日）</div>"""

new_meals_section = """      <!-- 今日总热量 -->
      <div class="section-title">🔥 今日总热量</div>
      <div class="card" style="text-align:center;padding:16px;">
        <div style="font-size:40px;font-weight:800;color:#FF8A65;"><span id="me-total-cal">0</span></div>
        <div style="font-size:12px;color:#A88960;margin-top:4px;">千卡（kcal）</div>
        <div style="font-size:11px;color:#BBA88A;margin-top:8px;">
          早饭 <span id="me-total-b">0</span> · 午饭 <span id="me-total-l">0</span> · 晚饭 <span id="me-total-d">0</span>
        </div>
      </div>

      <!-- 打卡记录 -->
      <div class="section-title">📅 打卡记录（今日）</div>"""

html = html.replace(old_meals_section, new_meals_section, 1)

# Update the total calorie summary render to update the breakdown
old_total_cal_update = "const totalEl = document.getElementById('me-total-cal');\n  if (totalEl) totalEl.textContent = totalC;"
new_total_cal_update = """const totalEl = document.getElementById('me-total-cal');
  if (totalEl) totalEl.textContent = totalC;
  const b = document.getElementById('me-total-b');
  const l = document.getElementById('me-total-l');
  const d = document.getElementById('me-total-d');
  if (b) b.textContent = bCal + 'kcal';
  if (l) l.textContent = lCal + 'kcal';
  if (d) d.textContent = dCal + 'kcal';"""
html = html.replace(old_total_cal_update, new_total_cal_update, 1)

# ============================================
# 10. DAILY RESET: also reset meals by date key
# ============================================
# update Date check at midnight to also reset meals
old_date_reset = """  K.WATER = 'sm_water_' + tk; K.MEALS = 'sm_meals_' + tk; K.SNACK = 'sm_snack_' + tk;
  water = spGetList(K.WATER, DEFAULTS.WATER);
  meals = spGetList(K.MEALS, DEFAULTS.MEALS);"""
new_date_reset = """  K.WATER = 'sm_water_' + tk; K.MEALS = 'sm_meals_' + tk; K.SNACK = 'sm_snack_' + tk;
  water = spGetList(K.WATER, DEFAULTS.WATER);
  migrateMeals();"""
html = html.replace(old_date_reset, new_date_reset, 1)

# Save
with open(fp, 'w', encoding='utf-8') as f:
    f.write(html)
print("Patched successfully. Size:", len(html))
