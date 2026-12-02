const { Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, ImageRun,
        AlignmentType, HeadingLevel, BorderStyle, WidthType, ShadingType,
        LevelFormat } = require('docx');
const fs = require('fs');
const path = require('path');

const FONT = { ascii: "Arial", hAnsi: "Arial", eastAsia: "Microsoft YaHei" };
const baseRun = (text, opts = {}) => new TextRun({ text, font: FONT, size: 24, ...opts });
const heading1 = (text) => new Paragraph({
  heading: HeadingLevel.HEADING_1,
  spacing: { before: 320, after: 160 },
  children: [new TextRun({ text, font: FONT, size: 32, bold: true })]
});
const heading2 = (text) => new Paragraph({
  heading: HeadingLevel.HEADING_2,
  spacing: { before: 240, after: 120 },
  children: [new TextRun({ text, font: FONT, size: 28, bold: true })]
});
const heading3 = (text) => new Paragraph({
  heading: HeadingLevel.HEADING_3,
  spacing: { before: 200, after: 100 },
  children: [new TextRun({ text, font: FONT, size: 24, bold: true })]
});
const p = (text, opts = {}) => new Paragraph({
  spacing: { before: 80, after: 80, line: 360 },
  children: [baseRun(text)],
  ...opts
});
const bullet = (text) => new Paragraph({
  numbering: { reference: "bullets", level: 0 },
  spacing: { before: 40, after: 40, line: 320 },
  children: [baseRun(text)]
});
const num = (text) => new Paragraph({
  numbering: { reference: "numbers", level: 0 },
  spacing: { before: 40, after: 40, line: 320 },
  children: [baseRun(text)]
});
const spacer = () => new Paragraph({ children: [] });

// 表格辅助
const bdr = { style: BorderStyle.SINGLE, size: 1, color: "BBBBBB" };
const borders = { top: bdr, bottom: bdr, left: bdr, right: bdr, insideHorizontal: bdr, insideVertical: bdr };
function cell(text, opts = {}) {
  return new TableCell({
    borders,
    margins: { top: 80, bottom: 80, left: 120, right: 120 },
    shading: opts.shade ? { fill: opts.shade, type: ShadingType.CLEAR } : undefined,
    width: opts.width ? { size: opts.width, type: WidthType.DXA } : undefined,
    children: [new Paragraph({
      spacing: { before: 0, after: 0 },
      children: [new TextRun({ text, font: FONT, size: 22, bold: opts.bold || false })]
    })]
  });
}

const qrPath = path.join(__dirname, 'qr.png');
const qrData = fs.readFileSync(qrPath);

const doc = new Document({
  styles: {
    default: {
      document: {
        run: { font: FONT, size: 24 }
      }
    }
  },
  numbering: {
    config: [
      { reference: "bullets", levels: [{ level: 0, format: LevelFormat.BULLET, text: "\u2022", alignment: AlignmentType.LEFT,
        style: { paragraph: { indent: { left: 720, hanging: 360 } } } }] },
      { reference: "numbers", levels: [{ level: 0, format: LevelFormat.DECIMAL, text: "%1.", alignment: AlignmentType.LEFT,
        style: { paragraph: { indent: { left: 720, hanging: 360 } } } }] }
    ]
  },
  sections: [{
    properties: {
      page: { size: { width: 11906, height: 16838 }, margin: { top: 1440, right: 1440, bottom: 1440, left: 1440 } }
    },
    children: [
      // ==================== 封面标题 ====================
      new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 800, after: 200 },
        children: [new TextRun({ text: "SportSpinner", font: FONT, size: 56, bold: true, color: "8B6F47" })] }),
      new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 0, after: 100 },
        children: [new TextRun({ text: "运动转盘 · 每日打卡 · 惊喜奖励", font: FONT, size: 28, color: "A88960" })] }),
      spacer(),
      new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 0, after: 600 },
        children: [new TextRun({ text: "移动应用开发 · 课程项目报告", font: FONT, size: 22, italics: true, color: "888888" })] }),

      // ==================== 一、项目概述 ====================
      heading1("一、项目概述"),
      heading2("1.1 项目名称"),
      p("SportSpinner（运动转盘）—— 一款帮助用户坚持每日运动、养成健康习惯的轻量级 Web App。"),

      heading2("1.2 项目简介"),
      p("SportSpinner 让用户通过转盘随机选择当日运动项目，完成五次运动后解锁惊喜奖励盒子。配合喝水打卡、健康饮食打卡、零食记录功能，形成完整的一日健康闭环。所有数据保存在浏览器本地（localStorage），无需后端、无需注册登录，即开即用。"),

      heading2("1.3 技术选型"),
      new Table({
        width: { size: 100, type: WidthType.PERCENTAGE },
        columnWidths: [2200, 6800],
        rows: [
          new TableRow({ cantSplit: true, children: [
            cell("模块", { bold: true, shade: "FFF3D6", width: 2200 }),
            cell("技术方案", { bold: true, shade: "FFF3D6", width: 6800 })
          ]}),
          new TableRow({ cantSplit: true, children: [cell("前端框架", { width: 2200 }), cell("原生 HTML + CSS + JavaScript（无框架依赖）", { width: 6800 })] }),
          new TableRow({ cantSplit: true, children: [cell("UI 风格", { width: 2200 }), cell("Material 3 配色体系 + 响应式 Flex 布局", { width: 6800 })] }),
          new TableRow({ cantSplit: true, children: [cell("数据存储", { width: 2200 }), cell("localStorage（按日期分级存储，支持多日累积）", { width: 6800 })] }),
          new TableRow({ cantSplit: true, children: [cell("部署方式", { width: 2200 }), cell("GitHub Pages（gh-pages 分支）", { width: 6800 })] }),
          new TableRow({ cantSplit: true, children: [cell("跨平台", { width: 2200 }), cell("PWA 标准 · iOS Safari + Android Chrome 双端 \"添加到主屏幕\" 即可安装", { width: 6800 })] }),
          new TableRow({ cantSplit: true, children: [cell("动画", { width: 2200 }), cell("CSS transition cubic-bezier 模拟转盘减速", { width: 6800 })] }),
        ]
      }),
      spacer(),

      // ==================== 二、功能清单 ====================
      heading1("二、功能清单"),
      heading2("2.1 页面结构（4 页 + 1 Dialog）"),
      new Table({
        width: { size: 100, type: WidthType.PERCENTAGE },
        columnWidths: [1600, 7400],
        rows: [
          new TableRow({ cantSplit: true, children: [
            cell("页面", { bold: true, shade: "FFF3D6", width: 1600 }),
            cell("功能", { bold: true, shade: "FFF3D6", width: 7400 })
          ]}),
          new TableRow({ cantSplit: true, children: [cell("🏠 首页", { width: 1600 }), cell("转盘选运动 · 计数进度 · 今日日期 · 今日运动记录", { width: 7400 })] }),
          new TableRow({ cantSplit: true, children: [cell("✅ 打卡", { width: 1600 }), cell("💧 喝水 4 杯 · 🍳 三餐点亮 · 🧋 零食奶茶三态按钮 · 今日完成概览", { width: 7400 })] }),
          new TableRow({ cantSplit: true, children: [cell("🎁 盒子", { width: 1600 }), cell("5 个奖励随机散落 · 点击 → \"太棒了！\" 全屏动画 · 点任意处消失", { width: 7400 })] }),
          new TableRow({ cantSplit: true, children: [cell("👤 我的", { width: 1600 }), cell("每日运动记录 · 今日打卡摘要 · ✏️ 修改运动项目 · ✏️ 修改惊喜盒子文字", { width: 7400 })] }),
          new TableRow({ cantSplit: true, children: [cell("Dialog", { width: 1600 }), cell("YesNo 确认弹窗（点转盘后弹出：\"你选中了 🏃 跑步\"）", { width: 7400 })] }),
        ]
      }),
      spacer(),

      heading2("2.2 核心交互流程"),
      num("首页加载 → 显示完整一屏（日期 + 转盘 + 计数 + 导航），转盘静态 5 扇形；"),
      num("点击转盘 → 顺时针旋转约 3 圈（4.5s cubic-bezier 减速曲线）→ 精准停下对准指针；"),
      num("停下后 → 选中扇形 label 变红加粗 + 外圈金色发光；弹出 YesNo Dialog；"),
      num("点 No → Dialog 关闭，转盘重置为静态，可再次点击；"),
      num("点 Yes → 计数 +1 + 写入 localStorage + 运动记录入历史；满 5 次 → 自动跳盒子页；"),
      num("盒子页 → 5 个奖励随机散落（AABB 碰撞检测保证不重叠）；点任意奖励 → \"太棒了！\" 全屏弹跳动画；"),
      num("打卡页 → 喝水/三餐/零食分别点击切换状态，按日期 key 存 localStorage；"),
      num("我的页 → 编辑运动项目（emoji + 名称）或奖励文字 → 保存后转盘实时刷新。"),
      spacer(),

      // ==================== 三、本地存储 ====================
      heading1("三、本地存储实现"),
      heading2("3.1 选型"),
      p("对应 Flutter 课程中 shared_preferences 的用法，本项目使用浏览器 localStorage 实现键值对持久化。项目数据全部保存在用户设备本地，不经过任何服务器，也不需要用户注册账号。"),

      heading2("3.2 数据结构"),
      new Table({
        width: { size: 100, type: WidthType.PERCENTAGE },
        columnWidths: [2400, 3200, 3400],
        rows: [
          new TableRow({ cantSplit: true, children: [
            cell("Key", { bold: true, shade: "FFF3D6", width: 2400 }),
            cell("类型", { bold: true, shade: "FFF3D6", width: 3200 }),
            cell("说明", { bold: true, shade: "FFF3D6", width: 3400 })
          ]}),
          new TableRow({ cantSplit: true, children: [cell("sm_count", { width: 2400 }), cell("int", { width: 3200 }), cell("运动完成计数（0~5）", { width: 3400 })] }),
          new TableRow({ cantSplit: true, children: [cell("sm_history", { width: 2400 }), cell("JSON array", { width: 3200 }), cell("运动历史 [{emoji, name, time}]", { width: 3400 })] }),
          new TableRow({ cantSplit: true, children: [cell("sm_sports", { width: 2400 }), cell("JSON array", { width: 3200 }), cell("5 项可编辑运动 [{emoji, name}]", { width: 3400 })] }),
          new TableRow({ cantSplit: true, children: [cell("sm_rewards", { width: 2400 }), cell("JSON array", { width: 3200 }), cell("5 个可编辑奖励 [{emoji, label}]", { width: 3400 })] }),
          new TableRow({ cantSplit: true, children: [cell("sm_water_YYYY_MM_DD", { width: 2400 }), cell("JSON array", { width: 3200 }), cell("当日 4 杯水状态 [0,1,1,0]", { width: 3400 })] }),
          new TableRow({ cantSplit: true, children: [cell("sm_meals_YYYY_MM_DD", { width: 2400 }), cell("JSON object", { width: 3200 }), cell("当日三餐 {breakfast,lunch,dinner}", { width: 3400 })] }),
          new TableRow({ cantSplit: true, children: [cell("sm_snack_YYYY_MM_DD", { width: 2400 }), cell("string", { width: 3200 }), cell("零食奶茶状态：\"1\"健康 / \"0\"破戒 / null未填", { width: 3400 })] }),
        ]
      }),
      spacer(),

      heading2("3.3 按日期分级的设计理由"),
      bullet("每日打卡数据（喝水、三餐、零食）以当日日期做 key，用户每天打开就是一张全新的空白卡片，无需手动清零；"),
      bullet("日期前缀格式 YYYY_MM_DD，key 自带时间戳，天然支持多日累积（历史打卡不会被覆盖）；"),
      bullet("运动记录和奖励配置不按日期，全局唯一 key，保存用户的长期偏好。"),

      heading2("3.4 数据生命周期"),
      num("DOMContentLoaded 时统一 spGetX 读入成员变量，刷新/重开标签页数据自动恢复；"),
      num("用户交互（点转盘 Yes、点打卡、点保存）实时 spSetX 写入 localStorage；"),
      num("电脑关机、断电、重启不影响——localStorage 真金白银写在浏览器的硬盘目录里（iOS Safari / Android Chrome 各自独立）；"),
      num("满 5 次运动进入盒子页时，count 和 history 自动清零，开启新一轮。"),
      spacer(),

      // ==================== 四、转盘实现 ====================
      heading1("四、转盘技术实现"),
      heading2("4.1 扇形绘制"),
      p("用 CSS conic-gradient 绘制 5 个 72° 扇形，分别对应珊瑚红 / 天蓝 / 翠绿 / 粉红 / 金黄 5 种饱和色，视觉区分度高。"),

      heading2("4.2 旋转与减速"),
      bullet("点击后由 JS 写入目标角度 targetDeg = 360 - (index × 72 + 36) + 3 × 360；"),
      bullet("CSS transition: transform 4.5s cubic-bezier(0.17, 0.67, 0.3, 1) 自动接管，模拟真实转盘逐渐减速的物理感；"),
      bullet("transitionend 事件触发后，计算当前旋转角度 → 算出指向哪个扇形 → 高亮 + Dialog。"),

      heading2("4.3 选中扇形计算"),
      p("从 getComputedStyle(wheel).transform 取 matrix(cosR, sinR, -sinR, cosR, tx, ty)，atan2 得旋转角 R → 指针角度 alpha = ((360 - (R % 360)) % 360) → index = floor(alpha / 72)。"),

      heading2("4.4 响应式尺寸"),
      bullet("JS 在页面加载、resize、orientationchange 时精确计算转盘可用尺寸：min(body剩余高度, 屏幕宽度-32, 280px)；"),
      bullet("5 个 label 的 translate 偏移量 = wheel半径 × 0.72，跟随转盘实际尺寸动态调整；"),
      bullet("极端小屏（如 iPhone SE）也能完整显示一屏，不滚动、不截断。"),
      spacer(),

      // ==================== 五、跨平台安装 ====================
      heading1("五、跨平台安装方式（PWA）"),
      heading2("5.1 为什么用 PWA"),
      p("本项目是纯 HTML + CSS + JS，天然符合 PWA 标准。通过 manifest.webmanifest + meta 标签，iOS Safari 和 Android Chrome 用户都可以\"添加到主屏幕\"获得全屏 App 体验，完全不需要上架 App Store / Google Play，也不需要 $99 开发者账号。"),

      heading2("5.2 iPhone 安装步骤"),
      num("Safari 打开 https://xiexieof-ship-it.github.io/spinmove/；"),
      num("点击底部分享按钮（方框+向上箭头）；"),
      num("滑动找到\"添加到主屏幕\"；"),
      num("桌面出现 🎯 SportSpinner 图标，点击即可全屏打开。"),

      heading2("5.3 Android 安装步骤"),
      num("Chrome 打开同一 URL；"),
      num("右上角菜单 → \"添加到主屏幕\" 或 \"安装应用\"；"),
      num("桌面出现图标，点击全屏打开。"),

      heading2("5.4 桌面 Chrome"),
      num("打开 URL 后，地址栏右侧如果出现\"安装\"图标，点击即可装成桌面 App。"),
      spacer(),

      // ==================== 六、二维码 ====================
      heading1("六、扫码体验"),
      new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 200, after: 200 },
        children: [new TextRun({ text: "用手机扫描下方二维码，立即打开 SportSpinner", font: FONT, size: 24, color: "8B6F47", bold: true })] }),
      new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 100, after: 100 },
        children: [
          new ImageRun({
            type: "png",
            data: qrData,
            transformation: { width: 260, height: 260 },
            altText: { title: "SportSpinner QR", description: "Scan to open SportSpinner", name: "qr" }
          })
        ]
      }),
      new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 0, after: 400 },
        children: [new TextRun({ text: "https://xiexieof-ship-it.github.io/spinmove/", font: FONT, size: 20, italics: true, color: "888888" })] }),

      // ==================== 七、项目地址 ====================
      heading1("七、项目地址"),
      new Table({
        width: { size: 100, type: WidthType.PERCENTAGE },
        columnWidths: [2200, 6800],
        rows: [
          new TableRow({ cantSplit: true, children: [
            cell("项", { bold: true, shade: "FFF3D6", width: 2200 }),
            cell("地址", { bold: true, shade: "FFF3D6", width: 6800 })
          ]}),
          new TableRow({ cantSplit: true, children: [cell("线上地址", { width: 2200 }), cell("https://xiexieof-ship-it.github.io/spinmove/", { width: 6800 })] }),
          new TableRow({ cantSplit: true, children: [cell("GitHub 仓库", { width: 2200 }), cell("https://github.com/xiexieof-ship-it/spinmove", { width: 6800 })] }),
          new TableRow({ cantSplit: true, children: [cell("分支", { width: 2200 }), cell("gh-pages（直接部署）", { width: 6800 })] }),
          new TableRow({ cantSplit: true, children: [cell("数据存储", { width: 2200 }), cell("浏览器 localStorage（设备本地，不上传）", { width: 6800 })] }),
        ]
      }),
      spacer(),
      new Paragraph({ spacing: { before: 600 }, alignment: AlignmentType.CENTER,
        children: [new TextRun({ text: "— 报告完 —", font: FONT, size: 18, color: "BBBBBB", italics: true })] })
    ]
  }]
});

Packer.toBuffer(doc).then(buffer => {
  const out = path.join(__dirname, 'SportSpinner-项目报告.docx');
  fs.writeFileSync(out, buffer);
  console.log('Generated:', out);
});
