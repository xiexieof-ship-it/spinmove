"""Full English localization of SportSpinner index.html"""
import re

fp = r'd:\zhousishixun\spinmove\index.html'
html = open(fp, 'r', encoding='utf-8').read()

# ==============================================
# DIRECT STRING REPLACEMENTS (longest first to avoid partial match)
# ==============================================
D = [
    # Page title + html lang
    ('<html lang="zh-CN">', '<html lang="en">'),
    ('<title>SportSpinner · 运动打卡</title>', '<title>SportSpinner · Habit Tracker</title>'),

    # Home page appbar
    ('🏃 运动记录', '🏃 Sport Spinner'),
    # Date format in JS
    ("const wk = '日一二三四五六'[d.getDay()];", "const wk = ['Sun','Mon','Tue','Wed','Thu','Fri','Sat'][d.getDay()];"),
    ("${d.getFullYear()}年${d.getMonth()+1}月${d.getDate()}日 · 星期${wk}", "${wk} ${d.getMonth()+1}/${d.getDate()}/${d.getFullYear()}"),

    # Dialog
    ('#dialog-yesno .dialog-title', '#dialog-yesno .dialog-title'),  # keep CSS selector
    ('你选中了', 'You got: '),
    ('确定', 'Confirm'),
    ('点 No 取消', 'No — spin again'),
    ('点 Yes 确认', 'Yes — count it'),
    ('好的，再转一次吧', 'OK, spinning again...'),
    ('不错！已经完成', 'Nice! Completed '),
    ('次啦！🎉', ' times! 🎉'),
    ('继续加油吧💪', 'Keep it up 💪'),

    # Nav
    ('✅ 打卡', '✅ Track'),
    ('🎁 盒子', '🎁 Rewards'),
    ('👤 我的', '👤 Me'),
    ('🏠 首页', '🏠 Home'),

    # Counter card
    ('完成今日目标 5 次运动', 'Goal: 5 spins today'),
    ('次', ''),
    ('次运动', ' spins'),
    ('点上面转盘开始吧', 'Tap the wheel above to start'),
    ('今天还没记录哦～', 'No records yet today'),

    # Checkin page
    ('✅ 每日打卡', '✅ Daily Tracker'),
    ('💧 喝水打卡', '💧 Drink Water'),
    ('点杯子打卡', 'Tap cups to mark'),
    ('/4', '/4'),
    ('🍽️ 健康饮食', '🍽️ Meals'),
    ('🧋 零食/奶茶', '🧋 Snacks / Drinks'),
    ('今日完成度', "Today's Progress"),
    ('开启活力的一餐', 'Start your day right'),
    ('上午消耗，下午加油', 'Power through the afternoon'),
    ('清淡为主，7点前吃完', 'Light meal before 7pm'),
    ('还没添加食物', 'No food yet'),
    ('点展开记录 👇', 'Tap to expand 👇'),
    ('输入食物名（如 米饭、鸡蛋）', 'Type food (e.g. rice, egg)'),
    ('输入食物名', 'Type food name'),
    ('克', 'grams'),
    ('AI 计算', 'AI Add'),
    ('自动识别食物 · 输入名称+克数即可计算热量', 'AI calorie calculator — type food + grams'),
    ('早饭', 'Breakfast'),
    ('午饭', 'Lunch'),
    ('晚饭', 'Dinner'),
    ('种食物', ' foods'),
    ('kcal', ' kcal'),
    ('未记录 · 点击切换', 'Not recorded · tap to switch'),
    ('点一次 = 健康 ✅ &nbsp;|&nbsp; 再点 = 破戒 ⚠️ &nbsp;|&nbsp; 再点 = 未记录', 'Tap 1x = Healthy ✅ &nbsp;|&nbsp; Tap 2x = Indulge ⚠️ &nbsp;|&nbsp; Tap 3x = Clear'),
    ('今天很健康，没吃零食！', 'Healthy day — no snacks!'),
    ('今天吃了零食/奶茶', 'Had snacks or drinks today'),

    # Box page
    ('🎁 惊喜盒子', '🎁 Reward Box'),
    ('恭喜！完成 5 次运动，点一个奖励自己 ✨', 'You did 5 spins! Tap a reward ✨'),
    ('太棒了！', 'AWESOME!'),

    # Me page
    ('👤 我的', '👤 Me'),
    ('🔥 运动打卡达人', '🔥 Sport Spinner'),
    ('累计', 'Total '),
    ('次运动', ' spins'),
    ('坚持', ' · '),
    ('天', ' days'),
    ('🏃 修改运动项目', '🏃 Edit Sports'),
    ('✏️ 修改惊喜盒子内容', '✏️ Edit Rewards'),
    ('📋 每日运动记录', '📋 Daily Activity'),
    ('📅 打卡记录（今日）', '📅 Today\'s Tracker'),
    ('🔥 今日总热量', '🔥 Today\'s Calories'),
    ('千卡（kcal）', ' kcal'),
    ('早饭 ', 'Breakfast '),
    ('午饭 ', 'Lunch '),
    ('晚饭 ', 'Dinner '),
    ('💧 喝水：', '💧 Water: '),
    ('🍳 早饭：', '🍳 Breakfast: '),
    ('🍱 午饭：', '🍱 Lunch: '),
    ('🍲 晚饭：', '🍲 Dinner: '),
    ('🧋 零食/奶茶：', '🧋 Snacks: '),
    ('未打卡', 'Not checked'),
    ('✅ 已打卡', '✅ Done'),
    ('✅ 健康（没吃）', '✅ Healthy'),
    ('⚠️ 吃了零食', '⚠️ Indulged'),
    ('未记录', 'Not recorded'),
    ('🏃 运动项目编辑', '🏃 Edit Sports'),
    ('修改转盘上 5 项运动（emoji 和文字都可以改）', 'Edit the 5 sports on the wheel (emoji + name)'),
    ('保存运动项目', 'Save Sports'),
    ('✏️ 奖励编辑', '✏️ Edit Rewards'),
    ('改盒子里的 5 个奖励文字', 'Change the 5 rewards in the box'),
    ('输入奖励文字', 'Reward text'),
    ('保存奖励内容', 'Save Rewards'),
    ('📅 历史运动', '📅 History'),
    ('还没有记录 · 去首页点转盘吧', 'No records yet · go spin!'),
    ('📅 今日打卡摘要', '📅 Today\'s Summary'),

    # Sport defaults
    ('跑步', 'Run'),
    ('羽毛球', 'Badminton'),
    ('乒乓球', 'Ping Pong'),
    ('跳舞', 'Dance'),
    ('游泳', 'Swim'),

    # Reward defaults
    ('爱心', 'Love'),
    ('星星', 'Star'),
    ('烟花', 'Fireworks'),
    ('蛋糕', 'Cake'),
    ('游戏', 'Game'),

    # TOAST messages
    ('✅ AI 记录', '✅ AI added '),
    ('= ', ' = '),
    ('请输入食物名称', 'Please enter a food name'),
    ('AI 暂时不认识', 'AI doesn\'t recognize "'),
    ('请输入每 100g 热量（kcal）：', '" — enter kcal per 100g:'),
    ('✅ 已保存', '✅ Saved'),
    ('数据来自中国食物成分表', 'Data from USDA & China Food Composition'),

    # Food DB Chinese names → keep as-is because they match user input (bilingual use), 
    # but we'll add English aliases for matching
    # Actually let's keep food DB entries but make match smarter
    
    # Plate labels (old ones)
    ('<div class="plate-label">早饭</div>', '<div class="plate-label">Breakfast</div>'),
    ('<div class="plate-label">午饭</div>', '<div class="plate-label">Lunch</div>'),
    ('<div class="plate-label">晚饭</div>', '<div class="plate-label">Dinner</div>'),
]

# Apply longest-first
for old, new in sorted(D, key=lambda x: -len(x[0])):
    html = html.replace(old, new)

# ==============================================
# ADD ENGLISH ALIASES to FOOD_DB for bilingual matching
# ==============================================
# We'll keep original Chinese names but also add English search terms
# Actually let's just leave FOOD_DB with Chinese names and let autocomplete work
# Users can type either Chinese or we add simple English fallback

# Save
with open(fp, 'w', encoding='utf-8') as f:
    f.write(html)
print("Done. Size:", len(html))
