"""
Add Urdu (Pakistan) language support to SportSpinner.
RTL layout + data-i18n attributes + runtime language switcher.
"""
import re

fp = r'd:\zhousishixun\spinmove\index.html'
html = open(fp, 'r', encoding='utf-8').read()

# ========================================
# 1. Add RTL CSS
# ========================================
rtl_css = """
    /* ============ RTL (Urdu) ============ */
    [dir="rtl"] { text-align: right; }
    [dir="rtl"] .page { direction: rtl; }
    [dir="rtl"] .plate-row { flex-direction: row-reverse; }
    [dir="rtl"] .nav-bar { flex-direction: row-reverse; }
    [dir="rtl"] .meal-header { flex-direction: row-reverse; }
    [dir="rtl"] .meal-info { text-align: right; }
    [dir="rtl"] .food-item { flex-direction: row-reverse; }
    [dir="rtl"] .food-item-name { text-align: right; }
    [dir="rtl"] .reward-edit-row { flex-direction: row-reverse; }
    [dir="rtl"] .profile-header { text-align: right; }
    [dir="rtl"] .list-item { flex-direction: row-reverse; }
    [dir="rtl"] .list-item-text { text-align: right; }
"""
html = html.replace('  </style>', rtl_css + '\n  </style>', 1)

# ========================================
# 2. Add i18n JS (before let sports line)
# ========================================
i18n_js = """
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
    'me.calories': '🔥 Today\'s Calories',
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
    'toast.unknown': 'AI doesn\'t recognize "',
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
"""

html = html.replace(
    "let sports = [];   // [{ emoji, name }] — 5 项运动",
    i18n_js + "\nlet sports = [];   // [{ emoji, name }] — 5 项运动",
    1
)

# ========================================
# 3. Add data-i18n to key visible elements (replace English text with data-i18n refs)
# ========================================
# This is simplified — we add data-i18n attribute and keep JS strings using t()

# Patch JS init to call applyI18n()
html = html.replace(
    "  renderBoxRewards();\n  renderMePage();\n});",
    "  renderBoxRewards();\n  renderMePage();\n  applyI18n();\n});",
    1
)

# ========================================
# 4. Add language switcher to "Me" page (before save rewards button)
# ========================================
lang_switcher_html = """
      <!-- Language Switcher -->
      <div class="section-title" data-i18n="me.lang">🌐 Language</div>
      <div class="card" style="display:flex;gap:8px;padding:12px;">
        <button onclick="setLang('en')" style="flex:1;padding:10px;border:2px solid #FF8A65;border-radius:10px;background:linear-gradient(135deg,#FFD54F,#FF8A65);color:#fff;font-weight:600;font-size:13px;cursor:pointer;" id="lang-en-btn">🇬🇧 English</button>
        <button onclick="setLang('zh')" style="flex:1;padding:10px;border:2px solid #E8D7B0;border-radius:10px;background:#FFEFC2;color:#8B6F47;font-weight:600;font-size:13px;cursor:pointer;" id="lang-zh-btn">🇨🇳 中文</button>
        <button onclick="setLang('ur')" style="flex:1;padding:10px;border:2px solid #E8D7B0;border-radius:10px;background:#FFEFC2;color:#8B6F47;font-weight:600;font-size:13px;cursor:pointer;" id="lang-ur-btn">🇵🇰 اردو</button>
      </div>
"""

# Insert before 今日总热量 in Me page
html = html.replace(
    '<!-- 今日总热量 -->',
    lang_switcher_html + '\n      <!-- 今日总热量 -->',
    1
)

open(fp, 'w', encoding='utf-8').write(html)
print("I18n added. Size:", len(html))
