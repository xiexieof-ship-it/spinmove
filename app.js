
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
  MEALS: { breakfast: false, lunch: false, dinner: false }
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
  history = spGetList(K.HISTORY, []);
  rewards = spGetList(K.REWARDS, DEFAULTS.REWARDS);
  water   = spGetList(K.WATER, DEFAULTS.WATER);
  meals   = spGetList(K.MEALS, DEFAULTS.MEALS);
  snack   = localStorage.getItem(K.SNACK);

  renderWheelLabels();
  updateWheelSize();
  updateCounter();
  renderHomeHistory();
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
  document.getElementById('dialog-yesno').classList.add('hidden');
  resetWheel();
  const sport = sports[currentSelected];
  const now = new Date();
  const hh = now.getHours(), mm = String(now.getMinutes()).padStart(2,'0');
  const ap = hh < 12 ? '上午' : '下午';
  const h12 = hh < 12 ? hh : hh - 12;

  count++;
  history.unshift({ emoji: sport.emoji, name: sport.name, time: `${ap} ${String(h12).padStart(2,'0')}:${mm}` });
  spSetInt(K.COUNT, count);
  spSetList(K.HISTORY, history);
  updateCounter();
  renderHomeHistory();
  renderMePage();

  if (count >= 5) { count = 0; spSetInt(K.COUNT, count); updateCounter(); setTimeout(() => show('page-box'), 400); }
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

  // 只在首页做精确计算（其他页面不需要）
  const home = document.getElementById('page-home');
  if (home && !home.classList.contains('hidden')) {
    const body = home.querySelector('.body');
    // body 总高度
    const bodyH = body.clientHeight;
    // 减去 section-title、counter-box、home-history、margin 等
    const title = home.querySelector('.section-title');
    const counter = home.querySelector('.counter-box');
    const hist = home.querySelector('#home-history');
    const fixedH = (title?.offsetHeight || 0) + (counter?.offsetHeight || 0) + (hist?.offsetHeight || 0) + 16;
    const avail = bodyH - fixedH;
    const maxByWidth = Math.min(body.clientWidth - 32, 280);
    const size = Math.max(120, Math.min(avail, maxByWidth, 280));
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
  document.getElementById('counter-num').textContent = count;
  document.getElementById('counter-text').textContent = count;
  document.getElementById('counter-fill').style.width = (count/5*100) + '%';
}
function renderHomeHistory() {
  const el = document.getElementById('home-history');
  if (!history.length) { el.innerHTML = '<div class="empty-state">No records yet todayTap the wheel above to start ✨</div>'; return; }
  el.innerHTML = history.map(h => `<div class="history-item">${h.emoji} ${h.name}<span class="history-time">${h.time}</span></div>`).join('');
}

/* =============================================
   打卡页 · 喝水/饮食/零食
   ============================================= */
function toggleCup(i) {
  water[i] = water[i] ? 0 : 1;
  spSetList(K.WATER, water);
  renderCheckin();
}
function toggleMeal(meal) {
  meals[meal] = !meals[meal];
  spSetList(K.MEALS, meals);
  renderCheckin();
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
  document.querySelectorAll('#plate-row .plate-item').forEach(el => {
    const m = el.dataset.meal;
    el.classList.toggle('done', !!meals[m]);
  });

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
  // Total 数
  const total = history.length;
  document.getElementById('me-sub').textContent = `Total  ${total}  spins · 继续加油！`;

  // 运动历史
  const hEl = document.getElementById('me-history');
  if (!history.length) { hEl.innerHTML = '<div class="empty-state">还没有记录，去首页点转盘吧～</div>'; }
  else {
    hEl.innerHTML = history.slice(0, 20).map(h => `<div class="history-item">${h.emoji} ${h.name}<span class="history-time">${h.time}</span></div>`).join('');
  }

  // 今日打卡摘要
  const wCount = water.reduce((a,b)=>a+b,0);
  document.getElementById('me-water').textContent = `${wCount} / 4`;
  document.getElementById('me-breakfast').textContent = meals.breakfast ? '✅ Done' : 'Not checked';
  document.getElementById('me-lunch').textContent = meals.lunch ? '✅ Done' : 'Not checked';
  document.getElementById('me-dinner').textContent = meals.dinner ? '✅ Done' : 'Not checked';
  document.getElementById('me-snack').textContent = snack === null ? 'Not recorded' : (snack === '1' ? '✅ Healthy' : '⚠️ Indulged');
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
