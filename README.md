# SportSpinner · 运动转盘 · 每日打卡

**HTML 单文件 + localStorage 持久化 + PWA**，手机浏览器直接打开，三端通用。

拍一下转盘选运动，喝四杯水、三顿 AI 算热量、每天一个惊喜盒子——所有数据存在浏览器本地，关机重开还在。**不需要后端，不经过任何服务器**，这是它和同系列 Flutter 示例的最大区别：看唱改演示的是 Flutter 直连大模型，SportSpinner 演示的是 Web APP 怎么把一整个运动习惯养成产品塞进一个 HTML 文件。

## 界面预览

| | | |
|---|---|---|
|![Home](screenshots/home.png) |![Track](screenshots/track.png) |![Rewards](screenshots/box.png) |
|🏠 Home · 转盘选运动 | ✅ Track · 喝水/饮食/零食 | 🎁 Rewards · 惊喜盒子 |

| |
|---|
|![Me](screenshots/me.png) |
|👤 Me · 今日概览 + 完整历史 |

## 下载安装

- **iPhone（Safari）**：打开 [https://xiexieof-ship-it.github.io/spinmove/](https://xiexieof-ship-it.github.io/spinmove/) → 分享按钮 → **添加到主屏幕**
- **Android（Chrome）**：打开同一地址 → 右上角菜单 → **安装应用 / 添加到主屏幕**
- **Android APK**：从 Releases 下载 `SportSpinner.apk` 直接安装
- **桌面 Chrome**：地址栏右边点"安装"图标，装成独立窗口

| |
|---|
|![下载二维码](qr.png) |

扫码后若微信拦截下载，请点右上角菜单 → **在浏览器打开**。装好打开就是全屏无地址栏的独立 APP 体验（PWA standalone 模式）。

## 功能

- **🏠 转盘选运动**：点击静止扇形图 → 3 圈匀减速 → 停下高亮选中 → Yes/No Dialog
- **✅ 每日打卡**：4 杯水一键 toggle、3 顿盘子 toggle（早/午/晚）、零食二选一（健康/破戒）
- **🤖 AI 食物热量**：内置 80+ 食物数据库，输入食物名 + 克数 → 自动算 kcal → 写入 localStorage
- **🎁 惊喜盒子**：5 个奖励随机散落（无重叠），点一个全屏"太棒了！"，再点屏幕消失
- **👤 完整历史**：按日期归档每天的运动 + 饮食 + 热量 + 喝水，📜 日历视图随时回查
- **🌐 三语言**：English / 中文 / اردو（乌尔都语），Me 页切换立即生效
- **📝 自定义配置**：运动项目、奖励文字都在 Me 页可编辑，不影响其它功能

## 本地存储

所有数据存在浏览器 localStorage，按**日期**分级做 key：

| Key | 内容 | 谁写的 |
|---|---|---|
| `sm_count` | 运动完成计数 0~5 | Yes 按钮 |
| `sm_history` | 运动记录数组 `[{idx, emoji, name, time, date}]` | Yes 按钮 |
| `sm_rewards` | 5 个奖励配置 | Me → 编辑 |
| `sm_sports` | 5 项运动配置 | Me → 编辑 |
| `sm_lang` | 当前语言 `en/zh/ur` | 切换按钮 |
| `sm_water_YYYY_MM_DD` | 当日 4 杯水 `[0,1,1,0]` | Track 页 |
| `sm_meals_YYYY_MM_DD` | 当日三餐食物列表 `{breakfast:{foods:[...]}}` | AI Add 按钮 |
| `sm_snack_YYYY_MM_DD` | 当日零食 `null/'1'/'0'` | Track 页 |
| `sm_snap_YYYY_MM_DD` | 每日完整快照（运动+饮食+热量+喝水+零食）| 任意打卡动作触发 |

> **为什么按日期分级做 key？**
> 如果把所有历史塞进一个数组，一年后 JSON 会膨胀到几 MB，localStorage 读写会变慢。按日期拆成独立 key，每个 key 约 500 字节，`sm_snap_2026_12_03` 只存当天——读写永远是常数时间。跨午夜自动切新 key，不需要手动清零。
>
> localStorage 容量 5-10MB，按每天 1KB 算可以存 **10,000 天 ≈ 27 年**。一年后打开还能翻昨天、上周、去年的记录。

## AI 食物热量

内置 **~80 种常见食物**的 kcal/100g 数据库（中英双语匹配）：

| 类别 | 食物 |
|---|---|
| 主食 | 米饭、面条、包子、饺子、面包、油条、玉米、红薯、燕麦... |
| 肉类 | 猪肉、牛肉、鸡肉、鸡腿、鸡胸、鸭肉、培根... |
| 蔬菜 | 白菜、菠菜、西红柿、黄瓜、茄子、胡萝卜... |
| 水果 | 苹果、香蕉、橙子、西瓜、草莓、蓝莓、芒果... |
| 零食 | 饼干、巧克力、薯片、奶茶、可乐、咖啡... |

**输入 `rice` / `米饭` → 自动匹配 → 填 150g → `116 × 150 / 100 = 174 kcal`**。不需要联网，纯前端查表，零延迟。

可选接入云端 AI：配置 `window.__APINEXUS_KEY__` 后调用 [apinexus.pro](https://apinexus.pro) 的 AI 接口自动识别食物并查热量，没配置时自动降级内置数据库。

## 开发

```bash
# 本地预览
# 直接双击 index.html 就行，零依赖零构建

# 推 GitHub Pages
git push origin gh-pages

# Android APK（需要 Capacitor + Android Studio）
npx cap add android
npx cap open android   # Android Studio → Build APK
```

```
spinmove/
├── index.html              主 APP（单文件，含全部 HTML/CSS/JS）
├── manifest.webmanifest     PWA manifest
├── qr.png                  下载二维码
├── screenshots/             4 张页面截图
│   ├── home.png
│   ├── track.png
│   ├── box.png
│   └── me.png
├── SportSpinner.apk        Android 安装包（Capacitor 构建）
└── android/                Capacitor Android 工程
```

## 隐私

所有数据只存在设备本地浏览器（localStorage），**不会上传到任何服务器**。AI API Key（如果配置）只存在内存中，页面关掉就清。

本地存储的删除方法：浏览器设置 → 清除缓存和网站数据 → 选 spinmove 域名。

[MIT License](LICENSE)
