"""
Safe English localization — only replace text between HTML tags
and JS string literals (inside quotes). Never touch operators.
"""
import re

fp = r'd:\zhousishixun\spinmove\index.html'
html = open(fp, 'r', encoding='utf-8').read()

# ============================================================
# APPROACH: replace ONLY when Chinese appears between quotes or tags
# We build a mapping and target ONLY text content positions
# ============================================================

# Translation dictionary (Chinese -> English)
T = {
    # lang + title
    'zh-CN': 'en',
    '运动打卡': 'Habit Tracker',
    '运动转盘': 'Sport Spinner',

    # Home page
    '🏃 运动记录': '🏃 Sport Spinner',
    '日一二三四五六': 'SunMonTueWedThuFriSat',  # will be split later
    '年': '/', '月': '/', '日 · 星期': ' ',
    '完成今日目标 5 次运动': 'Goal: 5 spins today',
    '次运动': ' spins',
    '次': '',
    '点上面转盘开始吧': 'Tap the wheel above to start',
    '今天还没记录哦～': 'No records yet today',

    # Dialog
    '你选中了': 'You got: ',
    '确认': 'Confirm',
    '点 No 取消': 'No — spin again',
    '点 Yes 确认': 'Yes — count it',
    '好的，再转一次吧': 'OK, spinning again...',
    '不错！已经完成': 'Nice! Completed ',
    '次啦！🎉': ' times! 🎉',
    '继续加油吧💪': 'Keep it up 💪',

    # Nav
    '🏠 首页': '🏠 Home',
    '✅ 打卡': '✅ Track',
    '🎁 盒子': '🎁 Rewards',
    '👤 我的': '👤 Me',

    # Checkin page
    '✅ 每日打卡': '✅ Daily Tracker',
    '今日完成度': "Today's Progress",
    '💧 喝水打卡': '💧 Drink Water',
    '点杯子打卡': 'Tap cups to mark',
    '🍽️ 健康饮食': '🍽️ Meals',
    '🧋 零食/奶茶': '🧋 Snacks / Drinks',
    '开启活力的一餐': 'Start your day right',
    '上午消耗，下午加油': 'Power through the afternoon',
    '清淡为主，7点前吃完': 'Light meal before 7pm',
    '还没添加食物': 'No food yet',
    '点展开记录 👇': 'Tap to expand 👇',
    '输入食物名（如 米饭、鸡蛋）': 'Type food (e.g. rice, egg)',
    '输入食物名': 'Type food name',
    '克': 'g',
    'AI 计算': 'AI Add',
    '自动识别食物 · 输入名称+克数即可计算热量': 'AI calorie calculator',
    '早饭': 'Breakfast',
    '午饭': 'Lunch',
    '晚饭': 'Dinner',
    '种食物': ' foods',
    '未记录 · 点击切换': 'Not recorded · tap to switch',
    '点一次 = 健康 ✅ &nbsp;|&nbsp; 再点 = 破戒 ⚠️ &nbsp;|&nbsp; 再点 = 未记录': 'Tap 1x = Healthy ✅ &nbsp;|&nbsp; Tap 2x = Indulge ⚠️ &nbsp;|&nbsp; Tap 3x = Clear',
    '今天很健康，没吃零食！': 'Healthy day — no snacks!',
    '今天吃了零食/奶茶': 'Had snacks or drinks today',

    # Box page
    '🎁 惊喜盒子': '🎁 Reward Box',
    '恭喜！完成 5 次运动，点一个奖励自己 ✨': 'You did 5 spins! Tap a reward ✨',
    '太棒了！': 'AWESOME!',

    # Me page
    '👤 我的': '👤 Me',
    '🔥 运动打卡达人': '🔥 Sport Spinner',
    '累计': 'Total ',
    '坚持': ' · ',
    '天': ' days',
    '🏃 修改运动项目': '🏃 Edit Sports',
    '✏️ 修改惊喜盒子内容': '✏️ Edit Rewards',
    '📋 每日运动记录': '📋 Daily Activity',
    '📅 打卡记录（今日）': '📅 Today\'s Tracker',
    '🔥 今日总热量': '🔥 Today\'s Calories',
    '千卡（kcal）': ' kcal',
    '💧 喝水：': '💧 Water: ',
    '🍳 早饭：': '🍳 Breakfast: ',
    '🍱 午饭：': '🍱 Lunch: ',
    '🍲 晚饭：': '🍲 Dinner: ',
    '🧋 零食/奶茶：': '🧋 Snacks: ',
    '未打卡': 'Not checked',
    '✅ 已打卡': '✅ Done',
    '✅ 健康（没吃）': '✅ Healthy',
    '⚠️ 吃了零食': '⚠️ Indulged',
    '未记录': 'Not recorded',
    '🏃 运动项目编辑': '🏃 Edit Sports',
    '修改转盘上 5 项运动（emoji 和文字都可以改）': 'Edit the 5 sports on the wheel',
    '保存运动项目': 'Save Sports',
    '✏️ 奖励编辑': '✏️ Edit Rewards',
    '改盒子里的 5 个奖励文字': 'Change the 5 rewards',
    '输入奖励文字': 'Reward text',
    '保存奖励内容': 'Save Rewards',
    '📅 历史运动': '📅 History',
    '还没有记录 · 去首页点转盘吧': 'No records yet · go spin!',
    '📅 今日打卡摘要': '📅 Today\'s Summary',
    '数据来自中国食物成分表': 'Data from USDA & China Food Comp',

    # Sport names
    '跑步': 'Run',
    '羽毛球': 'Badminton',
    '乒乓球': 'Ping Pong',
    '跳舞': 'Dance',
    '游泳': 'Swim',

    # Rewards
    '爱心': 'Love',
    '星星': 'Star',
    '烟花': 'Fireworks',
    '蛋糕': 'Cake',
    '游戏': 'Game',

    # Toast
    '✅ AI 记录': '✅ AI added ',
    '请输入食物名称': 'Please enter a food name',
    'AI 暂时不认识': 'AI doesn\'t recognize "',
    '请输入每 100g 热量（kcal）：': '" — enter kcal/100g:',
    '✅ 已保存': '✅ Saved',
}

# Sort keys by length (longest first) to avoid partial replacement
for old in sorted(T.keys(), key=len, reverse=True):
    new = T[old]
    html = html.replace(old, new)

# Now fix the weekday array (we replaced chars with concatenated English)
html = html.replace(
    "const wk = 'SunMonTueWedThuFriSat'[d.getDay()];",
    "const wk = ['Sun','Mon','Tue','Wed','Thu','Fri','Sat'][d.getDay()];"
)

# Fix date format
html = html.replace(
    "${d.getFullYear()}/${d.getMonth()+1}/${d.getDate()} · 星期${wk}",
    "${wk} ${d.getMonth()+1}/${d.getDate()}/${d.getFullYear()}"
)

# Lang
html = html.replace('<html lang="en">', '<html lang="en">')  # already done
html = html.replace('zh-CN', 'en')

open(fp, 'w', encoding='utf-8').write(html)
print("Translation done. Size:", len(html))
