
/* =============================================
   STORAGE  —— shared_preferences 对应 localStorage
   ============================================= */
const K = {
  COUNT:    'sm_count',
  HISTORY:  'sm_history',
  REWARDS:  'sm_rewards',
  SPORTS:   'sm_sports',    // 5 项运动（emoji + name）
  // 打卡数据（用日期做 key，支持多日Total ）
  WATER:   'sm_water_' + todayKey(),
  MEALS:   'sm_meals_' + todayKey(),
  SNACK:   'sm_snack_' + todayKey()
};

const DEFAULTS = {
  SPORTS: [
    { emoji: '🏃', name: 'Run' },
    { emoji: '🏸', name: 'Badminton' },
    { emoji: '🏓', name: 'Ping Pong' },
    { emoji: '💃', name: 'Dance' },
    { emoji: '🏊', name: 'Swim' }
  ],
  REWARDS: [
    { emoji: '❤️', label: 'Love' },
    { emoji: '⭐', label: 'Star' },
    { emoji: '🎆', label: 'Fireworks' },
    { emoji: '🍰', label: 'Cake' },
    { emoji: '🎮', label: 'Game' }
  ],
  WATER: [0, 0, 0, 0],
  MEALS: {
    breakfast: { checked: false, foods: [] },
    lunch:     { checked: false, foods: [] },
    dinner:    { checked: false, foods: [] }
  }
};

function todayKey() {
  const d = new Date();
  return d.getFullYear() + '_' + String(d.getMonth()+1).padStart(2,'0') + '_' + String(d.getDate()).padStart(2,'0');
}

// localStorage 读写（对应 sp.setInt / sp.getStringList / sp.setBool）
function spSetInt(key, v)   { localStorage.setItem(key, String(v)); }
function spGetInt(key, d=0) { const v = localStorage.getItem(key); return v===null ? d : parseInt(v); }
function spSetList(key, l)  { localStorage.setItem(key, JSON.stringify(l)); }
function spGetList(key, d=[]) { try { const v = localStorage.getItem(key); return v===null ? d : JSON.parse(v); } catch(e) { return d; } }

/* =============================================
   业务数据
   ============================================= */
// SPORTS 现在是可变变量（可在"我的"页编辑）

/* ============ i18n: English / Chinese / Urdu ============ */
const I18N = {
  en: {
    'app.title': 'SportSpinner · Habit Tracker',
    'app.wheel-record': '🏃 Sport Spinner',
    'app.wheel-goal': 'Goal: 5 spins today',
    'app.wheel-tap': 'Tap the wheel above to start',
    'app.wheel-empty': 'No records yet today',
    'app.nav.home': '🏠 Home',
    'app.nav.track': '✅ Track',
    'app.nav.box': '🎁 Rewards',
    'app.nav.me': '👤 Me',
    'app.dialog.yougot': 'You got: ',
    'app.dialog.yes': 'Yes — count it',
    'app.dialog.no': 'No — spin again',
    'app.dialog.nice': 'Nice! Completed ',
    'app.dialog.nice2': ' times! 🎉',
    'app.dialog.keepup': 'Keep it up 💪',
    'app.dialog.ok': 'OK, spinning again...',
    'track.title': '✅ Daily Tracker',
    'track.progress': "Today's Progress",
    'track.water': '💧 Drink Water',
    'track.water-hint': 'Tap cups to mark',
    'track.meals': '🍽️ Meals',
    'track.snacks': '🧋 Snacks / Drinks',
    'track.snacks-hint1': 'Tap 1x = Healthy ✅',
    'track.snacks-hint2': 'Tap 2x = Indulge ⚠️',
    'track.snacks-hint3': 'Tap 3x = Clear',
    'track.snacks-healthy': 'Healthy day — no snacks!',
    'track.snacks-indulge': 'Had snacks or drinks today',
    'track.snacks-null': 'Not recorded · tap to switch',
    'track.breakfast': 'Breakfast',
    'track.lunch': 'Lunch',
    'track.dinner': 'Dinner',
    'track.bf-hint': 'Start your day right',
    'track.ln-hint': 'Power through the afternoon',
    'track.dn-hint': 'Light meal before 7pm',
    'track.no-food': 'No food yet',
    'track.expand': 'Tap to expand 👇',
    'track.food-ph': 'Type food (e.g. rice, egg)',
    'track.grams': 'g',
    'track.ai-add': 'AI Add',
    'track.ai-title': 'AI calorie calculator',
    'box.title': '🎁 Reward Box',
    'box.subtitle': 'You did 5 spins! Tap a reward ✨',
    'box.awesome': 'AWESOME!',
    'me.title': '👤 Me',
    'me.profile': '🔥 Sport Spinner',
    'me.total': 'Total ',
    'me.days': ' days',
    'me.edit-sports': '🏃 Edit Sports',
    'me.edit-rewards': '✏️ Edit Rewards',
    'me.history': '📋 Daily Activity',
    'me.today': "📅 Today's Tracker",
    'me.calories': "🔥 Today's Calories",
    'me.kcal': ' kcal',
    'me.water': '💧 Water:',
    'me.breakfast': '🍳 Breakfast:',
    'me.lunch': '🍱 Lunch:',
    'me.dinner': '🍲 Dinner:',
    'me.snacks': '🧋 Snacks:',
    'me.not-checked': 'Not checked',
    'me.done': '✅ Done',
    'me.healthy': '✅ Healthy',
    'me.indulged': '⚠️ Indulged',
    'me.not-recorded': 'Not recorded',
    'me.save-sports': 'Save Sports',
    'me.save-rewards': 'Save Rewards',
    'me.no-history': 'No records yet · go spin!',
    'me.summary': "📅 Today's Summary",
    'me.lang': '🌐 Language',
    'me.lang-en': 'English',
    'me.lang-zh': '中文',
    'me.lang-ur': 'اردو (Pakistan)',
    'toast.added': '✅ AI added ',
    'toast.unknown': "AI doesn't recognize \"",
    'toast.enter-kcal': '" — enter kcal/100g:',
    'toast.enter-name': 'Please enter a food name',
    'toast.saved': '✅ Saved',
    'sport.run': 'Run',
    'sport.badminton': 'Badminton',
    'sport.pingpong': 'Ping Pong',
    'sport.dance': 'Dance',
    'sport.swim': 'Swim',
    'reward.love': 'Love',
    'reward.star': 'Star',
    'reward.fireworks': 'Fireworks',
    'reward.cake': 'Cake',
    'reward.game': 'Game',
  },
  zh: {
    'app.title': '运动转盘 · 习惯养成',
    'app.wheel-record': '🏃 运动转盘',
    'app.wheel-goal': '今日目标：5 次运动',
    'app.wheel-tap': '点上面转盘开始吧',
    'app.wheel-empty': '今天还没记录哦～',
    'app.nav.home': '🏠 首页',
    'app.nav.track': '✅ 打卡',
    'app.nav.box': '🎁 盒子',
    'app.nav.me': '👤 我的',
    'app.dialog.yougot': '你选中了：',
    'app.dialog.yes': 'Yes — 确认',
    'app.dialog.no': 'No — 再转一次',
    'app.dialog.nice': '不错！已经完成 ',
    'app.dialog.nice2': ' 次啦！🎉',
    'app.dialog.keepup': '继续加油 💪',
    'app.dialog.ok': '好的，再转一次吧',
    'track.title': '✅ 每日打卡',
    'track.progress': '今日完成度',
    'track.water': '💧 喝水打卡',
    'track.water-hint': '点杯子打卡',
    'track.meals': '🍽️ 健康饮食',
    'track.snacks': '🧋 零食/奶茶',
    'track.snacks-hint1': '点一次 = 健康 ✅',
    'track.snacks-hint2': '再点 = 破戒 ⚠️',
    'track.snacks-hint3': '再点 = 未记录',
    'track.snacks-healthy': '今天很健康！',
    'track.snacks-indulge': '今天吃了零食',
    'track.snacks-null': '未记录 · 点击切换',
    'track.breakfast': '早饭',
    'track.lunch': '午饭',
    'track.dinner': '晚饭',
    'track.bf-hint': '开启活力的一餐',
    'track.ln-hint': '上午消耗，下午加油',
    'track.dn-hint': '清淡为主，7点前吃完',
    'track.no-food': '还没添加食物',
    'track.expand': '点展开记录 👇',
    'track.food-ph': '输入食物名（如 米饭、鸡蛋）',
    'track.grams': '克',
    'track.ai-add': 'AI 计算',
    'track.ai-title': 'AI 食物热量计算',
    'box.title': '🎁 惊喜盒子',
    'box.subtitle': '完成 5 次运动！点一个奖励 ✨',
    'box.awesome': '太棒了！',
    'me.title': '👤 我的',
    'me.profile': '🔥 运动打卡达人',
    'me.total': '累计 ',
    'me.days': ' 天',
    'me.edit-sports': '🏃 修改运动项目',
    'me.edit-rewards': '✏️ 修改惊喜盒子',
    'me.history': '📋 每日运动记录',
    'me.today': '📅 今日打卡',
    'me.calories': '🔥 今日总热量',
    'me.kcal': ' 千卡',
    'me.water': '💧 喝水：',
    'me.breakfast': '🍳 早饭：',
    'me.lunch': '🍱 午饭：',
    'me.dinner': '🍲 晚饭：',
    'me.snacks': '🧋 零食：',
    'me.not-checked': '未打卡',
    'me.done': '✅ 已打卡',
    'me.healthy': '✅ 健康',
    'me.indulged': '⚠️ 破戒',
    'me.not-recorded': '未记录',
    'me.save-sports': '保存运动项目',
    'me.save-rewards': '保存奖励内容',
    'me.no-history': '还没有记录 · 去转盘',
    'me.summary': '📅 今日打卡摘要',
    'me.lang': '🌐 语言',
    'me.lang-en': 'English',
    'me.lang-zh': '中文',
    'me.lang-ur': 'اردو (پاکستان)',
    'toast.added': '✅ AI 记录 ',
    'toast.unknown': 'AI 暂时不认识 "',
    'toast.enter-kcal': '" — 请输入每 100g 热量(kcal)：',
    'toast.enter-name': '请输入食物名称',
    'toast.saved': '✅ 已保存',
    'sport.run': '跑步',
    'sport.badminton': '羽毛球',
    'sport.pingpong': '乒乓球',
    'sport.dance': '跳舞',
    'sport.swim': '游泳',
    'reward.love': '爱心',
    'reward.star': '星星',
    'reward.fireworks': '烟花',
    'reward.cake': '蛋糕',
    'reward.game': '游戏',
  },
  ur: {
    'app.title': 'سپورٹ اسپنر · عادت ٹریکر',
    'app.wheel-record': '🏃 سپورٹ اسپنر',
    'app.wheel-goal': 'آج کا ہدف: 5 اسپن',
    'app.wheel-tap': 'شروع کرنے کے لیے پہیے پر ٹیپ کریں',
    'app.wheel-empty': 'آج ابھی کوئی ریکارڈ نہیں',
    'app.nav.home': '🏠 ہوم',
    'app.nav.track': '✅ ٹریک',
    'app.nav.box': '🎁 انعام',
    'app.nav.me': '👤 میرا',
    'app.dialog.yougot': 'آپ کو ملا:',
    'app.dialog.yes': 'ہاں — گنتی کریں',
    'app.dialog.no': 'نہیں — دوبارہ اسپن کریں',
    'app.dialog.nice': 'بہت اچھا! مکمل ',
    'app.dialog.nice2': ' بار! 🎉',
    'app.dialog.keepup': 'جاری رکھیں 💪',
    'app.dialog.ok': 'ٹھیک ہے، دوبارہ اسپن کر رہا ہوں',
    'track.title': '✅ روزانہ ٹریکر',
    'track.progress': 'آج کی پیشرفت',
    'track.water': '💧 پانی پیئیں',
    'track.water-hint': 'نشان زد کرنے کے لیے کپ ٹیپ کریں',
    'track.meals': '🍽️ کھانا',
    'track.snacks': '🧋 ناشتے اور مشروبات',
    'track.snacks-hint1': '1 بار ٹیپ = صحت مند ✅',
    'track.snacks-hint2': '2 بار ٹیپ = لطف اٹھایا ⚠️',
    'track.snacks-hint3': '3 بار ٹیپ = صاف',
    'track.snacks-healthy': 'صحت مند دن — کوئی ناشتا نہیں!',
    'track.snacks-indulge': 'ناشتا یا مشروب پیا',
    'track.snacks-null': 'ریکارڈ نہیں — سوئچ کرنے کے لیے ٹیپ کریں',
    'track.breakfast': 'ناشتا',
    'track.lunch': 'دوپہر کا کھانا',
    'track.dinner': 'رات کا کھانا',
    'track.bf-hint': 'اپنے دن کو صحیح شروع کریں',
    'track.ln-hint': 'دوپہر تک پاور',
    'track.dn-hint': 'ہلکا کھانا شام 7 بجے سے پہلے',
    'track.no-food': 'ابھی کوئی کھانا نہیں',
    'track.expand': 'پھیلانے کے لیے ٹیپ کریں 👇',
    'track.food-ph': 'کھانا ٹائپ کریں (مثلاً چاول، انڈا)',
    'track.grams': 'گرام',
    'track.ai-add': 'AI شامل کریں',
    'track.ai-title': 'AI کیلوری کیلکولیٹر',
    'box.title': '🎁 انعام خانہ',
    'box.subtitle': 'آپ نے 5 اسپن کیے! ایک انعام منتخب کریں ✨',
    'box.awesome': 'زبردست!',
    'me.title': '👤 میرا',
    'me.profile': '🔥 سپورٹ اسپنر',
    'me.total': 'کل ',
    'me.days': ' دن',
    'me.edit-sports': '🏃 کھیلوں میں ترمیم کریں',
    'me.edit-rewards': '✏️ انعامات میں ترمیم کریں',
    'me.history': '📋 روزانہ کی سرگرمی',
    'me.today': '📅 آج کا ٹریکر',
    'me.calories': '🔥 آج کی کیلوریز',
    'me.kcal': ' کیلوری',
    'me.water': '💧 پانی:',
    'me.breakfast': '🍳 ناشتا:',
    'me.lunch': '🍱 دوپہر:',
    'me.dinner': '🍲 رات:',
    'me.snacks': '🧋 ناشتے:',
    'me.not-checked': 'چیک نہیں کیا',
    'me.done': '✅ ہو گیا',
    'me.healthy': '✅ صحت مند',
    'me.indulged': '⚠️ لطف اٹھایا',
    'me.not-recorded': 'ریکارڈ نہیں',
    'me.save-sports': 'کھیل محفوظ کریں',
    'me.save-rewards': 'انعامات محفوظ کریں',
    'me.no-history': 'ابھی کوئی ریکارڈ نہیں — اسپن کریں!',
    'me.summary': '📅 آج کا خلاصہ',
    'me.lang': '🌐 زبان',
    'me.lang-en': 'English',
    'me.lang-zh': '中文',
    'me.lang-ur': 'اردو (پاکستان)',
    'toast.added': '✅ AI نے شامل کیا ',
    'toast.unknown': 'AI نہیں پہچانتا "',
    'toast.enter-kcal': '" — 100 گرام کیلوری درج کریں:',
    'toast.enter-name': 'براہ کرم کھانے کا نام درج کریں',
    'toast.saved': '✅ محفوظ ہو گیا',
    'sport.run': 'دوڑنا',
    'sport.badminton': 'بیڈمنٹن',
    'sport.pingpong': 'پنگ پونگ',
    'sport.dance': 'رقص',
    'sport.swim': 'تیراکی',
    'reward.love': 'محبت',
    'reward.star': 'ستارہ',
    'reward.fireworks': 'آتش بازی',
    'reward.cake': 'کیک',
    'reward.game': 'کھیل',
  }
};

/* Runtime language switcher */
let CURRENT_LANG = localStorage.getItem('sm_lang') || 'en';
function t(key) { return (I18N[CURRENT_LANG] && I18N[CURRENT_LANG][key]) || I18N.en[key] || key; }
function applyI18n() {
  document.documentElement.lang = CURRENT_LANG === 'ur' ? 'ur-PK' : (CURRENT_LANG === 'zh' ? 'zh-CN' : 'en');
  document.documentElement.dir = CURRENT_LANG === 'ur' ? 'rtl' : 'ltr';
  document.title = t('app.title');
  document.querySelectorAll('[data-i18n]').forEach(el => {
    const k = el.getAttribute('data-i18n');
    el.textContent = t(k);
  });
  // Call re-render functions if they exist
  if (typeof renderWheelLabels === 'function') renderWheelLabels();
  if (typeof updateCounter === 'function') updateCounter();
  if (typeof renderCheckin === 'function') renderCheckin();
  if (typeof renderRewards === 'function') renderRewards();
  if (typeof renderMePage === 'function') renderMePage();
  renderHistoryCalendar();
  renderHomeHistory();  // Ensure home history shows today's records
  if (typeof renderMealPlates === 'function') renderMealPlates();
}
function setLang(lang) { CURRENT_LANG = lang; localStorage.setItem('sm_lang', lang); applyI18n(); }

// Urdu font loading
if (CURRENT_LANG === 'ur') {
  const l = document.createElement('link');
  l.rel = 'stylesheet';
  l.href = 'https://fonts.googleapis.com/css2?family=Noto+Nastaliq+Urdu:wght@400;700&display=swap';
  document.head.appendChild(l);
}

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
      : '<div class="food-item" style="justify-content:center;color:#BBA88A;font-size:12px;background:transparent;">No food yet · add below 👇</div>';
    h += `
      <div class="meal-block ${md.checked?'checked':''}" data-meal="${m}">
        <div class="meal-header">
          <div class="meal-icon">${it.icon}</div>
          <div class="meal-info">
            <div class="meal-title" data-i18n="${it.tc}">${it.t}</div>
            <div class="meal-sub" data-i18n="${it.hc}">${it.h}</div>
          </div>
          <div class="meal-cal ${total===0?'zero':''}">${total} kcal</div>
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
      const guess = prompt("AI doesn't recognize \""+name+"\". Enter kcal per 100g:", '150');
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
  saveDailySnapshot();
  showToast('✅ AI added ' + match.n + ' ' + grams + 'g = ' + calories + ' kcal');
}
function removeFood(m, idx) {
  meals[m].foods.splice(idx, 1);
  if (meals[m].foods.length === 0) meals[m].checked = false;
  spSetList(K.MEALS, meals);
  renderMealPlates();
  renderCheckin();
  if (typeof renderMePage === 'function') renderMePage();
  saveDailySnapshot();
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


/* =============================================
   📜 DAILY SNAPSHOT — one record per day, forever
   ============================================= */
/* =============================================
   HISTORY MODULE — rewritten clean
   Storage: { idx, emoji, name, time, date }
   Display: uses sports[idx] for current language, falls back to snapshot
   ============================================= */

function saveDailySnapshot() {
  const tk = todayKey();
  const snap = {
    date: tk,
    water: [...water],
    meals: JSON.parse(JSON.stringify(meals)),
    snack: snack,
    calTotal: mealTotalCal(meals.breakfast) + mealTotalCal(meals.lunch) + mealTotalCal(meals.dinner),
    sportRecords: (history||[]).filter(h => h.date === tk),
    savedAt: new Date().toISOString()
  };
  localStorage.setItem(K.SNAP + tk, JSON.stringify(snap));
}

// Get display name for a history record — respects current language
function histDisplayName(h) {
  const cur = sports[h.idx];
  if (cur) return cur.name;  // 当前语言的翻译
  return h.name || '?';
}
function histDisplayEmoji(h) {
  const cur = sports[h.idx];
  if (cur) return cur.emoji;
  return h.emoji || '🏃';
}

function renderHomeHistory() {
  const el = document.getElementById('home-history');
  if (!el) return;
  const tk = todayKey();
  const todayHist = (history || []).filter(h => h.date === tk);
  if (!todayHist.length) {
    el.innerHTML = '<div style="text-align:center;color:#BBA88A;font-size:12px;padding:8px;">No records yet today · tap wheel ✨</div>';
    return;
  }
  el.innerHTML = todayHist.slice(0, 5).map(h =>
    `<div style="display:flex;justify-content:space-between;padding:5px 6px;font-size:14px;font-weight:700;color:#5D4420;">
      <span>${histDisplayEmoji(h)} ${histDisplayName(h)}</span>
      <span style="color:#8B6F47;font-size:12px;">${h.time}</span>
    </div>`
  ).join('');
}

function renderHistoryCalendar() {
  const list = document.getElementById('hist-cal-list');
  const empty = document.getElementById('hist-cal-empty');
  const view = document.getElementById('hist-cal-view');
  if (!list) return;
  view.style.display = 'none';

  // Collect all dates from snapshots + history
  const dates = new Set();
  (history || []).forEach(h => { if (h.date) dates.add(h.date); });
  for (let i = 0; i < 14; i++) {
    const d = new Date(); d.setDate(d.getDate() - i);
    dates.add(d.toISOString().slice(0,10).replace(/-/g,'_'));
  }
  const sorted = [...dates].sort().reverse();
  if (!sorted.length) { empty.style.display = 'block'; list.innerHTML = ''; return; }
  empty.style.display = 'none';
  list.innerHTML = sorted.slice(0, 14).map(d => {
    const isToday = d === todayKey();
    return `<button onclick="showHist('${d}')" style="padding:6px 10px;border-radius:8px;border:1px solid ${isToday?'#FF8A65':'#E0C9A6'};background:${isToday?'#FFE8DC':'#FFF8E1'};font-size:12px;color:#5D4420;cursor:pointer;">${d.slice(5).replace('_','/')}${isToday?' ★':''}</button>`;
  }).join('');
}

function showHist(date) {
  const view = document.getElementById('hist-cal-view');
  if (!view) return;
  const snapStr = localStorage.getItem(K.SNAP + date);
  const s = snapStr ? JSON.parse(snapStr) : null;
  const histOnDay = (history || []).filter(h => h.date === date);

  if (!s && !histOnDay.length) {
    view.innerHTML = `<div style="color:#BBA88A;font-size:12px;padding:8px;">No data for ${date}</div>`;
    view.style.display = 'block';
    return;
  }

  const w = s?.water || [];
  const meals = s?.meals || {breakfast:{foods:[]},lunch:{foods:[]},dinner:{foods:[]}};
  const snack = s?.snack;
  const bC = mealTotalCal(meals.breakfast);
  const lC = mealTotalCal(meals.lunch);
  const dC = mealTotalCal(meals.dinner);

  view.innerHTML = `
    <div style="font-weight:700;margin-top:8px;color:#6B4A20;">📅 ${date}${date===todayKey()?' · Today':''}</div>
    <div style="margin-top:6px;font-size:13px;line-height:1.8;">
      💧 Water: ${w.reduce((a,b)=>a+b,0)} / 4
      ${bC+lC+dC>0?`<br>🍳 Breakfast: ${bC} kcal${meals.breakfast.foods?.length?`<br>${meals.breakfast.foods.map(f=>`&nbsp;&nbsp;&nbsp;${f.name||f.emoji} ${f.grams||0}g · ${f.kcal||0} kcal`).join('<br>')}`:''}`:''}
      ${lC>0?`<br>🍱 Lunch: ${lC} kcal${meals.lunch.foods?.length?`<br>${meals.lunch.foods.map(f=>`&nbsp;&nbsp;&nbsp;${f.name||f.emoji} ${f.grams||0}g · ${f.kcal||0} kcal`).join('<br>')}`:''}`:''}
      ${dC>0?`<br>🍲 Dinner: ${dC} kcal${meals.dinner.foods?.length?`<br>${meals.dinner.foods.map(f=>`&nbsp;&nbsp;&nbsp;${f.name||f.emoji} ${f.grams||0}g · ${f.kcal||0} kcal`).join('<br>')}`:''}`:''}
      ${snack!==null?`<br>🧋 Snack: ${snack==='1'?'✅ Healthy':'⚠️ Indulged'}`:''}
      ${histOnDay.length?`<br><br><b>🏃 Sports (${histOnDay.length})</b><br>${histOnDay.map(h=>`&nbsp;&nbsp;&nbsp;${histDisplayEmoji(h)} ${histDisplayName(h)} · ${h.time}`).join('<br>')}`:''}
    </div>
    <div style="font-weight:800;color:#FF8A65;margin-top:6px;font-size:15px;">🔥 Total: ${(s?.calTotal||bC+lC+dC)} kcal</div>
  `;
  view.style.display = 'block';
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
    ${s.sportRecords && s.sportRecords.length ? `
    <div style="margin-top:6px;font-weight:600;">🏃 Sports (${s.sportRecords.length})</div>
    ${s.sportRecords.map(r => `<div style="margin-left:14px;">${r.emoji} ${r.name} · ${r.time}</div>`).join('')}
    ` : ''}
    <div style="font-weight:700;color:#FF8A65;margin-top:4px;font-size:15px;">🔥 Total: ${s.calTotal||0} kcal</div>
  `;
  v.style.display = 'block';
}

function showToast(msg) { let t=document.getElementById('__toast'); if(!t){t=document.createElement('div');t.id='__toast';Object.assign(t.style,{position:'fixed',bottom:'140px',left:'50%',transform:'translateX(-50%)',background:'rgba(0,0,0,.85)',color:'#fff',padding:'10px 18px',borderRadius:'20px',fontSize:'13px',zIndex:'9999',pointerEvents:'none',transition:'opacity .3s'});const pf=document.querySelector('.phone-frame');(pf||document.body).appendChild(t);}t.textContent=msg;t.style.opacity='1';setTimeout(()=>t.style.opacity='0',2000);}
let sports = [];   // [{ emoji, name }] — 5 项运动

let isSpinning = false;
let currentSelected = -1;
let count = 0;
let history = [];
let rewards = [];
let water = [];
let meals = {};
let snack = null;

/* =============================================
   init（对应 Flutter initState）
   ============================================= */
document.addEventListener('DOMContentLoaded', () => {
  sports  = spGetList(K.SPORTS, DEFAULTS.SPORTS);
  count   = spGetInt(K.COUNT, 0);
  history = spGetList(K.HISTORY, []); history.forEach(h => { if (!h.date) h.date = todayKey(); }); spSetList(K.HISTORY, history);
  rewards = spGetList(K.REWARDS, DEFAULTS.REWARDS);
  water   = spGetList(K.WATER, DEFAULTS.WATER);
  meals   = spGetList(K.MEALS, DEFAULTS.MEALS); migrateMeals();
  snack   = localStorage.getItem(K.SNACK);

  renderWheelLabels();
  updateWheelSize();
  updateCounter();
  renderHomeHistory();
  renderMealPlates();
  renderCheckin();

  window.addEventListener('resize', () => {
    updateWheelSize();
    if (document.getElementById('page-box') && !document.getElementById('page-box').classList.contains('hidden')) shuffleRewards();
  });
  window.addEventListener('orientationchange', () => setTimeout(updateWheelSize, 100));
  renderRewardsEdit();
  // 首页日期
  const d = new Date();
  const wk = ['Sun','Mon','Tue','Wed','Thu','Fri','Sat'][d.getDay()];
  document.getElementById('home-date').textContent =
    `${d.getFullYear()}/${d.getMonth()+1}/${d.getDate()} ${wk}`;
  renderBoxRewards();
  renderMePage();
  applyI18n();
});

/* =============================================
   页面切换
   ============================================= */
function show(target) {
  ['page-home','page-checkin','page-box','page-me'].forEach(id => document.getElementById(id).classList.add('hidden'));
  document.getElementById(target).classList.remove('hidden');
  document.getElementById('dialog-yesno').classList.add('hidden');
  document.getElementById('wow-overlay').classList.add('hidden');

  if (target === 'page-box') { setTimeout(() => { renderBoxRewards(); shuffleRewards(); }, 30); }
  if (target === 'page-checkin') { renderCheckin(); }
  if (target === 'page-me') { renderMePage(); renderSportsEdit(); renderRewardsEdit(); }
  if (target === 'page-home') { setTimeout(updateWheelSize, 30); }
}

/* =============================================
   首页 · 转盘
   ============================================= */
function onWheelTap() {
  if (isSpinning) return;
  isSpinning = true;
  const wheel = document.getElementById('wheel');
  wheel.classList.add('spinning'); wheel.classList.remove('done');
  document.querySelectorAll('.wheel-label.selected-label').forEach(el => el.classList.remove('selected-label'));

  currentSelected = Math.floor(Math.random() * 5);
  const center = currentSelected * 72 + 36;
  wheel.style.transform = `rotate(${360 - center + 3*360}deg)`;

  setTimeout(() => {
    isSpinning = false;
    wheel.classList.remove('spinning'); wheel.classList.add('done');
    document.querySelectorAll('.wheel-label').forEach(el => {
      if (parseInt(el.dataset.index) === currentSelected) el.classList.add('selected-label');
    });
    const s = sports[currentSelected];
    document.getElementById('selected-sport').textContent = `${s.emoji} ${s.name}`;
    document.getElementById('dialog-yesno').classList.remove('hidden');
  }, 4600);
}

function onNo() { document.getElementById('dialog-yesno').classList.add('hidden'); resetWheel(); }
function onYes() {
  // ⚠️ 必须在 resetWheel 之前先存索引！
  const idx = currentSelected;
  const sport = sports[idx];
  if (!sport) { console.error('onYes: sport undefined, idx=' + idx); return; }

  document.getElementById('dialog-yesno').classList.add('hidden');
  resetWheel();
  const now = new Date();
  const hh = now.getHours(), mm = String(now.getMinutes()).padStart(2,'0');
  const ap = hh < 12 ? 'AM' : 'PM';
  const h12 = hh < 12 ? hh : hh - 12;

  count++;
  history.unshift({
    idx: idx,
    emoji: sport.emoji,
    name: sport.name,
    time: `${ap} ${String(h12).padStart(2,'0')}:${mm}`,
    date: todayKey()
  });
  spSetInt(K.COUNT, count);
  spSetList(K.HISTORY, history);
  saveDailySnapshot();
  updateCounter();
  renderHomeHistory();
  renderMePage();
  renderHistoryCalendar();
  showToast(`✅ Recorded! ${sport.emoji} ${sport.name}`);

  if (count >= 5) {
    count = 0;
    spSetInt(K.COUNT, count);
    updateCounter();
    setTimeout(() => show('page-box'), 1500);
  }
}
function resetWheel() {
  const w = document.getElementById('wheel');
  w.style.transition = 'none'; w.style.transform = 'rotate(0deg)'; void w.offsetWidth; w.style.transition = '';
  w.classList.remove('done');
  document.querySelectorAll('.wheel-label.selected-label').forEach(el => el.classList.remove('selected-label'));
  currentSelected = -1;
}

// 根据首页 body 可用高度，精确计算转盘尺寸（保证一屏装下）
function updateWheelSize() {
  const ww = document.querySelector('.wheel-wrap');
  if (!ww) return;

  const home = document.getElementById('page-home');
  if (home && !home.classList.contains('hidden')) {
    const body = home.querySelector('.body');
    const bodyH = body.clientHeight;
    const title = home.querySelector('.section-title');
    const counter = home.querySelector('.counter-box');
    // history 最小 60px（保证能看到）
    const hist = home.querySelector('#home-history');
    const histH = Math.max(hist?.offsetHeight || 0, 60);  // ← 保底 60px
    const fixedH = (title?.offsetHeight || 0) + (counter?.offsetHeight || 0) + histH + 20;
    const avail = bodyH - fixedH;
    const maxByWidth = Math.min(body.clientWidth - 32, 280);
    const size = Math.max(100, Math.min(avail, maxByWidth, 260));  // 上限 260
    ww.style.width = size + 'px';
    ww.style.height = size + 'px';
  }

  // 根据 wheel-wrap 尺寸计算 label 的 translate 偏移
  const size = ww.clientWidth;
  const radius = size / 2;
  const labelOffset = Math.round(radius * 0.72);
  const degStep = 360 / sports.length;
  document.querySelectorAll('.wheel-label').forEach(el => {
    const i = parseInt(el.dataset.index);
    const deg = (i * degStep) + (degStep / 2);
    el.style.transform = `rotate(${deg}deg) translate(0, -${labelOffset}px)`;
  });
}

// 把转盘 label 的 emoji/name 从 sports 数据渲染出来
function renderWheelLabels() {
  document.querySelectorAll('.wheel-label').forEach(el => {
    const i = parseInt(el.dataset.index);
    const s = sports[i];
    if (s) el.innerHTML = `${s.emoji}<br>${s.name}`;
  });
}

function updateCounter() {
  // 从 localStorage 读，保证 UI 和存储永远一致
  const c = parseInt(localStorage.getItem(K.COUNT) || '0');
  count = c;  // 同步全局
  document.getElementById('counter-num').textContent = c;
  document.getElementById('counter-text').textContent = c;
  document.getElementById('counter-fill').style.width = (c/5*100) + '%';
}
/* =============================================
   打卡页 · 喝水/饮食/零食
   ============================================= */
function toggleCup(i) {
  water[i] = water[i] ? 0 : 1;
  spSetList(K.WATER, water);
  renderCheckin();
  saveDailySnapshot();
}
function toggleMeal(meal) {
  meals[meal].checked = !meals[meal].checked;
  spSetList(K.MEALS, meals);
  renderMealPlates();
  renderCheckin();
  saveDailySnapshot();
}
function cycleSnack() {
  // 三态循环：null → '1' → '0' → null
  if (snack === null)        snack = '1';
  else if (snack === '1')   snack = '0';
  else                      snack = null;

  // 存 localStorage（null 表示清除）
  if (snack === null) localStorage.removeItem(K.SNACK);
  else                localStorage.setItem(K.SNACK, snack);

  renderCheckin();
}

function renderCheckin() {
  // 刷新今日 key（跨 days切换）
  const tk = todayKey();
  if (K.WATER.indexOf(tk) < 0) {
    K.WATER = 'sm_water_' + tk; K.MEALS = 'sm_meals_' + tk; K.SNACK = 'sm_snack_' + tk;
    water = spGetList(K.WATER, DEFAULTS.WATER);
    renderHistoryCalendar();
    meals = spGetList(K.MEALS, DEFAULTS.MEALS);
    snack = localStorage.getItem(K.SNACK);
  }

  // 杯子
  document.querySelectorAll('#cup-row .cup-item').forEach(el => {
    const i = parseInt(el.dataset.cup);
    const icon = el.querySelector('.cup-icon');
    icon.textContent = water[i] ? '🥤' : '🥛';
    el.style.opacity = water[i] ? 1 : 0.4;
  });

  // 盘子
  // meal plates handled by renderMealPlates()

  // 零食按钮（单按钮三态）
  const btn = document.getElementById('snack-btn');
  const icon = document.getElementById('snack-icon');
  const text = document.getElementById('snack-text');
  btn.className = 'snack-btn' + (snack === '1' ? ' state-1' : '') + (snack === '0' ? ' state-0' : '');
  if (snack === null)        { icon.textContent = '🧋'; text.textContent = 'Not recorded · tap to switch'; }
  else if (snack === '1')   { icon.textContent = '✅'; text.textContent = 'Healthy day — no snacks!'; }
  else                      { icon.textContent = '⚠️'; text.textContent = 'Had snacks or drinks today'; }

  // 今日概览
  const waterCount = water.reduce((a,b)=>a+b, 0);
  const mealCount = Object.values(meals).filter(Boolean).length;
  const snackCount = (snack === '1' || snack === '0') ? 1 : 0;
  const total = waterCount + mealCount + snackCount;
  document.getElementById('checkin-count').textContent = total;

  const d = new Date();
  document.getElementById('checkin-date').textContent =
    `${d.getFullYear()}/${String(d.getMonth()+1).padStart(2,'0')}/${String(d.getDate()).padStart(2,'0')} · 周${'SunMonTueWedThuFriSat'[d.getDay()]}`;
}

/* =============================================
   惊喜盒子
   ============================================= */
function renderBoxRewards() {
  const items = document.querySelectorAll('#page-box .reward-item');
  items.forEach((item, i) => {
    const r = rewards[i] || DEFAULTS.REWARDS[i];
    // 清空旧内容重填（保留 label div）
    item.innerHTML = `${r.emoji}<div class="reward-item-label">${r.label}</div>`;
    item.onclick = onRewardTap;
  });
}

function shuffleRewards() {
  const items = document.querySelectorAll('#page-box .reward-item');
  const area = document.querySelector('.box-area');
  const areaW = area ? area.clientWidth : 375;
  const areaH = (area ? area.clientHeight : 668);
  const itemW = 76, itemH = 76 + 18;
  const padTop = 70, padSide = 12, padBottom = 16;
  const placed = [];

  items.forEach(item => {
    let x, y, tries = 0;
    do {
      x = padSide + Math.random() * (areaW - itemW - padSide*2);
      y = padTop + Math.random() * (areaH - itemH - padTop - padBottom);
      tries++;
    } while (tries < 60 && placed.some(r =>
      x < r.x+r.w+6 && x+itemW+6 > r.x && y < r.y+r.h+6 && y+itemH+6 > r.y));
    placed.push({x,y,w:itemW,h:itemH});
    item.style.left = x+'px'; item.style.top = y+'px';
    item.style.transform = 'rotate(' + (Math.random()*24-12).toFixed(1) + 'deg)';
  });
}

function onRewardTap() { document.getElementById('wow-overlay').classList.remove('hidden'); }
function closeWow() { document.getElementById('wow-overlay').classList.add('hidden'); }

/* =============================================
   我的页
   ============================================= */
function renderMePage() {
  // Profile header
  const total = history.length;
  document.getElementById('me-sub').textContent = `Total ${total} spins — keep going!`;

  // 今日概览（存在的元素）
  const wCount = water.reduce((a,b)=>a+b,0);
  const sportCount = (history||[]).filter(h => h.date === todayKey()).length;
  const bC = mealTotalCal(meals.breakfast);
  const lC = mealTotalCal(meals.lunch);
  const dC = mealTotalCal(meals.dinner);
  const tot = bC + lC + dC;

  let el;
  (el = document.getElementById('me-water')) && (el.textContent = `${wCount} / 4`);
  (el = document.getElementById('me-sport-count')) && (el.textContent = sportCount);
  (el = document.getElementById('me-snack')) && (el.textContent = snack === null ? '—' : (snack === '1' ? '✅ Healthy' : '⚠️ Indulged'));
  (el = document.getElementById('me-total-cal')) && (el.textContent = tot);
  (el = document.getElementById('me-total-b')) && (el.textContent = bC);
  (el = document.getElementById('me-total-l')) && (el.textContent = lC);
  (el = document.getElementById('me-total-d')) && (el.textContent = dC);
}

/* =============================================
   奖励编辑（我的页 → 改盒子文字）
   ============================================= */
function renderRewardsEdit() {
  const list = document.getElementById('reward-edit-list');
  list.innerHTML = rewards.map((r, i) =>
    `<div class="reward-edit-row">
       <span class="reward-edit-emoji">${r.emoji}</span>
       <input class="reward-edit-input" id="reward-input-${i}" value="${r.label}" placeholder="Reward text">
     </div>`
  ).join('');
}

function saveRewards() {
  rewards.forEach((r, i) => {
    const input = document.getElementById('reward-input-' + i);
    if (input && input.value.trim()) r.label = input.value.trim();
  });
  spSetList(K.REWARDS, rewards);

  // Toast 提示
  const btn = document.querySelector('.reward-edit-save');
  const orig = btn.textContent;
  btn.textContent = '✅ Saved';
  btn.style.background = '#4CAF50';
  setTimeout(() => { btn.textContent = orig; btn.style.background = '#FF8A65'; }, 1500);
}

/* =============================================
   运动项目编辑（和奖励编辑一套逻辑）
   ============================================= */
function renderSportsEdit() {
  const list = document.getElementById('sports-edit-list');
  list.innerHTML = sports.map((s, i) =>
    `<div class="reward-edit-row">
       <input class="reward-edit-input" id="sports-emoji-${i}" value="${s.emoji}" placeholder="emoji">
       <input class="reward-edit-input" id="sports-name-${i}" value="${s.name}" placeholder="运动名称" style="flex:2;">
     </div>`
  ).join('');
}

function saveSports() {
  sports.forEach((s, i) => {
    const eInput = document.getElementById('sports-emoji-' + i);
    const nInput = document.getElementById('sports-name-' + i);
    if (eInput && eInput.value.trim()) s.emoji = eInput.value.trim();
    if (nInput && nInput.value.trim()) s.name = nInput.value.trim();
  });
  spSetList(K.SPORTS, sports);
  renderWheelLabels();  // 转盘立即刷新

  // Toast
  const btn = document.querySelector('#sports-edit-list').nextElementSibling;
  const orig = btn.textContent;
  btn.textContent = '✅ Saved';
  btn.style.background = '#4CAF50';
  setTimeout(() => { btn.textContent = orig; btn.style.background = '#FF8A65'; }, 1500);
}
