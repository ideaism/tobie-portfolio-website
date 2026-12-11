# Content and asset sources

Author: Yucheng Feng / Tobie. User confirmed UP NO.1 is a colleague's account; do not treat its workspace files as the user's. All final Figma source discoveries were read from the Tobie desktop session or known personal project links. No Figma source was edited.

## Personal identity
- ai头像系列: https://www.figma.com/design/qWSYEJeIBKS6cL1oZfwzPC?node-id=7-3 (500×500 avatar, used unchanged).
- Old portfolio biography: https://www.figma.com/design/lfqzkEzhH33yq5kvIkNEqW?node-id=2151-62982. Confirms 冯渝程, email and professional context.
- Local /Users/beijixinfei/eai/Yucheng_Feng_English_CV.pdf for education. No employment date table copied because company/date variants conflict with earlier records. Degree completion is not claimed.

## Qingju
- https://www.figma.com/design/lfqzkEzhH33yq5kvIkNEqW?node-id=2206-19887
- Cover 2206:19923; research 2206:20210; journey 2206:20389; wireframes 2206:20837; reflection 2206:21841.
- Source clearly states the leisure-cycling direction was proposed by the author. Existing project index records user confirmation of research, interview, persona, journey and low-fi scope.
- High fidelity is credited to the team. Historical sample counts use explicit provenance; no causal lift or numerical outcome inferred. User was asked asynchronously about the additional outcome mentioned.
- 两张旅程图出自旧作品集 Figma `lfqzkEzhH33yq5kvIkNEqW` 节点 2206:20455（郭嘉欣）、2206:20518（林小琳），原稿抬头误写成杨志豪那句，2026-11-19 本人在卡 024、026 同意按各自人物重写抬头（`03-qingju/portfolio/figures/src/build_journeys.py`），其余照原稿。

## PlayBook
- Studio: https://www.figma.com/design/XDyOn5545LrSOsCwqUcED7?node-id=5562-28622
- App: https://www.figma.com/design/3IhJOmCVR6WC8mJYbbYLA7?node-id=704-61173
- Existing PDF and playbook-meeting-digest.md / playbook-app-redesign-audit.md / case-study notes used for coherent context. Later confirmed roles take precedence over old inconsistent co-founder wording. Use designer without founder title.
- Studio UX/UI by user; App UX by user, visual UI by another designer.

## Industrial Securities SMT
- https://www.figma.com/design/RXWxFWgHwWEXBBcLQ6LlZB?node-id=0-5802
- Existing exported assets from output/portfolio/assets. SMT overview is the portfolio asset with account identifiers already masked.
- Components, guidelines and maintenance; collaborative business decomposition. No code implementation or measured efficiency claims.
- 2026-11-16 加 8 张图、新开 05 节「界面」（原 05 顺延成 06）。依据：`04-shared/SMT-交接单.md`「本次可合并」一节；这次只合这一节，交接单其余部分（T2–T5、F3 等）没合，事实卡、deck、摘要、01–04 节文字、原 05 节文字都没动。
  - Figma 文件：夜间版 `On3eDCRN7DKUpwuvGjd8rF`「兴业项目-兴业SMT (Copy)」（节点编号和日间版源文件 `RXWxFWgHwWEXBBcLQ6LlZB` 一样）。2026-11-16 导出，1 倍（导出工具最多给节点原尺寸）。原件在 `04-shared/SMT-导图-2026-11-16/`，复制到 `sources/work/smt/`，导出时只压缩成 WebP，没有缩放、没有裁切。
  - `smt/credit-order-panel`：节点 `683:24828`，信用交易下单板 13 个变体，1840×1542，02 节。
  - `smt/level-variants`：节点 `517:54278`，买卖档位 8 个变体（五档 4 个、十档 4 个），1510×842，03 节。
  - `smt/market-components`：节点 `2492:69029`，行情组件全集，3309×4113，03 节，整张放。
  - `smt/screen-asset-home`：节点 `0:1110`「资产总览-展开」，1920×1080，05 节。
  - `smt/screen-main-menu`：节点 `213:5799`，资产首页上展开的主菜单，1920×1080，05 节。
  - `smt/screen-quick-order`：节点 `656:24252`，快速挂单整页，1920×1080，05 节。
  - `smt/screen-basket-order`：节点 `1759:63399`，篮子算法 · 篮子下单，1920×1080，05 节。
  - `smt/screen-grid-strategy`：节点 `1727:54810`，网格策略 · 多档预埋，1920×1080，05 节。
  - 打码：整页 5 张（`smt/screen-*`）的账号和姓名用 `04-shared/SMT-导图-2026-11-16/mask.py` 打了马赛克，网站用的是 `打码/` 文件夹里的版本（`sources/work/smt/` 里文件名带 `-masked`），不是 `原图/` 里同名的未打码文件。组件 3 张上没有账号姓名，用的是 `原图/` 里的。
  - 本人确认：卡 20261115-008（卡上六页是本人画的）、20261115-019（下单板和行情组件算本人范围）、20261116-010（用夜间版）、20261116-014（验收通过，原话「前面正常第九张不放」）。
  - 没放的：日间版下单板（`原图/day-credit-order-panel-683-24828.png`），字段名在日间版里看不见，本人定不放。
  - 05 节正文第一句的依据是卡 20261115-008 第 2 版；第二句（每一页由同一批组件拼成）是 SMT 会话照图写的，本人在卡 20261116-014 上读过。label、caption 照交接单「0 号更新 · 甲″」的表逐字用；英文术语（T+0 arbitrage、pre-set orders、time and sales 等）是 SMT 会话译的。
  - 落点：`cases.py` → `CASES['smt']['sections']` 第 5 项（新）和第 6 项的 label；`figures.py` 新增 `('smt', 2)`、`('smt', 5)`，`('smt', 3)` 后面接两张；`tools/prepare_assets.py` 的 `JOBS` 加 8 行。`prototypes.py`（复刻演示在第 3 节）和 `build.py` 没有改。
- 2026-11-17 新开 06 节「适老化方案」（原 06「交付与反思」顺延成 07，只改 label）。依据：`04-shared/SMT-交接单.md` 第 0 节「本次可合并」；这次只合这一节，交接单其余批次（T2–T5、F3、「我的职责」写宽等）没合。这是同一家公司任职期间给大通证券做的另一个方案，放在 SMT 案例里当一节，不是兴业 SMT 的一部分。
  - 时间、做了什么、结果：`cv-pm/master/冯渝程_产品经理_母版_中文.html` 第 74–77 行；公司英文名 Daton、Shengang 照 `cv-pm/master/Yucheng_Feng_Product_Master_CV_EN.html`。
  - 六条规则和五组图注：Figma 文件 `wJ3RuBonuVd45NDoBHJw4Z`「老年版」的「ppt」页（`81:1605`），画框 `120:1769`（交易首页）、`84:1436`（买入页面）、`84:1458`（三种委托方式）、`84:1810`（持仓页面）、`122:1951`（还款）的说明卡原文，抄在 `04-shared/给本人读-大通适老化一节-验收稿-2026-11-17.md` 最下面。「1.25 倍」出自同一页「总结」的文字图层。
  - 图：本人 2026-11-17 在 Figma 里导出的五张 2 倍图（`04-shared/大通适老化-导出/`），裁切和打码脚本 `04-shared/大通适老化-裁图-2026-11-17/crop.py`。打码三处：交易首页两张的姓名加资金账号、买入原版的股东账号。网站只用 `打码/` 文件夹里的 12 张（不用 `原图裁切/`），复制到 `sources/work/smt/` 时改成英文文件名，导出 WebP 时不缩放、不裁切（最大宽 = 原图宽，质量 88）：
    `01-首页-关怀版` → `smt/daton-home-care`（600×1698）、`01-首页-原版` → `smt/daton-home-standard`（600×1860）、`02-买入-关怀版` → `smt/daton-buy-care`、`02-买入-原版` → `smt/daton-buy-standard`、`03-委托-限价` → `smt/daton-order-limit`、`03-委托-市价` → `smt/daton-order-market`、`03-委托-科创板市价` → `smt/daton-order-star-market`、`04-持仓-关怀版` → `smt/daton-holdings-care`、`04-持仓-关怀版-弹窗` → `smt/daton-holdings-care-sheet`、`04-持仓-原版` → `smt/daton-holdings-standard`、`05-还款-关怀版` → `smt/daton-repay-care`、`05-还款-原版` → `smt/daton-repay-standard`（这十张都是 750×1624）。
  - 本人的结论：卡 20261115-052（放进 SMT 案例）、20261117-005（放 6 页）、20261117-006 和会话原话（不放 PPT 原页，只用手机界面，文字重做）、20261117-013（验收通过；卡上问的数字和玫红圆点留不留没答，按通过的稿子都留）。
  - 落点：`cases.py` → `CASES['smt']['sections']` 第 6 项（新）和第 7 项的 label；`figures.py` 新增 `('smt', 6)` 五条 `phones`；`tools/prepare_assets.py` 的 `JOBS` 加 12 行。`prototypes.py`（smt 只有第 3 节）和 `build.py` 的 `CASE_HERO` 不受节号影响，没有改。
- 2026-11-18 第二批文字 + 新开 06 节「改版前后」（原 06「适老化方案」、07「交付与反思」顺延成 07、08，只改 label；只合到本机，没部署、没推送）。依据：卡 20261118-025（`04-shared/给本人读-SMT第二批文字-2026-11-18.md`）和卡 20261118-028（`04-shared/给本人读-SMT改版前后-2026-11-18.md`），本人都批了；两份重叠的三处（导语、02 节第 2 段、首页卡片简介）以 028 为准（「参与绘制了交易、行情等页面」，照本人在 025 上的批注「交易行情还有其他页面都参与了绘制」）。F3、T3、T4 的中英文照 `04-shared/SMT-交接单-存档-2026-11-17.md` 原文；T2 用 025 附录第 2 条（含「系统上线后，再对照设计稿做还原走查」，本人批注「这个做了」）；「客户方的产品人员」本人在 028 前言里确认保留。中英文逐字用；英文是 SMT 会话译的。
  - 文字落点：`cases.py` → `CASES['smt']`：`deck`；`facts` 的我的职责、协作方式、交付范围三格；01 节加第 3 段（四个问题，照本人旧作品集「旧版分析」页原话，写成「我们归纳了」）；02 节第 1、2 段之间插 T4，第 2 段换成 028 版；03 节第 1 段后插买卖档位一句（「五档或十档」，照线上那张图的标题）；04 节第 1、2 段之间插 T2，第 2 段前加 T3 第一句；新 06 节 title + 三段 text（028 第 3、4 条，第一句是 025 第 3 条）。`build.py` → `PROJECTS` 的 `smt`：`summary` 中英整句换成 028 版。`brief`、`chips` 没动。
  - 图：`04-shared/SMT-改版前后-裁图-2026-11-18/打码/`（裁切和打码见同目录 `说明.md`、`crop.py`、`crop_g2_after_v2.py`；源图是本人旧作品集 Figma 的截图和幻灯片导出，`04-shared/SMT-改版前后-导出-2026-11-18/`）。复制到 `sources/work/smt/` 时改成英文文件名，私有备份同名放 `04-shared/网站原图/work/smt/`（这台电脑 `网站原图.sh save` 跑不了，手动复制的）。导出 WebP 时不缩放、不改色（最大宽 = 原图宽）：
    `G1-旧版整屏` → `old-client-masked.png` → `smt/old-client`（1922×1038，1 倍截图，账号姓名、Windows 水印、「测试」字样已打码），01 节；
    `G4-版面动线示意` → `layout-flow.png` → `smt/layout-flow`（1414×484，幻灯片 2 倍导出），06 节；
    `G2-下单面板-改版前` → `order-panel-before-masked.png` → `smt/order-panel-before`（518×413，1 倍截图，账号姓名已打码），06 节；
    `G2-下单面板-改版后` → `order-panel-after.png` → `smt/order-panel-after`（608×487，从 `G3-快速交易-改版后` 裁的下单板 + 十档，1 倍，框内没有账号姓名），06 节；
    `G3-快速交易-改版前` → `quick-trade-before.png` → `smt/quick-trade-before`（2560×1399，1 倍截图，账户栏是「请选择账户」、订单表为空，没打码），06 节；
    「快速交易 · 改版后」复用 05 节的 `smt/screen-quick-order`（Figma 节点 `656:24252` 打码版），没有新文件。`打码/G3-快速交易-改版后.png` 这次没用；它和线上那张是同一页，程序比过大部分一样、有少量不同，没逐处查。
  - 图的落点：`figures.py` 新增 `('smt', 1)` 一条 `image`、新 `('smt', 6)` 四条（`image` 动线图；`phones` 两格 `whole` 放下单面板前后；`image` 快速交易前、后各一条）；原 `('smt', 6)` 改键为 `('smt', 7)`，内容没动。下单面板两张比正文栏窄，`image` 会被 `.frame img{width:100%}` 放大，所以放进 `phones` 的 `whole`（显示宽度上限 = 原图宽，不套竖屏框、不带 `screen` 类），没加新 CSS。`tools/prepare_assets.py` 的 `JOBS` 加 5 行。`prototypes.py`（smt 只有第 3 节）和 `build.py` 的 `CASE_HERO` 不带节号，没有改。

- 2026-11-18 拆成两个 tab（卡 030 选 A；只合到本机，没部署、没推送）。依据：`04-shared/给本人读-大通tab新句子-2026-11-18.md`，文字照发布会话收到的定稿逐字用（事实卡第三格是「我的职责：适老化提案 · 组件搭建」，不是稿子里的「平台」那格）。
  - 兴业那个 tab：`brief` 第三行删掉大通那句；07 节「适老化方案」整节挪走，原 08「交付与反思」改成 07（只改 label）。首页卡片（`build.py` 的 `PROJECTS` smt 简介和标签）没动。
  - 大通那个 tab：`cases.py` → `CASES['smt']['tabs']` 第 2 项（`id` `daton`）：title、deck、brief、facts 新写；01 节「六条规则」= 原 07 节的六段规则原文，原 07 节第一段并进 deck（前面加公司名），最后一段原话做 brief 第三行。`figures.py` 的 `('smt', 7)` 改键成 `('daton', 1)`，五组图没动。
  - 页面：`build.py` 抽出 `case_layout()`，`case_page()` 读 `tabs`；`dist/styles.css` 加 `.case-tabs`；`dist/site.js` 加 tab 切换，目录高亮跳过藏起来的 tab。`prototypes.py`（smt 复刻在第 3 节）和 `CASE_HERO` 不受影响，没有改。

## Commons Fridge
- https://www.figma.com/design/lx9WbYRybWceTemdXVkoJj?node-id=190-148
- Final 23-page landscape submission in 毕业设计/最终交付/06-正式提交包-Final-Submission/03-补充材料-Optional-Supporting.
- Figures are exports from the submitted document. Habit interviews and researcher demonstration are explicitly distinct from participant testing. v1.7 uses browser-local example records; no multi-user synchronisation claimed.

## School and application exploration
Reviewed all four CDU project PDFs, EAI CV and Wuhan mapping, plus the graduation submission.
- CDU CCTV: /Users/beijixinfei/cdu/project2/project2.pdf. Live prototype linked as shown in source.
- CDU Quantified Self: /Users/beijixinfei/cdu/project3/Frame 69.pdf and slide/p3-slide-07.png. WeChat mood counts not republished; focus on design method.
- EAI Jianghan Road: /Users/beijixinfei/eai/project1-material/wuhan mapping.pdf. Source PDF copied as readable supporting artifact, rendered cover used on homepage.
- Native Figma Tobie session: communication design 42 (the university of Southampton), team 1529429636816422389, Team project folder 420920556. Files observed: wuhan mapping; collect, define,understand; project2; output; 共享单车项目; 基于IDS的数字孪生医疗餐饮体系; ar相关; 脑机接口, plus reference material.
- 共享单车项目 file 3Lmu2yG7oAKiIxxIMkOWie is a distinct application study, not automatically the commercial Qingju growth-system case. Kept separate to avoid conflating projects.

Existing 27-page portfolio PDF is offered as a companion download; it is not represented as identical to the website selection.

## Original PlayBook motion — 2026-09-19
- Old portfolio: https://www.figma.com/design/lfqzkEzhH33yq5kvIkNEqW
- 2159:24200 创建合成配方1: original GIF, 369 frames, 12.31 seconds.
- 2159:24203 查看物品 2: original GIF, 1216 frames, 20.27 seconds; also represented by VIDEO node 2136:29465.
- 2159:24207 评论1: original GIF, 367 frames, 12.23 seconds.
- Source GIF bytes downloaded through Figma asset tool. Web MP4 versions transcode the original recordings with no new animation/content. Silent source clips. Three-frame inspection confirms the respective recipe creation, item detail/relationship and contextual comment flows.
- User confirms one PlayBook demonstration was made in ProtoPie; tool metadata alone cannot identify which clip, so individual clip tool attribution is not invented.
- New inline browser demos are retrospective, operable explanations of the documented design rules; historical design authorship/launch boundaries remain unchanged.

## 2026-11-15：两张手机截图换成 2 倍原稿，SMT 公司名
起因是走查报告 `04-shared/qa/walkthrough/2026-10-27-browser.md` 第 4、5 条（图被放大显示）。只换分辨率，画面内容没有变：新图缩回原尺寸后和旧图逐像素比较，平均差异分别是 1.2 和 3.1（满分 255），差在缩放的边缘。
- `playbook/app-home`：App UX 文件 `3IhJOmCVR6WC8mJYbbYLA7`，节点 `704:52540`「首页/每日任务(完成未领取）」，390 × 1617，按 2 倍导出为 780 × 3234。原图 `sources/work/playbook/app-home@2x.png`。
- `qingju/team-memory`：旧作品集文件 `lfqzkEzhH33yq5kvIkNEqW`，节点 `2206:21339`「iPhone 11 Pro / X - 1」（骑行回忆 + 引导浮层），400 × 866，按 2 倍导出为 800 × 1733。里面的界面截图是团队高保真的位图，原始宽度 750，所以不是严格的 2 倍清晰度。原图 `sources/work/qingju/team-memory@2x.png`。
- `playbook/early-ui`（走查第 3 条，左右各裁约 2%）没有动：它是另一位设计师的 390 × 812 整屏，换成 390 × 844 等于改别人的稿子。
- SMT 公司名：按 `04-shared/CLAUDE.md` 小改动第 2 条，「优品财富 / Youpin Wealth」改为「武汉优品楚鼎科技有限公司 / Wuhan Youpin Chuding Technology」（英文写法取自 `cv-pm/master/` 英文简历）。
- 分享卡片 `dist/assets/share-zh.jpg`、`share-en.jpg`：由 `tools/share-card.html` 截图得到，只用了首页已有的标题和自画像。

## 2026-11-15：Commons Fridge 加八页提交稿原页，新增第 03 节
- 来源：最终提交稿 `03_The-Commons-Fridge__Landscape-EN__23pp.pdf`（私有仓库 `04-shared/外部原件/毕业设计/最终交付/06-正式提交包-Final-Submission/03-补充材料-Optional-Supporting/`），23 页横版，842 × 595 pt。
- 用到的页：L02（推导链）、L04（四个画像）、L08（情绪曲线）、L09（九种失效）、L10（失效点对功能）、L15（否掉出图的理由）、L16（四轮修改）、L19（没跑的比较测试）。
- 处理：PyMuPDF 按 2.6 倍渲染成 PNG，裁掉 560 pt 以下的页脚和四周空白，内容没有改。原图 `sources/work/fridge/sub-L02-chain.png` 等八张，导出为 `fridge/sub-*`（最宽 2000）。
- 新增的正文（第 03 节两段和注释、第 05 节一段）和八条图注都是这八页原文的转述或翻译，没有加新事实。「没有一项经过参与者测试」「前两轮被直接否掉」「获批的伦理路线只覆盖关于已有习惯的访谈」分别出自 L10、L16、L19。
- 没用的：三次转向、刻意没做的三件事、v0.9 版本对照。它们只在 Figma 内部整理页（`lx9WbYRybWceTemdXVkoJj` 的 01、05 页）和竖版草稿里，最终提交稿里没有，等本人确认后再定。
- `figures.py` 的 `PROV` 新增一个标签 `submission`（提交稿原页 / Submitted page）。

## PlayBook Studio · 三段录屏的可操作演示（2026-11-15）

> 这一版已被 2026-11-16 的重做替换（见本文件最后一节）。下面的记录留作当时的依据。

- 画面：`sources/playbook-video/recipe.gif`（15 帧）、`items.gif`（4 帧）、`comments.gif`（4 帧），帧号写在 `tools/extract_playbook_frames.py`；导出为 `dist/assets/work/playbook/live-*.webp`，1440×810。每一屏都是录屏里的一帧，没有合成。
- 依据：本人 2026-11-15 在审核卡 20261115-033 上的意见：给投资人演示的 ProtoPie 原型还在，但会员过期；希望用 Claude 把当年视频里的交互在网页里补一遍。
- 事实边界：拖动、点击、框选是 2026 年为作品集加的，不是当年的交付物。配方编辑和物品交互不新增任何状态。评论演示里访客自己拖框时出现的选框、回复框、圆点是按原稿复刻的部件（回复框裁自 `comments.gif` 第 144 帧，圆点颜色 `#486CFF` 取自第 352 帧），位置和文字随访客的操作变化；窄屏上不提供自己拖框，只按录屏那一处走。
- 画面里的 Lofi Girl 图和名字：本人在审核卡 20261115-031 上选了「可以直接用」。

## PlayBook Studio · 三个演示用代码重做（2026-11-16）

- 依据：本人在审核卡 20261115-057 上打回了逐帧版，原话：「体验太差了呀，这个就是不用按照我完全的我的那一种定死的交互来，然后然后也是可以来回滑动的，就是去设定一个边界就好了。现在直接用代码完成的话，这些东西就不太有所谓吧，就我觉得现在的体验，那还不如像之前一样直接放视频呢。」据此改了 `docs/design-system.md` 第 5 节规则 8。
- 性质：三个演示都是 2026 年按原稿和当年录屏用代码重做的，不是当年的交付物。每个演示的画框标签和底部来源说明都写明了这一点。三段原始录屏仍在演示下方。
- 界面从哪里来：
  - 配方编辑：物品库、标题栏、底部工具栏是 `recipe.gif` 第 132 帧（`live-recipe-03`，空画布）；八样物品的图标从同一帧裁出，去掉周围的底色（`sources/work/playbook-live/parts/recipe-icons.png` → `live-recipe-icons`）；三个栏、物品卡片、And / Or、概率条按这一帧和第 366 帧量出的尺寸和颜色用代码画。Output 栏随组数变宽（264 / 392 / 592 / 1000 像素）是照录屏第 132、168、184、276 帧量的。
  - 物品与关系网：整页是 `items.gif` 第 240、520、800 帧（`live-items-01/02/03`）；关系网里的七件物品从第 520、800 帧裁成圆片（`parts/items-nodes.png` → `live-items-nodes`）；连线按画面里的方向和红蓝两色重画。第 240 帧和第 800 帧里各有一个 ProtoPie 的触点圆圈（录屏时的鼠标），分别用页面底色和第 520 帧的同一位置盖掉了。
  - 评论：底图是 `comments.gif` 第 0 帧（`live-comments-00`）；回复框和头像裁自第 144 帧（`live-comments-01`）；选框、圆点、气泡按第 144、268 帧复刻，圆点颜色 `#486CFF`。
- 重做时定的、原稿里看不出来的（都写在各演示的来源说明里）：
  - 配方：上限 Require 3 样、Optional 2 样、Output 3 组、每组 3 样；同一样物品在材料一边或产出一边各只放一次；多样物品的一组一律上下排（录屏里电池和增压器那一组是左右排）；概率每次加减 5%；Key 和 Crates 在录屏里没当过产出，放进 Output 时默认 100%，其余六样用录屏里的数（100 / 10 / 10 / 10 / 80 / 20）；拖回物品库等于拿掉；画面下方的按钮和「读作」那一行。一打开是录屏进行到一半的样子（宝箱、钥匙；手柄 And 两种颜料）。
  - 物品：关系网里的物品可以拖、可以点着走到另一件；一打开就是纸鹤的详情；带青色圈的两件是有详情的。
  - 评论：最多 5 个标记、一条最多 60 个字；圆点可以拖；只点一下（不拖框）也能留评论；画面下方的清单。
- 事实边界：
  - 原稿只给纸鹤和红耳机画了详情，其余 32 件物品没有数据，点了只提示，没有编。
  - 红耳机的关系网在第 800 帧最下面还露出一条蓝线和半件物品，看不清是什么，没有画。
  - 红线、蓝线各自代表什么，录屏里没有图例，页面上没有解释。
  - 条件栏（Condition）、底部工具栏、Upload 在这段录屏里没有用到，演示里只照原样摆着，点了会说明。
  - 录屏里发出评论以后右边的留言栏没有新增条目，演示里也没有改它。
  - 画布上重画的文字用访客设备上的字体（原稿是一款圆体，网站没有内嵌它），字形和录屏画面里的略有差别。
- 窄屏（画面窄于 620 像素）：配方换成上下排（物品库、Input、Condition、Output），不再用录屏画面做底；物品和评论演示把录屏画面放大，只看其中一块。这是为手机做的排法，不是原稿的布局。
- 不再用到的画面：`live-recipe-00/01/02`、`live-recipe-04` 到 `live-recipe-14`（其中 `-08` 留作没有 JavaScript 时的静态图）、`live-items-00`、`live-comments-02/03`（`-02` 留作静态图）。文件都还在，没有删。
- 画面里的 Lofi Girl 图和名字：沿用审核卡 20261115-031 上「可以直接用」的决定。

## 2026-11-16 第一批合并：青桔、PlayBook 已定的文字（本人在审核卡上的结论）

青桔
- 职责写「提出休闲骑行方向；参与调研与访谈」，英文不用 Led：卡 20261115-038（研究是一起做的）。
- 「2021 · 2 个月 · 4 人团队」：卡 20261115-045；旁证是旧目录页（Figma 2206:19888）和证书上的四位作者。
- 奖项：证书 `03-qingju/portfolio/evidence/award-certificate-card039.jpg`（卡 20261115-039）。知群中国产品设计大赛，青桔单车用户成长体系赛段，最佳方案奖，四位作者。证书上没有年份、「金奖」「学生组」，这些不写；英文奖名是译名。
- 实地观察地点是藏龙岛湿地公园，2021-05-09 18:00–19:30：卡 20261115-043；Figma 2206:20149 / 2206:20163 的文字层。
- 「约九成」的分母是 85 份有效问卷：卡 20261115-041，本人 2026 年回忆；原稿（Figma 2206:20210）只写 90%，原始问卷未核实。不写 77 份、90.6%。
- 低保真界面里的数字是原型占位（Figma 2206:20837）。
- `qingju/team-route`：原图 `sources/work/qingju/team-route-2021.png`（由 `qingju-final.png` 换底得来），1200×867，团队高保真；按原比例完整显示（卡 20261115-042）。Figma 节点应为 2206:21317，未回 Figma 核对。2026-11-18：原稿底色换成 #F6F8F6（卡 20261118-003），脚本 03-qingju/portfolio/figures/src/crop_team_hifi.py。

PlayBook
- 手机端改版从 2023 年 10 月下旬开始、做了三到四周：卡 20261115-009；内容清单第 1 条；两份会议逐字稿的文件名（2023-10-21、2023-10-23）。
- 「演示原型用于路演，项目已获得投资」：卡 20261115-051；`cv-pm/master` 中英文母版；`02-playbook/case-study/playbook-case-study-notes.md`。不写金额、轮次、时间、投资方。
- `playbook/studio-campaign`：Figma 导出时没有裁到画框（1464×966，带灰边，内容溢出），2026-11-16 在 `tools/prepare_assets.py` 的 `CROP` 里裁到 1440×810 的画框，画面内容没改。


## 2026-11-16：四个案例加开头摘要，页面上的声明句删掉

- 依据：本人 2026-11-16 定的写法（根 `CLAUDE.md`「通用」：往强里写，不写防御句；审核卡 20261116-007），和改稿方案第二版（审核卡 20261116-006，本人在会话里说「两样都做」）。
- 新增：每个案例标题下面三行摘要（问题 / 我的关键决定 / 结果），数据在 `cases.py` 的 `brief`，模板在 `build.py`，样式 `.case-brief`。摘要的句子都取自各案例已有的正文，只有下面一条是新写上页面的事实。
- 新写上页面的事实：兴业 SMT「参与兴业证券 SMT 5.0 交易系统改造，已开发上线」。来源：`cv-pm/master/` 中文母版；根 `CLAUDE.md` 和 `04-shared/CLAUDE.md` 的 SMT 一节（“已开发上线（CV 记载）”）。
- 没写上页面、等交接单的：Commons Fridge 在合租里试用（本人在卡 20261115-012 上答：2026-09-15 告知五位室友，19、20 日有人使用）。是哪个版本、总人数怎么算，冰箱交接单还没定（`01-commons-fridge/portfolio/handoff.md` 第 6 节那一项没勾）。
- 从页面上拿掉、但事实没有变的（留在这里备查，被问到如实说）：
  - 青桔：11 位访谈、128 份回收、85 份有效、“约九成”都来自当年的项目记录；原始问卷和访谈记录没有找到；“约九成”的分母 85 是本人 2026 年回忆（卡 20261115-041）。实地观察只去了一次，没有计数；“产品在休闲场景缺少引导”是团队当时的推断。低保真和团队高保真里的数字是占位内容。高保真是团队做的。方案没有上线，没有前后对比。
  - PlayBook：App 的视觉 UI 是另一位设计师做的；团队变动后项目没有完成全面开发交付；融资是公司层面的进展。App 合成流程里的热点是作品集加的，没有新增状态。三个用代码重做的演示里哪些是重画的、哪些规矩是重做时定的，见上面「三个演示用代码重做（2026-11-16）」一节。
  - 兴业 SMT：本人不负责软件开发；没有工时统计，没有效率数字；复刻的表格不连接账户或行情，搜索框只有外观。
  - Commons Fridge：五场访谈研究的是生活习惯；冰箱前的照片是研究者演示；提交时没有参与者用过原型，比较测试的材料备好了但没有执行（获批的伦理路线只覆盖关于已有习惯的访谈）。原型的共享视图用单个浏览器里的示例记录，不做跨设备同步。画像里的人像是示意插画，年龄、职业是情境假设。
- 版本：第 06 节正文改成「提交时的功能原型 v1.7……下面嵌入的是展览期更新的 v1.8」，两个版本号都没有改。
- 第 06 节标题从「一条能运行的路径，一组明确的证据边界。」改成「从碰一下冰箱门，到确认一个计划。」

封面换成成品界面（2026-11-16，本人定：封面可以用团队的资料，不一定用线框图）
- 青桔封面三块：`qingju/hifi-map`、`qingju/hifi-route`、`qingju/hifi-chests`，都裁自旧作品集文件 `lfqzkEzhH33yq5kvIkNEqW` 节点 `2206:20841`（2021 年方案展示页，原尺寸 1920 × 4980）的导出图。裁切范围：地图 (100,1270)–(900,2230)，路线讨论圈 (130,3860)–(925,4800)，宝箱 (930,1960)–(1820,2200)。封面底色 #404040 取自原稿。界面是团队高保真。原图 `sources/work/qingju-hifi/`，私有备份 `04-shared/网站原图/work/qingju-hifi/`。
- PlayBook 封面：`playbook/studio-campaign`（Studio 活动页，本人做的）+ `playbook/team-mission`、`playbook/team-home`（App 成品界面，团队做的），封面里两屏 App 各只显示第一屏（按 390:844 从顶部裁）。原来的 `playbook/studio-editor` 和 `playbook/app-craft-ready` 不再用作封面，正文里照旧。
- 封面标签：青桔「青桔 · 寻宝地图与路线讨论圈 · 2021」，PlayBook「PlayBook · Studio 活动页 + App 首页与任务页」。

## 2026-11-16：青桔新增第 07 节「2026 复盘」

- 依据：`03-qingju/portfolio/handoff.md` 第 2 节「新增 07」；本人在审核卡 20261116-004 上读过并通过，2026-11-16 在青桔会话里说「先合 07 节复盘」。交接单整体还是 draft，这次只合这一节，其他条目没动。
- 性质：07 节是本人 2026 年的回看判断，不含当年数据或效果数据。label 和标题里说明是 2026 年的回看，正文四段不带「2026 判断 ·」前缀（根 `CLAUDE.md`「通用」）。
- 第 4 段按本人在卡 20261116-004 上的批注改短，只留「没有请骑行者试用，低保真流程只在团队内部测过」；这句只有本人的话为据，没有记录。
- 提到的当年触点出自旧作品集 Figma `lfqzkEzhH33yq5kvIkNEqW`：`2206:20028`（定义活跃用户：试用、体验、习惯、分享四个阶段）、`2206:20579`（成长体系构建：入口 / 成长形式 / 出口）、`2206:20709`（电梯宣言与用户流程）、`2206:20841`（首页 banner、地图类型、寻宝地图、路线讨论圈）、`2206:21324`（骑行回忆）、`2206:21364`（合并记录、线下店铺、宝箱随机掉落、金银铜宝箱升级）。文字层摘录在 `03-qingju/research/ux-fit-2026-09-19/figma-evidence-1.json`。
- 落点：`cases.py` → `CASES['qingju']['sections']` 第 7 项，接在 06 之后；06 仍是 outcome 节，07 不加 `outcome`，没有图，`figures.py`、`prototypes.py` 没有改。
- 07 节的两张图（2026-11-16 加，卡 20261116-012：本人写「内容可以但是感觉可以加一些图表说明」，随后在青桔会话里说「做这两张」；交接单「07 节的两张图」一小节，交接单整体还是 draft，这次只加这两张图）：
  - 指标树 `qingju/retro-metric-tree-zh`、`-en`：原图 `03-qingju/portfolio/figures/retro-metric-tree-zh.png`、`-en.png`（2800×2136）。
  - 奖励时机实验 `qingju/retro-experiment-zh`、`-en`：原图 `03-qingju/portfolio/figures/retro-experiment-zh.png`、`-en.png`（2800×1488）。
  - 四张都由 `03-qingju/portfolio/figures/src/build_retro.mjs` 生成（HTML 排版，无头浏览器按 2 倍截图），2026-11-16。是 2026 年新画的图，不是当年的原稿。图里的内容只来自 07 节正文（四个阶段和三个数、三组触点出自段 1，保留 / 砍掉出自段 2，分组、主指标、成本出自段 3），没有新增事实和数字。
  - 复制到 `sources/work/qingju/`，导出成 1920×1465 和 1920×1020（正文栏 936 的 2 倍），只缩放和压缩，没有裁切。中文页取 `src`，英文页取 `src_en`。
  - 底色（2026-11-16 傍晚改）：四张原图重新生成，底色从白色改成网站页面底色 `#ECF0ED`（`--canvas`），只有方框是白的；内容、尺寸、文件名没变。原因是本人看过白底版，原话「在绿色页面上突然的白色有点突兀，内容没问题」（交接单「07 节的两张图」里「底色」一条）。新原图覆盖 `sources/work/qingju/` 里的同名文件，导出参数不变（宽 1920、质量 86）；导出后的 webp 四角实测 `#ECF1ED` / `#EDF0ED`（有损压缩差 1 级）。这两张图的图框跟着改成平铺：`figures.py` 条目加 `'bg': '#ECF0ED', 'flat': True`，`build.py` 的 `figure_html` 新增可选键 `flat`（给该图框加内联 `box-shadow:none`），没有白底、描边和投影；别的图框没有动，`styles.css` 没有改。label、alt、caption、来源标签、顺序、07 节文字都没动。
  - 来源标签：`figures.py` 的 `PROV` 新增键 `retro`（2026 复盘图 / 2026 diagram），两张图都用它。`figures.py` 新增 `('qingju', 7)`，先指标树、后实验。07 节文字没有动。交接单给的 `alt` 记在条目上，`build.py` 现在不读 `alt` 键（见下面 PlayBook 第二批一节「没接上的」那条），替代文字用的是 `label`。

## 2026-11-16：PlayBook 第二批文字（6 节变 8 节、三个决策块、动线图、奖励弹窗显示）

- 依据：`02-playbook/portfolio/handoff.md` 第 0a 节「本批交付：第二批文字」（2026-11-16 定稿，`status: ready` 只指这一节）。本人 2026-11-16 在会话里说「先合文字」。只合到本机预览，没有部署；合进网站以后本人还要细看一遍（卡 20261115-036），验收卡由 playbook agent 提。0a 没列的（交易市场一节、废案对比图、功能架构图、AI 回看小节、便签引句）这一次没合。
- 节号：新增 02「用户与动线」、07「收藏与展示」；原 02–06 顺延为 03、04、05、06、08。同步改了 `figures.py` 的 `('playbook', n)` 键（3→4、4→5、5→6、6→8）、`prototypes.py` 的 `section_demo`（Studio 导览 + 三段演示 + 录屏 2→3，合成点击流 3→4）、`tests/test_prototypes.py` 里取 Studio 那一节的节号。
- 新 02 节第 1、3 段：需求原文 FigJam `bGkaqSo1p0WEagLrWU3eL3` 节点 `1:111`「PlayBook Feature List」、`2:115`「PlayBook User Flow and Views」（客户方撰写）；App UX `3IhJOmCVR6WC8mJYbbYLA7` 首页 `704:52105`、任务 `704:61172`、合成 `704:61173`、以物换物 `704:61174`、个人主页 `704:55397`。
- 新 02 节第 2 段、三张画像卡：卡 20261115-024（画像是当年项目里做的一步，聊过以后凭印象整理）、025（和一些看虚拟主播的观众非正式聊过，人数没有记录）、036（本人读过）。卡片文字是 2026 年按本人口述重写的，当年画像的原件没找到。创作者一侧来自客户方与创作者及其公司的沟通：内容清单第 3 条。这些只记在这里，不上页面；页面不写聊过几位，也不写成调研得出。
- 新 02 节注释（冷启动）：会议一 00:32:14–00:33:48。
- 动线图 `playbook/flow-before-after-zh`、`-en`：原图 `02-playbook/portfolio/figures/flow-before-after-zh.png`、`-en.png`（2800×2980），由 `02-playbook/portfolio/figures/src/build_flow.py` 生成，2026-10-27 重画；上半按 FigJam `2:115` 重画，本人答可以放（卡 20261116-001 第 2 版）。复制到 `sources/work/playbook/`，导出成 1920×2043（正文栏 936 的 2 倍），只缩放和压缩，没有裁切。中文页取 `src`，英文页取 `src_en`。来源标签用「原稿对比」。
- 决策一（04 节）：会议一 01:03:13–01:06:51、01:08:08–01:08:46；会议二 00:05:40–00:08:35；废案 UX `656:15668`；UX 合成 `704:61173`；快速合成当年只画了两个静态状态（卡 20261115-023），页面不写动效；以物换物评审过并保留（卡 20261115-029）。
- 决策二（06 节）：会议一 00:33:56–00:35:26、00:40:08、00:43:17–00:44:28、00:51:34–00:53:50；UX `704:52105`、`704:61172`。
- 决策三、新 07 节：会议一 00:31:36–00:33:48、01:06:46–01:06:51、01:10:38–01:10:52；废案 UX 首页 `655:12599`；UX 个人主页 `704:55397`；UI `366:25318` / `191:3974`。07 节这一批没有图，展示柜状态图在 playbook agent 的待导出清单里。
- 08 节第 1 段「方案已交付开发」、第 3、4 段（本人的反思）：卡 20261115-037 本人的五条文件批注（2026-11-16 01:32），原文在交接单 6a。原话里的「哈希值」例子中文版不写，用了「名称过长」。原第 3 段「下一步，我会围绕一条配方做两端测试……」是 agent 早先起的，已拿掉。NIJISANJI 这一批不写。
- 三个决策整体：本人读过草稿（卡 20261115-036，2026-11-16 01:33）。会议一 = `02-playbook/meetings/transcripts/20231021135044-冯渝程预定的会议-逐字稿文本-1.pdf`，会议二 = `02-playbook/meetings/transcripts/20231023015703-冯渝程预定的会议-逐字稿文本-1.pdf`，时间戳是逐字稿里的时间。页面上客户方人员只写「客户方产品负责人 / the client’s product lead」。
- 决策块的做法：`cases.py` 的 section 上加可选键 `decision`（四行，每行 `[zh, en]`），`build.py` 渲染成 `<dl class="case-brief case-decision">`，放在正文之后、注释卡和图之前；行名在 `build.py` 的 `DECISION_LABELS`。交接单旧表里的「依据」一列不上页面，就是上面这几条。
- 奖励弹窗 `playbook/app-reward`（卡 20261115-026 选 B）：330×453 的弹窗局部，不是整屏。从手机条的 `items` 挪到新的 `partials`：不加 `screen` 类，按原比例完整显示，显示宽度上限就是原图宽度 330，不带放大按钮（桌面上已经是原图大小）。手机（520 以下）这条手机条不左右滑，改成上下排，两张图都能一眼看全。原图没有换，还是 330 宽；2 倍原图以后由 playbook agent 从 Figma 导出再换。走查静态检查（`04-shared/tools/walkthrough/check_figures.py`）只看 `items`，所以这张图它不再检查；实际显示尺寸是在浏览器里量的。
- 没接上的：`figures.py` 里动线图的 `alt`（交接单给了中英文）照青桔三张图的写法记在条目上，但 `build.py` 现在不读 `alt` 键，图片的替代文字用的还是 `label`。接上会同时改到青桔页面的替代文字，这一次没动。

## 2026-11-16 晚：青桔项目背景 + 01、04 节文字（交接单 2f）

- 依据：`03-qingju/portfolio/handoff.md`「2f. 2026-11-16 晚定稿：项目背景 + 五页的文字」；本人 2026-11-16 在青桔会话里说「合这两处」。交接单整体还是 draft，这次只合 2f 这一小节；2d 的旧草稿没有用。
- 项目背景：卡 20261116-002 本人选 B「维持：商业委托」（可以点名青桔（滴滴）是卡 20261115-040）。事实卡第 1 格改为「青桔（滴滴）商业委托 · 训练营结项」/ “Commercial brief from Qingju (DiDi) · Programme capstone”。案例页标题上方的小字和首页卡片那一行不是从 facts 取的，用的是 `build.py` 里 `PROJECTS` 青桔一项的 `type`，一并改成同一句。
- 归属：卡 20261115-044 第 2 版，本人答「五页都是不过我们经过了讨论」。事实卡「我的职责」加上问题拆解、用户流程；01 节第 1 段第二句主语从「团队」换成「我」。
- 01 节新增段（把“活跃”拆成四个阶段、通勤与休闲的判断）：旧作品集 Figma `lfqzkEzhH33yq5kvIkNEqW` 节点 `2206:19940`（问题拆解）、`2206:20028`（定义活跃用户）。
- 04 节新增第 1 段（观点陈述、“我们如何”、四个维度、五个方向、入口 → 成长形式 → 出口）：节点 `2206:20579`。这一页只核了文字层（`03-qingju/research/ux-fit-2026-09-19/figma-evidence-1.json`），没看图；五个方案原文是「设置宝藏地图、设置宝箱系统、开设路线讨论圈、骑行回忆功能、简化记录」。
- 04 节低保真一段开头加的一句（先画流程图）：节点 `2206:20709`（用户流程）。
- 落点：`cases.py` → `CASES['qingju']` 的 `facts` 第 1、2 格，`sections` 第 1 项（01）和第 4 项（04）的 `text`；`build.py` → `PROJECTS` 青桔的 `type`。
- 没动的：顶部三行摘要（brief）、标题、其他节、所有图和图注，`figures.py`、`prototypes.py`。带 74.8%、118.7% 的「核心使用场景」图没上（交接单记：分母对不上 85 或 128，等配图那一批再和本人确认）。

## 2026-11-16：PlayBook 第三批配图和新 08 节「交易与交换」（8 节变 9 节）

- 依据：`02-playbook/portfolio/handoff.md` 第 0b 节「本批交付：第三批配图和『交易与交换』一节」。本人 2026-11-16 在会话里说「先出图」。只合到本机预览，没有部署；验收卡由 playbook agent 提。
- 图都在 `02-playbook/portfolio/figures/`，2026-11-16 从 Figma 导出后切出来的，只切、没改内容；切法在 `02-playbook/portfolio/figures/src/build_batch3.py`，导出的原图在 `figures/src/figma-1x/`、`figma-2x/`。16 张复制到 `sources/work/playbook/`，在 `tools/prepare_assets.py` 登记，只缩放和压缩，没有再裁。
- 节号：新增 08「交易与交换」，原 08「交付与反思」顺延为 09；`figures.py` 的 `('playbook', 8)` 改成 `('playbook', 9)`，新增 `('playbook', 7)`、`('playbook', 8)`。`prototypes.py` 里按节号匹配的演示在 03、04 节，没有变。
- `playbook/app-furnace-draft`（04 节，熔炉废案稿）：App UX `3IhJOmCVR6WC8mJYbbYLA7` 废案页，画框 `656:15668`「Inventory View (Global)」，2 倍导出（780×2160）。本人画的（卡 20261115-022）。
- `playbook/app-reward`（06 节，换成 2 倍图 660×906）、`playbook/app-home-events-only`（06 节，780×2658）：同文件分区 `704:52105`（首页状态组）2 倍导出后切出；分区里各画框的节点号没有逐个查。原来 330 宽的 `04-shared/output/portfolio/assets/app-reward.png` 不再用，文件还在。「领取之后：每日任务离开首页」这个小标是 playbook agent 看图定的，等本人在验收卡上确认。
- `playbook/app-showcase-empty`、`-pick`、`-filled`、`-visitor`（07 节）：同文件分区 `704:55397`（个人主页与展示柜）2 倍导出后切出。
- `playbook/app-market-home`、`-listings`、`-trend`、`-buy-confirm`，`playbook/app-barter-market`、`-request`、`-consume`、`-received`（08 节）：同文件分区 `704:61174`（交易市场与以物换物）1 倍截图后切出（390 宽，2 倍图以后再换）。评审过并保留（卡 20261115-029）；中文版可以放挂单和价格走势（卡 20261115-030）。
- `playbook/feature-map`（02 节）：旧作品集 `lfqzkEzhH33yq5kvIkNEqW` 节点 `2234:20235`，2024 年秋整理作品集时画的（卡 20261115-032），不是当年的交付物；页面图注只写「2024 年秋整理」。图里的字是中文，中英文页用同一张。来源标签用「研究材料」。
- 新 08 节文字：「约 27 屏」出自 `04-shared/figma-盘点-2026-11-15/figma-盘点-playbook.md` 第 25 条；第 2 段两条确认规则是线框里看得到的（`app-market-buy-confirm`、`app-barter-request`）；第 3 段：卡 20261115-029。**这三段是 playbook agent 2026-11-16 新起草的，本人还没读过**，等验收卡。页面不写交易功能已上线或有人用过。
- 导出日期都是 2026-11-16。
- 显示上的处理（`build.py` 的 `figure_html`、`figures.py`）：
  - 熔炉废案稿是 390×1080 的长屏，熔炉在最底部；「推荐选择」是 390×770，不到一屏。两张都放在手机条的新键 `whole` 里：不套 390:844 的竖屏框，按原比例整张显示，顶对齐，带放大按钮。条目的第三项是它在这一排里的位置。
  - 04 节手机条从四张变五张，排一排（桌面每张约 155 宽）。
  - 奖励弹窗换 2 倍图以后，`'cap': {'playbook/app-reward': 330}` 把显示宽度上限留在 330。06 节手机条从两格变三格。
  - 08 节两条手机条共用后一条的图注；前一条的 `caption` 留空，`build.py` 不再输出空的图注行。
  - 08 节里七张 390×868 的屏也放在 `whole` 里整张显示：它们只比竖屏框高 3%，但底部正好是操作按钮（Refuse / Accept、Take Down / List、Initiate the trade、Sure），套竖屏框会把按钮切掉一半。交接单写的是「裁成一屏高即可」，这一处是 publisher 按图片显示规则 R4 定的。390×1203 的社区首页照常裁成一屏高。
  - `whole` 和 `partials` 里的图不在 `04-shared/tools/walkthrough/check_figures.py` 的检查范围里（它只看 `items`）；这十张（熔炉稿、推荐选择、奖励弹窗、08 节七张）的实际显示尺寸是在浏览器里量的。
- 没接上的（和第二批一样）：功能架构图的 `alt` 记在 `figures.py` 上，`build.py` 不读 `alt` 键，页面替代文字用的是 `label`。

## 2026-11-16 夜：青桔 01、04 节的三张 2021 原稿配图（交接单 2g）

- 依据：`03-qingju/portfolio/handoff.md`「2g. 2026-11-16 夜：五页的三张配图」；本人 2026-11-16 在青桔会话里说「导这 3 张」，随后说「继续合图」。交接单整体还是 draft，这次只合 2g 这一小节；2d 的旧图注没有用。对应的正文（2f）已在上一节合入。
- 出处：旧作品集 Figma `lfqzkEzhH33yq5kvIkNEqW`，2026-11-16 按 2 倍导出后裁切，只裁切，没有改内容。整页导出件在 `03-qingju/portfolio/figures/src/figma-export/`，裁切范围（2 倍像素）见交接单 2g：
  - `qingju/growth-system-2021`（01 节）：节点 `2206:19940` 整页导出，取 (148,3291)–(3706,5120)，下半「成长体系痛点分析」一块。原图 `03-qingju/portfolio/figures/growth-system-2021.png`，3558×1829。
  - `qingju/active-user-stages-2021`（01 节）：节点 `2206:20053`，取 (151,100)–(3776,3126)，去掉四周空白。原图 `active-user-stages-2021.png`，3625×3026。
  - `qingju/user-flow-2021`（04 节）：节点 `2206:20709` 整页导出，取 (146,3928)–(3808,6544)，下半「用户流程」一块。原图 `user-flow-2021.png`，3662×2616。
- 归属：卡 20261115-044 第 2 版，本人答「五页都是不过我们经过了讨论」。
- 网站处理：三张复制到 `sources/work/qingju/`，在 `tools/prepare_assets.py` 登记（宽 1920、质量 86），导出 1920×987、1920×1603、1920×1372，只缩放和压缩，没有再裁。私有备份 `04-shared/网站原图/work/qingju/`。
- 落点：`figures.py` 新增 `('qingju', 1)`，先痛点分析、后定义活跃用户；`('qingju', 4)` 里用户流程排在低保真原型板之前。三条都是 `kind: 'image'`、`prov: 'research'`、普通图框。`build.py` 一节之内固定是「正文 → 可操作原型 → 图」，所以 04 节实际顺序是正文 → 可操作原型 → 用户流程 → 低保真原型板；`build.py` 没有改。
- label、alt、caption 照交接单 2g。原稿把「达成特定成就」写成了「达成特点成就」，图不改，图注按正确的字写（交接单记）。`alt` 记在条目上，页面替代文字用的还是 `label`（同上面几节）。
- 没动的：正文、事实卡、其他图。② 下半「核心使用场景」（74.8%、118.7%）没有导、没有上。
- 2026-11-17 改底色：三张图的白底换成页面底色 `#ECF0ED`，原因是本人在卡 20261117-002 上写「可以的话把白底去掉」。做法见 `03-qingju/portfolio/figures/src/remove_white.py`：把白色当透明算出来再叠到页面底色上，黑字和青绿色差 0–2 级，浅色块按比例略深，原稿里白色填充的方框变成只有描边；不改内容和位置。文件名、尺寸（3558×1829、3625×3026、3662×2616）和导出参数（宽 1920、质量 86）都没变，只重导这三张；导出的 webp 四个角是 `#EDF0ED`、`#ECF1ED`、`#ECF1ED`、`#ECF1ED`（和 `#ECF0ED` 差 1 级，三张一样）。`figures.py` 这三条各加 `'bg': '#ECF0ED', 'flat': True`（图框无白底、无投影，和 07 节两张图一样），所以上面「落点」一条里的「普通图框」不再适用；label、alt、caption、prov、顺序没动，`build.py` 没改。私有备份 `04-shared/网站原图/work/qingju/` 同步换成新图。

## 2026-11-17：青桔 06 节加四张团队高保真（交接单 3c）

- 依据：`03-qingju/portfolio/handoff.md`「3c. 待合进网站：06 节加四张团队高保真」；卡 20261117-021，本人 2026-11-17 20:44 北京时间选 A，没写意见。label、alt、caption 照交接单 3c 逐字用。
- 出处：旧作品集 Figma `lfqzkEzhH33yq5kvIkNEqW`，2026-11-17 用 download_assets 2 倍导出整页，本机用 03-qingju/portfolio/figures/src/crop_team_hifi.py 裁出（只裁切、拼排，不改界面像素；手机屏圆角外的底色填成 `#F6F8F6`；品牌标志照原稿保留）。裁切框是 2 倍像素：
  - `qingju/team-treasure-map`：节点 `2206:20841`，裁 (139, 2504, 1823, 4492)；原稿深灰底 `#404040`。原图 `03-qingju/portfolio/figures/team-treasure-map-2021.png`，1684×1988。2026-11-18：原稿底色换成 #F6F8F6（卡 20261118-003），脚本 03-qingju/portfolio/figures/src/crop_team_hifi.py。
  - `qingju/team-vault`：节点 `2206:21364`，宝库一屏 (396, 4684, 1196, 6416) 和三个宝箱 (1756, 5828, 3583, 6333) 两块裁图并排放在原稿深灰底上的拼排。原图 `team-vault-2021.png`，2000×1303。2026-11-18：原稿底色换成 #F6F8F6（卡 20261118-003），脚本 03-qingju/portfolio/figures/src/crop_team_hifi.py。
  - `qingju/team-publish`：节点 `2206:21364`，裁 (1758, 414, 2558, 2146)。原图 `team-publish-2021.png`，800×1732。
  - `qingju/team-merge`：节点 `2206:21364`，裁 (2758, 414, 3558, 2146)。原图 `team-merge-2021.png`，800×1732。
  - `qingju/team-memory-list`：节点 `2206:21324`，裁 (1268, 294, 2068, 2026)。原图 `team-memory-list-2021.png`，800×1732。
- 网站处理：五张复制到 `sources/work/qingju/`，在 `tools/prepare_assets.py` 登记（质量 86；寻宝地图宽 1120、宝库与宝箱宽 1920、三张手机屏宽 800），导出 1120×1322、1920×1251、800×1732 ×3，只缩放和压缩，没有再裁。私有备份 `04-shared/网站原图/work/qingju/`。
- 落点：`figures.py` 的 `('qingju', 6)` 改成四块，按一次骑行的先后：寻宝地图（`image`，`bg: #404040`，`narrow`）→ 路线发现与讨论圈（原有 `qingju/team-route`，没改）→ 宝库与宝箱（`image`，`bg: #404040`）→ 记录与回忆（原有手机条，`n` 2 → 4，四屏：发布成功、合并发布、回忆列表、骑行回忆；label 和 caption 换成 3c 的新文字，`qingju/team-memory` 这张图没换）。都是 `prov: team`。06 节正文、`build.py` 没有改。

## 2026-11-17：PlayBook 02 节功能架构图换成重画版

- 依据：`02-playbook/portfolio/handoff.md` 第 0b 节「02 · 用户与动线：加功能架构图」（2026-11-17 改过）。本人在验收卡 20261117-001 上打回上一版，原话「这个图可以重新做一遍内容不变单纯的改一下呈现方式」。
- `playbook/feature-map-zh`（中文页）、`playbook/feature-map-en`（英文页）：原图 `02-playbook/portfolio/figures/feature-map-zh.png`、`feature-map-en.png`（2800×1944），源文件 `02-playbook/portfolio/figures/src/build_feature_map.py`。内容出自旧作品集 `lfqzkEzhH33yq5kvIkNEqW` 节点 `2234:20235`（2024 年秋整理，卡 20261115-032），节点和从属关系照原图（34 个节点），只换了版式和颜色，另做了英文版。导出成 1920×1333，只缩放和压缩。
- 页面：`figures.py` 里按语言取图（`src` / `src_en`）；label 不变；英文图注去掉了「labels are in Chinese」。来源标签仍是「研究材料」。重画这件事只记在这里，页面图注只写「2024 年秋整理」。
- 上一版 `playbook/feature-map`（`feature-map-2024.png`）页面不再引用；原图、JOBS 和 `dist/assets/work/playbook/feature-map.webp` 都还在，没有删。
- 2026-11-17 改底色（02 节研究摘要 `qingju/research`、03 节旅程图 `qingju/journey`）：两张图的白底换成页面底色 `#ECF0ED`，原因是本人接着卡 20261117-002，在青桔会话里对这两张说「也换掉」（交接单 2h）。来源是一直在用的 `04-shared/output/portfolio/v2/assets/qingju-research.png`、`qingju-journey.png`，经 `03-qingju/portfolio/figures/src/remove_white.py` 整张处理成 `03-qingju/portfolio/figures/research-2021.png`、`journey-2021.png`，不裁切、不改内容，尺寸不变（1920×2153、1920×1080）；原来两张白底原图还在原处没动。网站原图放 `sources/work/qingju/`，`tools/prepare_assets.py` 这两条改指新图，宽 1920、质量 82 / 84 不变，只重导这两张；导出的 webp 四个角都是 `#EDF0ED`、`#ECF1ED`、`#ECF1ED`、`#ECF1ED`（和 `#ECF0ED` 差 1 级）。`figures.py` 这两条各加 `'bg': '#ECF0ED', 'flat': True`；label、alt、caption、prov、顺序没动，`qingju/field` 实拍照片没动。私有备份 `04-shared/网站原图/work/qingju/` 加了这两张新图。
- 2026-11-17 同日改底色（02 节实地考察 `qingju/field`）：本人在卡 20261117-004 上写「实地考察也可以换」（交接单 2h）。来源是一直在用的 `04-shared/output/portfolio/v2/assets/qingju-field.png`，经 `03-qingju/portfolio/figures/src/remove_white.py` 处理成 `03-qingju/portfolio/figures/field-2021.png`（1920×916，尺寸不变）：七张照片外框以内的像素原样保留（逐张比对过），只把版面白底和照片之间的白缝换成 `#ECF0ED`；原白底图还在原处没动。网站原图放 `sources/work/qingju/`，`tools/prepare_assets.py` 这一条改指新图，宽 1920、质量 82 不变，只重导这一张；导出的 webp 四个角是 `#EDF0ED`、`#ECF1ED`、`#ECF1ED`、`#ECF1ED`。`figures.py` 这一条加 `'bg': '#ECF0ED', 'flat': True`；label、caption、prov（`photo`）、顺序没动。私有备份 `04-shared/网站原图/work/qingju/` 加了这张新图。

## 2026-11-17：PlayBook 08 节加一段便签引句

- 依据：`02-playbook/portfolio/handoff.md` 第 4 节「本批交付（2026-11-17：08 节加一段便签引句）」。只加字，不加图，节数不变（9 节）；插在 08 节 `text` 第 1 段和第 2 段之间。
- 来源：Figma App UX 文件 `3IhJOmCVR6WC8mJYbbYLA7`，节点 `744:22420`（三句问题）和 `744:22486`（三个页面名），2026-11-17 截图逐字核对，截图存 `02-playbook/portfolio/figures/src/figma-1x/note-barter-744-22420.png`、`note-barter-744-22486.png`。便签是本人写的；引导句「和客户方讨论之后，我把自己还没想清楚的问题记在了线框旁边」出自卡 20261115-028 本人的结论。
- 原稿里「1 对 1」「1 对多」数字两侧的空格不一致，页面上统一成数字两侧各一个空格，别的没动（包括小写的 steam）。英文是译文，段内注明 translated from my Chinese notes。
- 只合到本机预览，没有部署；验收卡由 playbook agent 提，本人通过再关卡 20261115-028。

## 2026-11-17：PlayBook 新增 09 节「二创与联名 / Remix」（9 节变 10 节）

- 依据：`02-playbook/portfolio/handoff.md` 第 4 节「② 新增 09 节「二创与联名 / Remix」」；卡 20261115-031（本人定：Remix 定稿画面直接用，不打码）、卡 20261117-011（本人选 A，五张画面没说要换）。label、title、三段 text、五张图的小标和图注照交接单逐字用，没有 insight、decision。
- 图来源：Figma Studio 文件 `XDyOn5545LrSOsCwqUcED7`，分区 `5708:61179`，画框 `5671:57098`（挑战列表）、`5671:57226`（新建挑战）、`5671:58157`（挑战页）、`5671:58242`（作品详情）、`5706:58922`（创作者联名），2026-11-17 用 `download_assets` 逐张 2 倍导出，原件在 `02-playbook/portfolio/figures/src/figma-2x/remix-*.png`。网站用的是 `02-playbook/portfolio/figures/studio-remix-*@2x.png` 五张（2880×1620、2880×2130、2880×2948、2880×3108、2880×1620），复制到 `sources/work/playbook/`，私有备份 `04-shared/网站原图/work/playbook/` 手工复制了一份（本机没有 rsync）。
- 文字依据：本人 2024 年在旧作品集（Figma `lfqzkEzhH33yq5kvIkNEqW` 节点 `2159:23058`）里写的四段 Remix 说明，加上这五张画面里看得到的东西（表单字段、框选留言、按版本记录、两处「选为获胜者」按钮、三个页签）。画面里的创作者名字和插画是原稿里的示例，本人在卡 20261115-031 上定了直接用。原稿里的小毛病（第 4 张「测试」气泡和 Cencel、第 5 张菜单高亮 Campaign、第 2 张两个中文标签）照原样留着。
- 落点：`cases.py` → `CASES['playbook']['sections']` 第 9 项（新）和第 10 项的 label（`09 /` → `10 /`）；`figures.py` 新增 `('playbook', 9)` 五条 `image`（`prov: original`，整张显示、不裁切），原 `('playbook', 9)`（团队 UI 三张）改成 `('playbook', 10)`；`tools/prepare_assets.py` 的 `JOBS` 加 5 行（最大宽 2400、质量 84，照 `playbook/studio-editor`）。`prototypes.py`（playbook 只按 3、4 节匹配）、`build.py` 的 `CASE_HERO`（不按节号）、`tests/`、`verify.py` 都没有写死 PlayBook 的节数或 9 / 10 节号，没有改。
- 只合到本机预览，没有部署。
- 第 2 版（交接单第 4 节 ③）：作品详情、创作者联名这两张 2026-11-17 按本人在卡 20261117-017 上的要求在导出图上修了三处（拼写、测试气泡、菜单高亮），原始导出和修补脚本在 `02-playbook/portfolio/figures/src/`。新建挑战、挑战页、作品详情三张比 16:9 高，`figures.py` 加 `'scroll': True`，放进 16:9 窗口里上下滑动看（本人原话：「这种一屏放不下的就做滑动效果，可以上下滑动查看，不需要在一屏放下」）。

## 2026-11-17：PlayBook 新增 11 节「2026 回看 · 活动起草助手」（10 节变 11 节，只合到本机）

- 依据：`02-playbook/portfolio/handoff.md` 第 4 节「⑤ 新增最后一节「2026 回看 · 活动起草助手」」；本人的结论见卡 20261116-001（做）、20261116-013（做到 B 档：能点的示意加评分结果）、20261117-003（本人打分，原话「都通过」）、20261117-024（「放上画布」选 A：新一节里只读地画出三栏，03 节演示不动）。创始人同意做这一节（本人在卡 20261116-001 上说的）。
- 文字：label、title、五段 text 照交接单逐字用，没有 insight、decision。
- 方案和数据：方案 `02-playbook/case-study/ai-起草助手-方案.md`、草案 `ai-起草助手-三份草案.md`、数据 `ai-起草助手-数据.json`（三条约束、五条检查、评分结果、三份草案，中英成对；中文逐字来自本人打过分的草案文件）。草案由 Claude 生成，创作者、物品、活动都是虚构的。评分是本人打的：三份草案、十五项检查，全部通过。
- 数据怎么进页面：网站仓库里没有副本。`prototypes.py` 构建时读 `../02-playbook/case-study/ai-起草助手-数据.json`，按页面语言挑出中文或英文，写进演示的 `data-config`；页面运行时不发请求。数据里的字原样用，没改。页面上的按钮、状态提示、「重新检查」的句子、评分结果那一行（「三份草案 × 五条检查 = 十五项，全部通过」，英文页 “3 drafts × 5 checks = 15 checks, all passed”）是 `prototypes.py` 的 `DRAFTER`，「读作」沿用 03 节配方演示的同一组句子。
- 落点：`cases.py` → `CASES['playbook']['sections']` 第 11 项；`prototypes.py` 新增 `DRAFT_DATA`、`CONCEPT`、`DRAFTER`、`drafter()`，`section_demo` 加一行（playbook 第 11 节）；`dist/prototype.js` 新增 `draftRules`（纯函数）和 `drafterLab`，初始化挂 `[data-drafter]`；`dist/styles.css` 末尾一段 `.drafter` / `.dz-*`；`tests/draft_rules.test.js`、`tests/test_drafter.py` 新增；`docs/design-system.md` 补规则 9 和组件表一行。03 节的 `STUDIO`、`recipeRules`、`recipeLab` 和它们的测试没动。
- 重新检查的规则（交接单 ⑤ 第 4 条）：一次性任务和「仅周五」算 1 次，每天一次算活动天数；只比「只来自任务」的材料的数量（另一条剩下的配方也会产出的材料不比）；某样材料单条配方已经不够时，不再另报争用。「全部恢复」只恢复删掉的项，改过的数量不回退（换一个目标会全部清空）。
- 第 2 版（交接单第 4 节 ⑥，卡 20261118-002 本人打回、卡 20261118-005 本人选 B）：17 样物品配上图。17 张物品图 2026-11-18 用 Codex（OpenAI 生图）生成，提示词和原图在 `02-playbook/portfolio/figures/src/codex-items/`（`prompts.json`），抠图脚本 `figures/src/cut_items.py`，抠好的 512×512 透明底 PNG 在 `02-playbook/portfolio/figures/items/<草案id>-<物品id>.png`，拷到 `sources/work/playbook/drafter-items/`（同时手工拷一份到 `04-shared/网站原图/work/playbook/drafter-items/`），`tools/prepare_assets.py` 的 `JOBS` 导出成 `dist/assets/work/playbook/drafter-items/*.webp`（宽 192，保留透明）。图的地址由草案 id + 物品 id 拼出来（`prototypes.py` 的 `DRAFTER_ITEM_SRC`），数据文件没改。放在「放上画布」的物品框（图在上、名字在下；Output 格是概率条、图、名字）和草案的物品表（名字前 32 像素小图）；配方那几行文字不放图。图是装饰：`alt=""`、`aria-hidden="true"`、`loading="lazy"`，只渲染当前草案的图。物品表下面加了一行说明（交接单原文）：「物品图是用 Codex 生成的示意图，照 03 节 Studio 图标的风格画的。」｜ “Item art was generated with Codex as illustration, drawn to match the Studio icons in section 03.” 新歌草案三张唱片上的签名是乱画的一团，不拼任何字。
- 只合到本机预览，没有部署。

## 2026-11-17：新增第五个案例 Agent Matrix（只合到本机，没部署、没推送）

- 交接单：`../05-agent-matrix/portfolio/handoff.md`（`status: ready`）和同目录 `案例大纲.md`。每句事实的原文摘句和行号在工作区外的出处表 `~/其他任务/claudestudy/evidence/2026-11-14-矩阵案例大纲-出处.md`，交接单每段后面的「出处 n」对应它的第 n 行。
- 本人在审核卡上的结论（都是 2026-11-17）：卡 20261115-006 正文通过，原话「可以，先这样上线」，正文一个字没改；卡 20261115-004「我的职责」选 B，中文照卡上的原文，英文是合并时照中文译的；卡 20261115-002 标题选 A；卡 20261115-003 放首页第一个；卡 20261115-001 四张图通过（第 3 版）。
- 落点：`cases.py` 新增 `CASES['agent-matrix']`（七节）；`figures.py` 新增 `('agent-matrix', 1)` 两条、`('agent-matrix', 6)`、`('agent-matrix', 7)` 各一条，来源标签是新加的 `diagram`「按项目记录绘制」；`build.py` 的 `PROJECTS`、`PROJECT_ORDER`（放最前）、`CASE_HERO`、`CASE_TITLES`、`matrix_cover()`。
- 四张图：`agent-matrix/fig-agents`、`fig-sequence`、`fig-who-waits`、`fig-trust`，各有 `-zh`、`-en` 两张。原图是 `05-agent-matrix/portfolio/figures/` 里的 PNG（1800 宽），由 `figures/src/build.mjs` 生成，拷到 `sources/work/agent-matrix/`，只压成 WebP，没缩放没裁切。数据来源：分工图照《仙境的明天》`复盘/工作流.md` 的分工表；九个问题照 `复盘/问题与改进.md`、`工作流.md`；六张卡照审核中心 `data/cards/20261102-006…012.json`（11-07 拉回本机的副本）；信任等级照 `~/其他任务/claudestudy/README.md` 和 `ledger/trust.md`（2026-11-14 的台账）。
- 封面（临时）：一张已通过的图 `agent-matrix/fig-who-waits` 平放、整张显示，中英文页各用各的，内容没改。第一版照 PlayBook 的摆法把四张图斜着叠开，没给本人看就换掉了：本人 2026-11-17 在卡 20261117-020 第 3 版上说封面不要全用一种风格（原话「不要全部都用一种风格Playbook 可以用这个风格，后面的可以再调整一下」），首页也要改版（卡 20261117-025）。正式封面等首页改版定了、界面截图到了再做。
- **还没有的三张图**（卡 20261115-005 在等本人）：02 节的飞书看板截图、03 节的一张审核卡、04 节的一页状态文件。没到之前不放，这三节只有文字，没有用别的图顶替。
- 开头三行摘要（`brief`）：交接单原稿没有这一块，是合并时照已通过的正文拼的（交接单 0a 节记了每行取自哪一节），没有加新事实，等本人在验收卡上看。
- 06 节的四行表：交接单里是一张三栏的表（缺口 / 我怎么解决 / 到哪一步），页面上做成四行细线表，左边「1 · 已做」这样的序号加进度，右边缺口加粗、下面是怎么解决。文字照交接单。
- 这个案例没有 Figma 原稿，页尾不出「原稿：Figma 项目文件」那一行；没有可试的演示，所以首页卡片和案例页顶部不出「试原型」按钮（`build.py` 的 `has_try()`）。审核中心线上要登录，没有放外链。
- 事实边界（交接单「证据边界」七条，**不上页面**，被问到如实说）：只有一个使用者，就是本人；没有任何效率提升的前后对照；需求文档和代码由 Claude 写，本人提出问题、拍板、验收；审核中心线上的图上批注、真手机都还没测过；「替没开的 agent 开会话」「等满 3 天按推荐先推进」两条路在写稿时（2026-11-14）还没有真的走过；信任等级刚开始记账，所有任务类型都在最低一级；游戏本身还没做完，有几个 agent 还没开工。
- 正文里有三句是说边界的（04 节「我还没有数据」、05 节「还没有真的走到过」、07 节「它是下一步，不是成果」），是本人通过的原文，照登；和 2026-11-16「页面不写防御句」的规矩怎么取舍，列在验收卡上请本人定。
- 06 节表里第三行和 `fig-sequence`、`fig-who-waits` 两张图上写的「机制做好了，还没部署」是 2026-11-14 的状态，合并时没有重新核对。
- 不写的：效率提升几倍、节省几小时；「14 个 agent 自主完成」「全自动」；「我写了 PRD」「我开发了审核中心」；「已验证」「团队在用」；那段停工期（原因、起止日期、等了多少天）；服务器 IP、飞书表格标识和链接、Figma 链接、登录方式。合并后在两个案例页和首页里查过，没有。

## 2026-11-18：招聘方审核换字批次（PlayBook、兴业 SMT、Agent Matrix，只合到本机）

- 来由：2026-11-18 站在产品经理招聘方的角度审了一遍线上（审核原文 `~/其他任务/claudestudy/evidence/2026-11-18-作品集招聘方审核.md`），草稿 `../04-shared/招聘方审核-交接草稿-2026-11-18.md`；本人在卡 20261118-021 上逐条批注，结论在草稿第 0 节。这一批只换字：不加图、不动版式、不动 `home()`、`footer()`、`figure_html()`，`VERSION` 没换。中英文都照交接单原文逐字用；英文是招聘方审核会话译的，没有母语者读过。
- PlayBook：`../02-playbook/portfolio/handoff.md` 第 4 节「⑦ 顶部“我的关键决定”换一行」。落点 `cases.py` → `CASES['playbook']['brief']` 第 2 行，中英整句换掉（原句里“放弃熔炉”“搜索改成全局入口”在正文 04、05 节写的是评审后被别人改掉的）。新句子的依据都是现有正文：02 节“我按粉丝一次回访的顺序，把它们串成一条链路”；06 节“在评审中，我提出日常小任务与重大成就不应使用同等强度的反馈”“大进展用全屏弹窗，小进展只在右上角显示 +N”。同一节里的“竞品分析补正文”“四条图名”交接单写了还不能合，没做。本人在卡 021 上对这一条没有批注。
- 兴业 SMT：`../04-shared/SMT-交接单.md` 0a 节。落点 `cases.py` → `CASES['smt']['brief']` 第 3 行句尾加一句；`build.py` → `PROJECTS` 的 `smt`：`summary` 句尾加一句，`chips` 第 3 个「规范维护 / Specifications」换成「适老化方案 / Age-friendly design」。依据：`cases.py` SMT 06 节末段“方案被公司采纳为通用的适老化提案用于投标，后来申港证券的投标沿用了它”；简历母版“方案被公司采纳为通用适老化提案用于投标，后续申港证券投标沿用”。没有新事实；写的是“为大通证券做的”“同期做的”，没写成和兴业 SMT 是同一个项目。本人在卡 021 上对这一条没有批注。
- Agent Matrix：`../05-agent-matrix/portfolio/handoff.md` 第 8 节。① `cases.py` → `CASES['agent-matrix']['sections']` 删三句，中英一起删，不写替换的话：04 节 `text[2]`「这一节我只能讲为什么这么设计……我还没有数据」、05 节 `text[4]`「「agent 没开会话就替它开」那条路，到现在还没有真的走到过」、07 节 `text[3]`「这套系统刚开始记账……它是下一步，不是成果」。本人在卡 021 上的批注原话：“删掉”。上面 2026-11-17 那一节里“正文里有三句是说边界的……照登”这一条，以这里为准。交接单第 2 节正文里的这三条同时删了。② `build.py` → `PROJECTS` 里 `agent-matrix` 的 `label` 和 `CASE_HERO['agent-matrix']`：去掉“（临时封面）”和“ (temporary cover)”。封面本身没换，来源标签 `diagram` 照留。
- 只合到本机预览，没有部署；公开仓库的 main 没推。

## 2026-11-18：青桔 01 节核心使用场景、03 节用户画像（只合到本机）

- 依据：本人 2026-11-18 在看板上说「完成这部分」；画像的头像本人选「AI 头像版」。
- `qingju/scenarios-2021`（01 节，排在「定义活跃用户」之后）：旧作品集 Figma `lfqzkEzhH33yq5kvIkNEqW` 节点 `2206:20030`「核心使用场景」，按 2 倍导出；白底用 `03-qingju/portfolio/figures/src/remove_white.py` 换成页面底色 `#ECF0ED`（做法同 2026-11-17 那三张）。原图 `03-qingju/portfolio/figures/scenarios-2021.png`，3660×1720。来源标签 `research`。
- `qingju/personas-zh`、`qingju/personas-en`（03 节，排在旅程图之前；中文页取 `src`，英文页取 `src_en`）：由 `03-qingju/portfolio/figures/src/build_personas.mjs` 排版生成，2800 宽，底色 `#ECF0ED`。文字照旧作品集节点 `2206:20310` 的 2021 原稿；原稿头像是网上找的照片，换成 Figma AI（gpt-image-2.5-flare）生成的黏土风头像，在 Figma 文件 `Ev9VV0dBnUaby6N4W7nJ1e` 节点 `2:2`、`2:3`、`2:4`。来源标签是新加的 `research-gen`「研究材料 + 生成插画」，规则见 `docs/design-system.md` 5.3 的例外一条。
- 2026-11-18 卡 20261118-026 本人意见「不用写ai生成……直接放置就好」：两张画像图里去掉了每个头像下的「AI 生成头像」，图注和替代文字不再写 AI 生成、不写重新排版；来源标签改回 `research`「研究材料」，`research-gen` 已从 `figures.py` 的 `PROV` 删掉。上一条里的 `research-gen` 以这里为准。
- 林小琳的「决策力」三行和郭嘉欣的一字不差，2021 原稿就是这样，照原样保留，等本人决定要不要改。
- 网站处理：三张复制到 `sources/work/qingju/`（私有备份 `04-shared/网站原图/work/qingju/`），在 `tools/prepare_assets.py` 登记（宽 1920、质量 86），只缩放和压缩，没有裁切。图框 `'bg': '#ECF0ED', 'flat': True`。label、alt、caption 照派单原文；`build.py` 现在不读 `alt` 键，替代文字用的还是 `label`。
- 只合到本机预览，没有部署，没有推送。

## 2026-11-18：Commons Fridge 新增 06 节「产品化 / Productising」（v2.0，7 节变 8 节；已上线，验收打回，项目搁置）

- 依据：`../01-commons-fridge/portfolio/handoff.md` 6e 节（母库提交 `04f253f`，NFC 一句在 `85f4a64` 定为“加”），中英文照 6e 原文逐字合。本人的原话在同一文件 6c、6d 节。交接单 status 由 publisher 从 `draft` 改成 `ready`（卡 20261118-027 本人选 A）。
- 新 06 节：title、七段 text、insight 照 6e ①。6e 来源：`01-commons-fridge/app/docs/multi-tenant-design.md`（2026-10-20）第 1、5、6、8、9 节；第 7 段（2026 年 9 月五人合租试用、室友希望继续迭代、喜欢小企鹅）是本人在卡 20261115-012 和 20261118-021 上说的，没有访谈记录、没有人数。四个产品决定本人 2026-11-18 晚答“照现在的写”。写法上唯一的转换：6e 里第 2–5 段开头的 Markdown 加粗 `**…**` 换成网站在用的 `<b>…</b>`（同兴业 SMT 06 节），中文加粗后面那个 Markdown 空格去掉，英文保留。
- 新 06 节不放图（交接单第 3 节三张 v2.0 截图这次不做），不放 v2.0 的地址（卡 20261115-011）。
- 原 06「原型与结果」顺延为 07：正文第 2 段照 6e ② 换成两句（NFC 读取测试、多人版本见上一节）。NFC 依据：卡 20261115-015 本人原话“做了基本上都是成功的，没有读取不上的情况。”；本人没给次数，不写次数。
- 原 07「下一步」顺延为 08：正文第 1 段照 6e ③ 去掉“测试会在合适的研究范围与同意流程下开展”半句。依据提交稿 L19。
- 事实卡两行照 6e ④ 的建议（卡 20261118-027 本人选 A）：我的职责“研究、系统设计、交互、功能原型与产品决策”；交付“实体入口、双语原型、研究者演示；v2.0 多租户版，已在五人合租试用”。没写“试点运营”：谁在管、收了什么数据没有记录。
- 跟着顺延改的：`figures.py` 的 `('commons-fridge', 7)` → `8`（L19 比较测试、展览动态研究两张）；`prototypes.py` 可点的 v1.8 原型从第 6 节挪到第 7 节。`build.py` 的 `CASE_HERO` 冰箱那条不带节号，没改。
- 上面“没写上页面、等交接单的：Commons Fridge 在合租里试用”那一条，以这里为准：版本是 v2.0（本人在卡 20261118-021 上说的），月份是 9 月。
- 合进本机时是自动同步提交的 `c746f78`（提交信息“自动同步：PC-20260611SJDV 2026-11-18 13:54”）。后来本人没等验收，2026-11-18 GMT 约 15:10 随 track-hero 一起上线了（main `187a92d`，部署 `dpjech1majwn`；公开仓库已推，971f168..187a92d）。
- 2026-11-19 北京时间 01:31，本人在验收卡 20261118-032 上打回：「由于页面UI效果太差准备换一种呈现方式，项目暂时搁置」。这一节还在线上，本机也没撤；要下线得重新部署，等本人说。

## 2026-11-18：图名去掉出处后缀、来源小标签只留五类、关于页和页脚换字（交接单 8b，卡 20261118-021 本人定）
- 依据：`../04-shared/网站呈现-交接单.md` 8b 节；18 条图名的中英对照以 `../04-shared/招聘方审核-交接草稿-2026-11-18.md` A3 ③ 为准。
- 图名：去掉「我的 UX」「原稿」「组件库原稿」「原稿截图」「提交稿 Lxx」这类后缀，年份留着。冰箱八张提交稿原页的页码（L02、L04、L08、L09、L10、L15、L16、L19）原来写在图名里，现在只记在上面「2026-11-15：Commons Fridge 加八页提交稿原页」那一节。图注正文没动。
- 来源小标签：`figures.py` 的 `prov` 数据都留着；`build.py` 的 `PROV_HIDDEN`（原始界面、原始线框、研究材料、实拍）不显示，团队 UI、生成插画两种、按项目记录绘制、提交稿 / 原稿对比 / 回看照旧显示。
- 关于页自我介绍、信息表（经历、教育起止年月、到岗）：照简历母版 `cv-pm/master/冯渝程_产品经理_母版_中文.html` 和 `Yucheng_Feng_Product_Master_CV_EN.html`，由招聘方审核会话整理；英文没有母语者读过。意向城市本人说不写。
- 页脚加「微信 beijixinfei」：本人在卡 20261118-021 上给的。

## 2026-11-21：Agent Matrix 新 07 节「重新定义」，原 07 改 08（只合到本机，没部署、没推送；卡 20261121-011 本人选 B）
- 正文、出处：`../05-agent-matrix/portfolio/handoff.md` 第 9 节。数字由 `~/其他任务/claudestudy/evidence/2026-11-21-审核中心使用数据/recompute.py` 重算，数据截止北京时间 2026-11-21 00:53。
- 数据图：`../05-agent-matrix/portfolio/data/sittings.json`，225 个动作的时间和结论，去掉了标题、意见、卡号。构建时写进页面，运行时不发请求。分批规则「间隔 > N 分钟算新一批」和 `recompute.py` 一致。
- 小原型：`dist/demo/review-center/` 的 `index.html`、`app.js`、`style.css` 是审核中心 `web/` 线上版（commit `168e852`）原样，`index.html` 改了两处（样式路径改相对、先载 `mock.js`）。`mock.js` 拦下 `/api/` 请求，换成内存里的 8 张示例卡（虚构项目、虚构标题），刷新就复原；它还顺手修了审核中心里「放了 3 天以上」那组展不开的问题（真站上的修法另行提卡）。`img/` 是 10 张占位示意图。源和改动清单：`../05-agent-matrix/portfolio/demo/review-center/README.md`。
- 03 节「一张审核卡」、07 节原型封面：小原型 1440 宽 2 倍截图，原图 `sources/work/agent-matrix/review-card.png`、`review-demo-poster.png`。
- 注意：推送后审核中心的前端代码（不含服务端、数据、密钥）会出现在公开仓库里。
- 第 2 版（卡 20261121-012 打回「把使用过程的摩擦写出来」）：07 节加一段、三行摩擦表、队列数、两句本人打回原话。每一条的出处在交接单第 9 节「第 2 版加的」。
- `verify.py` 跟着改了两处：`dist/demo/` 下的小应用不查 h1、lang；`#/…` 是小应用的路由，不当锚点查。

## 2026-11-23：Commons Fridge 新 07 节「3D 小样」（8 节变 9 节）；Agent Matrix 07 节加 text 6 和撤回两组图、08 节 text 3 加一句（只合到本机，没部署、没推送、没提交）
- 冰箱依据：`../01-commons-fridge/portfolio/handoff.md` 6f ①②、6g（总控批注第 1–3 条）。正文、insight、七张图的图注照原文。6f ③ 第 2、3、4 条不合。
- 冰箱五张动图：原 GIF 在 `sources/work/fridge/3d-*.gif`（`3d-open-door`、`3d-drag-shelf` 来自 `3d-小样/试装/截图/网页/五个交互-第五轮/动图-00-开门.gif`、`动图-17-拖到别的层.gif`，卡 20261120-017；其余三张来自 `01-commons-fridge/portfolio/3d-小样-2026-11-23/01–03`，卡号见交接单 6f ② 表）。`tools/prepare_assets.py` 的 `ANIMS` 转成动态 WebP（有损 quality 70，不抽帧、不缩放），五张合计约 3.5 MB。`3d-weekly-pass` 裁到手机框（`CROP`）：右边米色画布上只有演示按钮和鼠标圈，140 帧里结算卡都没出框。
- 交接单里的两张待机图（`04-待机-打盹`、`05-待机-吃到鱼点头`）没用：画面是裁出来的，边上露着半截「到先用」标签和半截气泡，放在作品集里显得糙。原件还在 `01-commons-fridge/portfolio/3d-小样-2026-11-23/`。
- 排法：第一行开门、拖到别的层、吃掉得鱼三张整屏（对应正文第 1 段），第二行冰箱贴、每周结算（对应第 2 段）；同一行等高、顶对齐（`build.py` kind `anims`）。
- 跟着顺延改的：`figures.py` 的 `('commons-fridge', 8)` → `9`；`prototypes.py` v1.8 原型从第 7 节挪到第 8 节；`build.py` 的 `CASE_HERO` 冰箱那条不带节号，没改。原 07（现 08）第 2 段「多人能同步的版本……见上一节」改成「见 06 节」，因为上一节现在是 3D 小样。
- Agent Matrix 依据：`../05-agent-matrix/portfolio/handoff.md` 第 10 节。三张裁图原样复制到 `sources/work/agent-matrix/undo-before.png`、`undo-after.png`、`undo-restored.png`（裁自 `claudestudy/evidence/2026-11-23-审核中心-提交后撤回/` 的示例数据截图）。改之前 / 改之后两条 13:1 的扁图并排会缩到看不清，改成上下排（`build.py` kind `stack`）；两组图放在 07 节正文后、原型前（`before_demo`）。备用的手机 390 宽撤回条没用。`undo-after.png` 后来重截过：原来那张是另一张卡的「做不了 · A0 会读到」，读的人会以为结论也变了；换成和「改之前」同一张示例卡（A1 美术方向）、同一个结论「已打回 · A1 会读到 ［撤回］」。用审核中心分支 `撤回-8秒` 起的临时实例（临时数据目录、示例卡、`REVIEW_PRECHECK=off`、`REVIEW_LEDGER=off`，没连线上），1440 宽截整屏后裁 (248, 0, 1440, 90)，和「改之前」同一块；整屏原图在 `claudestudy/evidence/2026-11-23-作品集-冰箱和审核中心新进展/改之后-电脑1440-A1打回-撤回条.png`。07 节 text 2 的统计数没动（交接单第 10 节「待本人确认」第 2 条）。
- 交接单第 10 节「待本人确认」三条都还没勾：只合到本机，上线前要本人在验收卡上定。

## 2026-11-24：Agent Matrix 补四处 + 两张图去掉「还没部署」（只合到本机，没部署、没推送；卡 20261124-005 本人选 A，第 4 版追加两处）
- 依据：`../05-agent-matrix/portfolio/handoff.md` 第 11 节（改前改后原文和出处都在那里）。
- 06 节表第 3 行状态改成「3 · 已做 / 3 · Done」：审核中心提交 `913b228`（2026-11-14 部署按推荐先推进）、`审核中心/测试报告-按推荐先推进.md` 第 60 行。上面 2026-11-17 那一节「06 节表里第三行和两张图上写的『机制做好了，还没部署』是 2026-11-14 的状态」，以这里为准：表和两张图都改了。
- 07 节 text 2 的队列数改成「我每处理一张卡，连它在内，队列里中位有 10 张，最多 61 张」：`~/其他任务/claudestudy/evidence/2026-11-21-审核中心使用数据/recompute-output.txt` 第 17 行（中位 10、最多 61；原来写的 42 是九成分位）。
- 图：`05-agent-matrix/portfolio/figures/src/build.mjs` 改后重出。`fig-trust` 换成 `~/其他任务/claudestudy/ledger/trust.md` 2026-11-23 的台账（新增编程 · 网页 × Claude 一格，设计 · 视觉稿 × Claude 被纠正 1 次 → 2 次）；`fig-sequence` 第 8 行去掉「机制做好了，还没部署」标注；`fig-who-waits` 脚注改成「机制已经上线」（它也是首页和案例页的封面图）。六张拷到 `sources/work/agent-matrix/`（私有备份 `04-shared/网站原图/work/agent-matrix/` 手工拷了一份），`tools/prepare_assets.py` 只重导这六张，导法没变。`fig-agents` 重出后像素没变，没重导。
- 02 节新增 `('agent-matrix', 2)`：飞书多维表的甘特视图和看板视图截图，本人账号，`prov: original`，上下叠放（`stack`）。原图 `05-agent-matrix/portfolio/figures/raw/feishu-gantt.png`（1418×636，19 行）、`feishu-kanban.png`（667×636）。甘特裁掉了第 14 到 19 行：裁 (0, 0, 1418, 476) 另存 `feishu-gantt-top13.png`，看板原样。两张拷到 `sources/work/agent-matrix/`（私有备份同上），`tools/prepare_assets.py` 登记，最大宽 = 原图宽、质量 90，只压成 WebP。`build.py` 的 `stack` 不读 `alt`，两张图的替代文字是图注；`figures.py` 里的 `alt` 只留作记录。
- `build.py` 的 `stack` 给每张图加了 `max-width` = 导出图的宽度（只缩不放）：02 节的看板只有 667 宽，原来会被拉到整栏宽、发虚。甘特和 07 节两组撤回条比栏宽大，显示不变。

## 2026-11-24：Commons Fridge 用 3D 小样代替原来的原型页面（9 节变 8 节；只合到本机，没部署、没推送）
- 依据：本人原话「冰箱的项目，我的计划是将后面的 3D 小样直接代替最初的页面……不再把之前稍微做得差一点或相关的页面放进去了」，总控的方案本人回「照这个做」。交接单 `../01-commons-fridge/portfolio/handoff.md` 6h。
- 原型：`dist/demo/commons-fridge-3d/` 由 `tools/pack_fridge_demo.py` 从 `../01-commons-fridge/3d-小样/试装/` 打包（源文件不改）：路径改同级，PNG 转 WebP（quality 90、透明无损），index.html 里 `alt=""` 的装饰图补 `aria-hidden="true"`（verify.py 的无障碍检查）。80 个文件，23.6 MB（glb 20.2 MB）。只拷默认网址用得到的；skin.js 里 `?skin=b` 才用的 Google Fonts 链接、start.js 里 `?start=` 才出现的示例邮箱原样留着，默认网址不触发。
- model-viewer：`tools/vendor/model-viewer-3.5.0/model-viewer.min.js` 是 npm 包 `@google/model-viewer@3.5.0`（https://registry.npmjs.org/@google/model-viewer/-/model-viewer-3.5.0.tgz，registry 的 sha1 `7ca78b4af7e306e84ad1cb0bb22fcecb6f0086bd` 和 sha512 integrity 都对上）里的 `dist/model-viewer.min.js` 原样，935194 字节，sha256 `8923739c8c1b4a02dd9c8cf66da5c2a448235cb5e49e439dd7bbba944ba4fbe1`（打包脚本拷之前核对）；Apache-2.0，LICENSE 同目录，也拷进 `dist/demo/commons-fridge-3d/vendor/model-viewer.LICENSE.txt`。GLB 没用 draco 等扩展，不需要外站解码器。
- 嵌入：`prototypes.py` `fridge_3d()`，07 节，`id="try"`；点「在这里运行」之前只有封面图 `fridge/3d-home`，点了才建 iframe（`dist/prototype.js` `live()`，没有入口按钮时不带 #）。`fridge_live()` 和 v1.8 外链 `ideaism.github.io/commons-fridge-functional-v1` 从网站上撤掉；原 08 节的「打开功能原型 ↗」外链一起删。
- 07 节原型块右栏的解释（卡 20261124-013 打回后加，本人意见「这边太空旷了，可以适当加一些解释」）：小标签、引子、五行「手势 → 产品里的事」、一行小圆贴图例，都是总控写的，不是本人原话；引子后半句缩自 07 节正文「每个手势都对应产品里的一件事」。逐行出处在 `claudestudy/evidence/2026-11-24-作品集-冰箱页换成3D小样/正文对小样-逐项对应.md` 第 18–25 行（打包进站的小样里点出来的详情卡原文、`app.js` 的贴纸规则，重新打包后在第 2240 行）。「请吃」那枚贴纸 11-24 没写；2026-11-25 小样修好（卡 20261125-016 本人通过）、重新打包、总控自己把贴请吃的牛奶喂成功以后补上「请吃 谁想吃都可以拿」，出处是 `data.js` 第 29 行和那瓶牛奶的详情卡原文「谁想吃都可以拿 · 这两天」，见对应表第 26 行。
- 2026-11-25 重新打包：`python tools/pack_fridge_demo.py`，80 个文件、23.7 MB，13 个脚本和样式文件变了（冰箱改版那条线修的，交接单 6i）。02、04 节四张图照新的一份重截、重导（同一个脚本、同样的走法）；`build.py` `VERSION` 换成 `20261125a`。交接单 6j。
- 02、04 节四张新图：`sources/work/fridge/3d-home.png`、`3d-add-plan.png`、`3d-other-on-my-shelf.png`、`3d-unknown.png`（备份在 `04-shared/网站原图/work/fridge/`）。在打包进站的小样里用无头 Chrome 真实点击走到，390×844、2 倍截图，脚本和记录在 `~/其他任务/claudestudy/evidence/2026-11-24-作品集-冰箱页换成3D小样/脚本/shots-02-04.mjs`、`小样画面/截图记录.txt`：① 首页，门关着（默认网址）；② 点「放入」→ 点常放的「牛奶」，这一批里出现一行「个人 · 这几天吃 · 我的层（二层）」（add.js）；③ 开门 → 点二层的「+2」→ 点小满的果酱，详情卡「个人 · 小满」，没有动作按钮（skin.js 详情卡 canAct）；④ 开门 → 点三层的保鲜盒，「不知道是谁的」，按钮「处理掉它 / 这是我的 / 我打算处理它」（marks.js）。一张图里只有一只企鹅。不裁不改色，导出宽 480（`tools/prepare_assets.py`）。
- 正文：04 节 text 2「House 视图按区域分组……」那句换成小样里的层板（「层板分给了人……还是小满的，我不能处理掉它」）；原 08「原型与结果」并进 07：v1.7/v1.8 那段删掉，NFC 读取测试一句挪到 05 节 text 1 末尾，「多人能同步的版本……见 06 节」删掉（06 就在前面）；「下一步」09 → 08，`figures.py` 键 9 → 8。06 节「网页上能点的那个原型（v1.8）」：页面上已经没有能点的 v1.8，总控改成「展览期的网页原型（v1.8）没有服务器……」，其余过程照旧。02 节图注改成「不再要求完整库存，只在放入、查看处理、买菜前这几个时刻帮忙。」（小样首页是这三个入口）。07 节原型块标题「开门，拿起二层那瓶牛奶，拖给企鹅。」（只有自己的或共享的能喂，`3d-小样/试装/网页/app.js` `endDrag`）。
- 旧图：`fridge/cf-home`、`cf-add`、`cf-house`、`cf-found`（还有早就没用的 `cf-shop`）源图没删；`tools/prepare_assets.py` `JOBS` 里五行注释掉，`dist/assets/work/fridge/` 和 `dist/assets/work/manifest.json` 里删掉，部署不再带上。首页冰箱卡和案例页页头的封面拼贴（`build.py` collage，原来是卡 20261118-013 本人选的 `cf-home` 加开心企鹅贴纸）：手机里换成 `fridge/3d-home`；贴纸 `fridge/penguin-add` 拿掉，因为 `3d-home` 角上已有严肃那只企鹅，一个画面只放一只。贴纸拿掉是总控的判断，验收卡上请本人看。
- 2026-12-02 重新打包（卡 20261202-001 选 A，「托企鹅说一声」）：82 个文件、23.7 MB；改了 `data.js`、`index.html`、`marks.css`、`marks.js`，新加 `nudge.js`、`nudge.css`。03、07 两句和 07 右栏果酱那行一起换；`VERSION` 换成 `20261202a`。02、04 节的 3D 截图没重截（04 节果酱那张没有「托」那一行）。

## 2026-11-24：PlayBook 起草助手从 11 节挪到 04 节、套上 Studio 窗口（交接单 ⑧，只合到本机，没部署、没推送）

- 依据：`02-playbook/portfolio/handoff.md` 第 4 节「⑧ 起草助手挪到 04 节、套 Studio 的样子」；本人在卡 20261124-006 上选 A。
- 节号：起草助手放到 03 Studio 后面当 04，原 04–10 顺延为 05–11（App、上下文与发现、反馈与协作、收藏与展示、交易与交换、二创与联名、交付与反思）。`figures.py` 键 `('playbook', 4..10)` 改成 `5..11`，图本身不动；`prototypes.py` `section_demo` 里 4 → 起草助手、5 → App 合成流；`tests/test_prototypes.py` 不滚动的那张 Remix 图从键 9 改成 10。锚点（`try-drafter`、`try-app`）不按节号，不用改。`build.py` 的 `CASE_HERO` 不按节号，没改。
- 标题和正文：标签换成「04 / 活动起草助手」/「04 / Campaign drafting assistant」（去掉「2026 回看」）；标题下面一行小号灰字「Studio 上线后补的设计，没有上线。」/ “Designed after Studio launched; not shipped.”（`cases.py` 新键 `sub`，`build.py` 写成 `<p class="meta case-sub">`）；正文第 1 段照交接单 ⑧ 原文换掉，其余几段、CONCEPT 来源标签不变。三句都是交接单里的原文，不是 publisher 写的。
- Studio 窗口：照 Studio 定稿「新建挑战」画（Figma `XDyOn5545LrSOsCwqUcED7` 画框 `5671:57226`，导出图 `02-playbook/portfolio/figures/studio-remix-new-challenge@2x.png`）。侧边栏菜单七项、顶栏搜索框的占位字照原稿英文，中英文页一样；只是装饰（`aria-hidden`，没有链接和按钮）。侧边栏图标是照原稿画的简化线框，字标的三角是照原稿画的。颜色从 2 倍导出图上取：页底 `#F7F9FA`、卡片和侧边栏白、分隔线 `#D5DCE0`、亮着的一行底 `#F3F7F8` 字 `#F95757`（交接单写的是浅红底，原稿是浅灰底红字，照原稿）、字标「PlayBook」`#F95757`「Studio」黑、搜索框底 `#F7F9FA` 字 `#808080`、黑按钮 `#1A1A1A`、浅灰按钮 `#E9F0F2` 黑字、输入框描边 `#D5DCE0`。主按钮原稿 `#F95757` 白字，对比度 3.2:1，过不了设计规范规则 4，带字的红按钮改用 `#D63A3A`（4.6:1），这是 publisher 的判断。字体用 Lexend 起头的一串系统字体，网站没有加载 Lexend，没装的电脑上退到 Segoe UI / PingFang。
- 演示的行为、文案、数据（`02-playbook/case-study/ai-起草助手-数据.json`）、物品图都没动；`dist/prototype.js` 只改了两处注释里的节号。按钮的主次用 CSS 按 `data-key` 结尾（`:accept`、`:place`、`:edit`、`:remove`）区分。

## 2026-11-25：Agent Matrix 重讲（5 节）（只合到本机，没部署、没推送）

- 依据：卡 20261124-009 本人选 C（整个案例从作品集讲起，游戏退成一节背景）；卡 20261124-012 本人选 A（大纲和标题）；卡 20261125-001 本人通过新正文。交接单 `../05-agent-matrix/portfolio/handoff.md` 第 13、14 节。
- 正文：`cases.py` 里 agent-matrix 整块由 `05-agent-matrix/portfolio/重讲-正文-生成脚本.py` 的数据生成后替换，没有手抄，一个字没改；逐句和 `重讲-正文.md` 核对过。改之前的 8 节原样冻结在 `05-agent-matrix/portfolio/重讲-沿用的旧文本.json`，生成脚本改成从它读旧句子，不再读 `cases.py`。
- 标题：`build.py` 的 `PROJECTS` 和 `CASE_TITLES` 换成「我先设计 AI 怎么问我，再用它改这份作品集。」/ “I designed how AI asks me. Then I used it to rework this portfolio.”；首页摘要直接用新导语（`CASES['agent-matrix']['deck']`）。封面图和封面标签没换。
- 节号怎么挪（旧 8 节 → 新 5 节）：
  - 新 01「背景」：旧 01 的「九个问题」图 + 旧 02 的飞书两张截图。旧 01 的「十四个 agent 分工」图不再放（源图和 webp 都留着）。
  - 新 02「搬到作品集」：新出的每天卡数图 + 旧 03 的示例审核卡，都放在原型前；审核中心小原型从旧 07 挪来，`#try` 锚点跟着到 02。
  - 新 03「改了什么」：新出的四组前后对照。
  - 新 04「重新定义」：旧 07 的撤回 8 秒两组图 + 批次图（203 张卡的处理记录）。
  - 新 05「下一步」：旧 06 的「当时在等的六张卡」+ 旧 08 的信任等级图。
- 新图和数据的时间：
  - `fig-trust-zh/en`：`05-agent-matrix/portfolio/figures/src/build.mjs` 重出，台账换成 `~/其他任务/claudestudy/ledger/trust.md` 2026-11-24 那版（逐格核对：编程 · 网页 × Claude = L1 · 连续 0/5 · 被纠正 3 次，其余格和 11-23 一样）。阶梯上亮的级别从台账里出现过的级别算（L0、L1）。
  - `fig-daily-cards-zh/en`：同一个脚本新出。数据 `~/其他任务/claudestudy/evidence/2026-11-24-agent-matrix-重讲-取数/cards_full.json`（北京时间 11-24 21:32 取），按卡片创建日（北京时间）数，11-15 到 11-24。重算脚本和结果在 `claudestudy/evidence/2026-11-25-agent-matrix-重讲合入/每天卡数-重算*`：作品集 10 天合计 181、全部项目合计 220，和正文对得上。柱顶的数是当天全部项目，深色是作品集。图上没有卡片标题和卡号。
  - 四组前后对照（`sources/work/agent-matrix/ba-*.png`，私有备份 `04-shared/网站原图/work/agent-matrix/`，`prov: original`，不放大，导出最大宽 = 原图宽）：
    - PlayBook：改之前 = `claudestudy/evidence/2026-11-15-PlayBook交互-02-桌面-配方编辑-拖动中.jpg`（11-15 一步一步走的那版）裁 (312, 69, 1218, 895)；改之后 = 本机 `/work/playbook/` 的 `[data-studio="recipe"]` 一块，1280 宽 1 倍截图，裁到 1110 高（2026-11-25 截）。
    - 首页封面：改之前 = 分支 `preview/covers-mbti` 提交 `8a5747a`（11-17 GMT 12:54，四张共用一种摆法，当天在卡 020 第 3 版被打回）的 `dist`，`git archive` 到临时目录起本机服务，四个作品的封面框各截一张（1440 宽 2 倍）拼成 2×2；改之后 = 提交 `971f168`（11-18 封面定稿）的 `dist`，同样截法拼法。两张都不含 Agent Matrix 的封面。
    - 兴业 SMT：改之前 = 提交 `68f2447` 的 `dist`（兴业和大通写在同一页）`/work/smt/` 第一屏；改之后 = 本机 `/work/smt/` 第一屏（顶部两个标签页）。都是 1440 宽 2 倍，只裁上下（去掉导航栏和项目卡以下），左右不裁。
    - The Commons Fridge：改之前 = `claudestudy/evidence/2026-11-18-冰箱v2一节合进网站-2-新06节-产品化-本机改后.png` 左边中文那一栏，裁 (25, 109, 988, 1074)，去掉证据图的标题和说明；改之后 = `05-agent-matrix/portfolio/cards/pics/13-线上-冰箱3D小样一节.png`（线上 07 节）裁到 08 节标签之前 (0, 0, 984, 1615)。没用本机还没验过的冰箱改动。
- 沿用旧证据的：`fig-sequence`、`fig-who-waits`、飞书两张、示例审核卡、撤回 8 秒三张、审核中心小原型和批次图，图和图注都没改，只换了挂的节号。
- 第二轮（2026-11-25）：
  - 03 节英文页换英文截图。`build.py` 的 `stack`：每项可以带第三个元素 `src_en`，英文页用它，没有就沿用中文图；`max-width` 取实际用的那张图的宽。01 节飞书、04 节撤回两组没带第三个元素，照旧。八张英文图 `sources/work/agent-matrix/ba-*-en.png`（备份同上），和中文图框同一块：
    - PlayBook 改之前：11-15 的证据只有一张英文页（`2026-11-15-PlayBook交互-07-桌面-英文页.jpg`，停在录屏第一屏，不是同一块），所以从提交 `a961374`（11-15 GMT 15:40，一步一步走的那版，`b8d3392` 起已换成能拖的编辑器）重建 `dist`，本机起服务截 `/en/work/playbook/` 的 `#try-recipe`（1280 宽 1 倍），点到第 4 步「Empty canvas」停住，裁 (7, 58, 913, 912)。拖动中的瞬间没截，用的是停在同一步的静止画面。
    - PlayBook 改之后：本机 `/en/work/playbook/` 的 `[data-studio="recipe"]`，1280 宽 1 倍，裁到 1150 高（英文换行比中文多，比中文图高 40）。
    - 首页封面：`8a5747a`、`971f168` 两个 `dist` 的 `/en/`，截法拼法和中文一样。
    - 兴业 SMT：`68f2447` 的 `/en/work/smt/` 和本机 `/en/work/smt/` 第一屏，裁的行和中文一样。英文页顶上那行小字本来就带「兴业」两个汉字，原样。
    - The Commons Fridge 改之前：同一张证据图右边英文那一栏，裁 (1017, 109, 1980, 1310)（左边留的边距和中文一样，下面裁到注释框下 37 px，和中文一样）。
    - The Commons Fridge 改之后：线上 `https://www.tobiefeng.com/en/work/commons-fridge/` 的 `#section-7`（2026-11-25 用无头 Chrome 截，1440 宽 1 倍，四周留 24 px），裁到原型块下沿 (0, 0, 984, 1722)。线上这一节现在的动图停在的帧和中文那张（11-24 截的 `13-线上-冰箱3D小样一节.png`）不一样，中文图没重截。
  - 02 节审核中心小原型：去掉标题「卡顶上多了一行：还剩几张。」和 Tobie 的注释「第 1 版我钉了两处……换到手机宽看第 2 版。」（中英都去），没补别的句子。右栏只剩宽度切换和两个工具按钮，`dist/styles.css` 的 `.rv__side` 改成两列两头对齐；手机宽本来就是一列。没有测试断言这两句。
  - 封面小样只是小样，网站封面没换（`build.py` `matrix_cover`、`fig-who-waits`、sources 和 manifest 都没动）。源文件 `05-agent-matrix/portfolio/figures/src/cover-sample.mjs`，不在 `prepare_assets` 的 `JOBS` 里；出图和首页卡片示意在 `05-agent-matrix/portfolio/cards/pics/15-*`。

## 2026-11-25：Agent Matrix 封面换成四个机器人（只合到本机，没部署、没推送）

- 依据：卡 20261125-007 第 4 版本人选 A（小样 1：笔记本居中，四个机器人连线）。前三版的打回意见和每版改了什么写在交接单 `../05-agent-matrix/portfolio/handoff.md` 第 12 节。
- 图从哪来：
  - 底图：Codex 生成（`05-agent-matrix/portfolio/figures/gen/k1-row-toys.png`，提示词 `prompts/k1-row-toys.txt`，出图记录 `k1-row-toys.log` 里有和 Codex 原图一致的 SHA-256）。四个机器人、连线和中间的空位是生成的。
  - 笔记本屏幕里的页面：本机网站的审核中心示例 `/demo/review-center/#/card/demo-04`，按它在封面上的实际大小直接渲染（1200×750 视口，设备像素比 0.933333，出图 = 屏幕的物理像素），一比一放进去，没有缩放。只有「示例项目」，没有真实卡片。
  - 四个名字标签（Claude、Gemini、Codex、DeepSeek）和笔记本外壳是合成页里画的 HTML，不是生成的。
  - 合成页：`05-agent-matrix/portfolio/figures/gen/compose-小样v4.html`（页面截图在同目录 `pages-v4/`），1200×788 两倍出图。正式版就是小样 1 原图，另存一份为 `figures/gen/cover-robots-正式版.png`。
- 进网站：`sources/work/agent-matrix/cover-robots.png`（2400×1576，私有备份 `04-shared/网站原图/work/agent-matrix/`）；`tools/prepare_assets.py` 的 `JOBS` 加 `agent-matrix/cover-robots`（最大宽 2400，质量 86，不缩）。`build.py` 的 `matrix_cover()` 换成这一张；首页卡片和案例页开头共用。
- 标签：`PROJECTS` 和 `CASE_HERO` 的 agent-matrix 换成 `cover-ill`（「原始界面 + 生成插画」/ Original UI + AI illustration），说明改成「Agent Matrix · 四个模型连到审核中心」/ “Agent Matrix · four models wired into the review center”。
- 中英文用同一张：审核中心示例只有中文界面（没有 `/en/demo/`，`app.js` 不分语言），所以英文页的封面屏幕里也是中文页面。卡上原定「英文版换英文页面截图」没做到，验收卡里写明了。
- 没动：`fig-who-waits` 还在原来那节当正文图；正文、其他封面、分享图（`share-zh.jpg` / `share-en.jpg`）都没换。
- 证据：`~/其他任务/claudestudy/evidence/2026-11-25-agent-matrix-封面换上/`（中英首页卡片 1440、首页精选前两张 1440、中英案例页开头 1440、中文首页手机 375）；`verify.py` 14 页、192 个本地地址，`errors: []`。

## 2026-11-25：`build.py` `VERSION` 换成 `20261125b`（交接单 ⑭ 补）

- ⑭（提交 ab061f0、dab7a30）改了 `dist/prototype.js` 和 `dist/styles.css`，`VERSION` 却还是上一次部署的 `20261125a`；这两个文件缓存一年（max-age=31536000），旧号会让来过的访客继续用旧的起草条脚本。换成 `20261125b`，重新构建只变了 12 个页面里 `styles.css` / `site.js` / `prototype.js` 的版本号。

## 2026-11-25：PlayBook 起草助手的框架照原稿比例，只缩字和图（交接单 ⑫，只合到本机，没部署、没推送）

- 依据：`02-playbook/portfolio/handoff.md` 第 4 节「⑫ 起草助手：框架照原稿比例，只缩字和图」；本人原话「不要更改原本划分的框架大小，可以调整文字和图片的大小」。尺寸从 ⑪ 那三张原稿里量（窗口按 1091 宽折算），数写在交接单 ⑫ 的 publisher 核对里。
- 改法：只改样式和滚动。宽屏（窗口 ≥840px）时窗口 `aspect-ratio:1091 / 614`，每一块写成「原稿像素 × `--sku`」（`--sku` = `100cqw / 1091`）；面板里的内容放进 `.dz-panel__body`，面板大小固定、里面自己滑；内容区（`.sk__page`）在窗口里上下滑，滚动条藏起来；重画面板时留住各面板的滚动位置，换页从顶上开始；编辑器打开时窗口边框、侧边栏、顶栏让开（`display:contents` / `none`），编辑器底图就是 16:9 的窗口。窄于 840px 不变（⑪ 的排法）。
- 没动：文字、颜色、流程、草案数据、正文、自查和评分规则、物品图、03 节三个演示、编辑器本身。
- 证据：`04-shared/qa/walkthrough/2026-11-25-playbook-起草助手-框架照原稿/`（无头 Chrome 真鼠标、真滚轮、真触屏、真键盘；`checks.json`、截图、3 张和原稿同宽并排的对比图、3 张半透明叠图、`boxes.json` 方框位置对照表）。

## 2026-11-25：PlayBook 起草助手的页面照 Studio 原稿的 Campaign 三页（交接单 ⑪，只合到本机，没部署、没推送）

- 依据：`02-playbook/portfolio/handoff.md` 第 4 节「⑪ 起草助手：页面照 Studio 原稿的 Campaign 三页做」；本人贴的三张原稿 `02-playbook/portfolio/figures/参考-本人贴图/studio-campaign-还没有活动.png`、`studio-campaign-新账号-空活动页.png`、`studio-campaign-活动列表.png`。没调 Figma，没抠原稿里的插画。
- 交接单原文的：空状态「You Don’t Have a Campaign Yet」「Create Your First Campaign Here!」「+ Create」（两种语言页都是英文）；「Untitled Campaign」「Left in 14 days」；输入框提示（同 ⑩）；三块面板名 Missions / Item Rewards / Crafting Recipes、All Tasks / Ongoing Tasks、「Start your first … here!」；「交出 … 得到 …」；「双击配方，在编辑器里打开」；「← 回到活动」/ “← Back to campaign”；Future Campaigns、草稿 / Draft、Scheduled On …；状态栏「点 Create，新建一个活动。」/ “Click Create to start a new campaign.”；说明第一句。
- publisher 写的：说明后两句（中「每个任务、每条配方都可以接受、改数量或删掉；改过以后，活动页下面会按现在的样子重新检查。双击一条配方，它会在 Studio 的配方编辑器里打开，可以接着拖。」英 “Every mission and every recipe can be accepted, edited (quantities only) or removed; once you change something, the campaign is checked again as it now stands, further down the page. Double-click a recipe to open it in the Studio recipe editor and keep working on it by dragging.”）；第一次选目标时状态栏「草案填进了活动页，往下滚能看到助手的自查。」；回到活动时「回到了活动页，{配方} 还是草案里的样子。」；Item Rewards / Crafting Recipes 面板的空状态句照原稿写成「Create your first item reward here!」「Create your first crafting recipe here!」。
- 原稿取色：页底 `#F7F9FA`、卡片白、红 `#F95757`、空面板虚线框底 `#FEF6F6`、「$60.21 TODAY」浅红底 `#FEEEEE` 字 `#F96C6C`、蓝标签 `#5784F9`。带白字的红按钮、红标签用 `#D63A3A`，蓝标签用 `#3D6FE8`（原色配白字不到 4.5:1）。
- 画法：空状态的两张叠着的活动卡和收益曲线用 HTML / SVG 重画，右边的插画换成柔和的渐变块；空面板里的插画换成七个白圆圈；活动封面和列表卡右边的图是每份草案一种色调的渐变块。原稿 Impressions / Money 那一块的位置放一句话起草条（只读输入框 + AI 星星图标，下面三张目标小卡）。顶栏右边 Pro Mode 开关、铃铛（红点）、圆头像、名字（选目标前写 Creator，选后写创作者名）、下拉箭头，`aria-hidden`；手机上只留铃铛和头像。侧边栏 Campaign 下面一级是活动名，在活动页时红字；侧边栏底下设置、退出两个装饰图标。
- 流程：开局空状态 → Create（「+ Create」在窗口第一次进屏幕时呼吸 3 次，⑩ 的提示从侧边栏 + 挪过来；减少动效时不动）→ Untitled Campaign、三块空面板（面板里的「+ Create」`aria-disabled`，点了只说「这个示意只演示起草。」）→ 选目标，面板填进任务、物品、配方，下面是自查、重新检查、为什么这样配 → 双击配方进编辑器（⑨），「← 回到活动」回原来的滚动位置 → 侧边栏 Campaign（侧边栏收起时用页面上的「← Campaign」）→ 活动列表只有 Future Campaigns 一张草稿卡，卡片回到活动页、改动都在；列表右上 Create 和侧边栏 + 都是重新建一个（这个示意只留一个活动）。⑩ 的 New Campaign 两张卡去掉。
- 没动：草案数据、正文五段、自查和评分规则、物品图、03 节三个演示、⑨ 的编辑器本身。
- 证据：`04-shared/qa/walkthrough/2026-11-25-playbook-起草助手-照原稿页面/`（无头 Chrome 真鼠标、真触屏、真键盘事件；`checks.json`、40 张截图、3 张和原稿并排的对比图）。⑩ 那份 `shots.mjs` 找的是 New Campaign 两张卡，不再能直接重跑，证据本身没改。

## 2026-11-25：PlayBook 起草助手从「新建活动」进入（交接单 ⑩，只合到本机，没部署、没推送）

- 依据：`02-playbook/portfolio/handoff.md` 第 4 节「⑩ 起草助手：从「新建活动」进入」；卡 20261125-004 本人选 A。编辑器开着时收起外层侧边栏是总控加的（编辑器本身就是一整屏 Studio，自带返回、物品库和标题，1440 宽时原来只有约 650 px 宽）。
- 交接单原文的：标题 `Campaign`、`New Campaign`；「从空白开始」/ “Start from blank”、「用一句话起草」/ “Draft from one sentence”；输入框提示「用一句话说出这次活动的目标」/ “Describe the campaign goal in one sentence”；状态栏「点 Campaign 旁边的 +，新建一个活动」/ “Click the + next to Campaign to start a new campaign”（publisher 加了句号）；「这个示意只演示起草」/ “This demo only shows drafting”（同上）；「← 新建活动」/ “← New campaign”；说明第一句和 04 节正文第一段那半句。
- publisher 写的：空列表那句「还没有活动」/ “No campaigns yet”；+ 的无障碍名称「新建活动」/ “New campaign”；两张卡的图标（一张纸、一段文字加两颗星，线条图标，自己画的）；说明后半句顺成「看助手起草的活动……双击一条配方，它会在 Studio 的配方编辑器里打开，可以接着拖」，去掉了「放上画布」。说明里交接单写的『』改成「」，和全站一致。
- 画法：标题照 Studio 定稿「New Challenge」页（大号粗体、白底卡片）；空列表是虚线框；「从空白开始」灰底灰字、`aria-disabled`，点了只在状态栏说一句；「用一句话起草」红底白字（`#D63A3A`，同采纳按钮）。输入框只读、不进 Tab 顺序，选目标后把那句目标填进去，草案出现在下面。
- 「+」：Campaign 那一项后面的真按钮；窗口窄于 720px 或屏幕 ≤820px 侧边栏收起时，同样的按钮在顶栏字标右边。窗口第一次进到屏幕（下沿往上 30%）时呼吸 3 次（1.5 秒一次，浅红光圈加浅红底）后停；点过就不再提示；`prefers-reduced-motion: reduce` 时不动。侧边栏其他项仍是装饰（`aria-hidden`）。
- 流程：每次进「用一句话起草」都是新的（目标、草案、改动清空）；「← 新建活动」回到两张卡，编辑器开着时也会先关掉。第一次选目标状态栏不说话（草案就在眼前），换目标时照旧说「换成了……」。
- 编辑器开着（⑨）时：外层侧边栏收起、顶栏留着并显示字标，编辑器拿整个窗口宽（1440 时约 832 px）；顶栏的 + 也藏起来。「← 回到草案」放回。390 宽本来就收起，不变。
- 没动：草案数据、自查和评分、物品图、03 节三个演示、⑨ 的编辑器。
- 证据：`04-shared/qa/walkthrough/2026-11-25-playbook-起草助手-入口/`（无头 Chrome 真鼠标、真触屏、真键盘事件；`checks.json` 和 32 张截图）。⑨ 那份 `shots.mjs` 默认开局就有草案，现在开局是空列表，那个脚本不再能直接重跑，证据本身没改。

## 2026-11-25：PlayBook 起草助手双击配方，在配方编辑器里打开（交接单 ⑨，只合到本机，没部署、没推送）

- 依据：`02-playbook/portfolio/handoff.md` 第 4 节「⑨ 起草助手：双击配方，在能拖的配方编辑器里打开」；卡 20261125-002 本人打回（「直接双击选择那个配方，配方就自动以之前拖拽的方式呈现」）。
- 去掉的：「放上画布」按钮、只读三栏（`canvasBlock`、`place`、`.dz-rz`、`.dz-ro` 一类），以及 `DRAFTER` 里对应的文案键。
- 新加的文案（中英成对，publisher 写，交接单只给了提示行和返回按钮的原文）：提示行「双击配方，在编辑器里打开」/ “Double-click a recipe to open it in the editor”、「← 回到草案」/ “← Back to draft” 是交接单原文；状态栏三句「{配方} 在配方编辑器里打开了。这里改的不会写回草案。」「回到了草案，{配方} 还是草案里的样子。」「{配方}已经删掉，恢复以后才能在编辑器里打开。」及英文是 publisher 写的。编辑器里读作、提示、拖放说明沿用 03 节原句；物品数量写成「糖果 × 5」。
- 编辑器：`recipeLab` 加了可选配置，不给时和原来一模一样（03 节三个演示的配置里没有这些键，`tests/test_drafter.py` 守着）：`items[].art`（物品用自己的图）、`start`（开局摆放）、`qty`（数量角标）、`odds`（几选一也显示概率）、`lib_tag`（物品库上的标签）、`heading`（顶上标题）、`sample`（「摆成录屏最后的样子」只在有样本时出现）。尺寸、上限、物品库八个位置都读 03 节 `STUDIO['playbook-recipe']`，只有产出卡高度改成 168（要放下概率条）。
- 打开的是草案当前的样子（`draftRules.asChanged`，访客改过数量的就是改过的数量）；编辑器里改的不写回草案，不重算自查和评分。
- 宽屏画面：录屏底图上 #Chargers 标签和八样物品那块、顶上「Craft Recipes 3」用同色块盖住（`#FCFCF9`，从 `live-recipe-03.webp` 取色），再写草案的标签、物品和配方名。手机宽度照 03 节的窄屏排法（物品库四列网格、点按）。
- 不给「放大操作」：编辑器在 `.sk` 容器里（`container-type` 会困住 `position:fixed`），放大后出不了窗口。
- 证据：`04-shared/qa/walkthrough/2026-11-25-playbook-起草助手-双击进编辑器/`（无头 Chrome 真鼠标、真触屏事件；`checks.json` 和 30 张截图）。

## 2026-11-25：作品集理解成本优化方案第 1 批（只合到本机，没部署、没推送）

本人贴来的要求：去掉「2026 补做」和多余的时间线，PlayBook 04 起草助手整节下线；只保留「2026 复盘」视角，青桔开头先预告。方案原文在 `D:/claudestudy/作品集理解成本优化方案.md`（只在这台 Windows 电脑上，不同步）。

- PlayBook：主线 01 一句话定义 → 02 动线 → 03 Studio → 04 App → 05 交付与 2026 复盘；原 06–10 收进「更多系统模块」（`'more': True`，见设计规范 Components 表）。01 第一句改成说清这是什么产品。原 04 起草助手整节删掉，代码和数据留着（设计规范规则 9）。05 节末尾加一段：空画布冷启动是当年没解决的问题，更好的起点可能是一句话说出活动目标、拿到按 Studio 结构起好的草案再改。App 一节去掉「2023 年 10 月下旬……三到四周」，上下文一节去掉「2023 年 10 月的」。图和演示的键 5–11 顺延为 4–10。
- Studio 三个演示：来源标签和说明去掉年份和「用代码重做」（`REBUILT`、`REBUILT_TAG`）；侧边卡去掉「可以自由操作」小标签、导语和注释卡，只留标题和三条编号短提示（`STUDIO[...]['how']`）。上面一段说明改短。
- 冰箱：v1.8 / v2.0 改成「展览期的网页原型 / 多租户版」；试用一段去掉 9 月 15、19、20 日，改成「告诉室友后四五天」；07 节去掉「2026 年 11 月，」；图名去掉「2026 年 9 月」。
- Agent Matrix：「11 月 15 日到 24 日」改成「十天里」；03 节四行标签、四张前后对照图去掉日期；04 节三行的左格从日期改成问题名（手机上读不了 / 答过又问 / 看不出进度）；05 节「11 月 24 日」改成「后来」；PlayBook 那行「改成用代码重做」改成「改成读的人可以自己操作」。注意：这一页的正文原来由 `05-agent-matrix/portfolio/重讲-正文-生成脚本.py` 生成，现在 `cases.py` 和脚本不一致，再跑脚本前要先把这些改动合进去。
- 青桔：摘要「结果」一行加一句，预告文末的 2026 复盘（激活、频次、留存三个指标重新做减法）。
- 首页：次按钮按点进去能做的事写——青桔「交互流程演示」、兴业 SMT「查看组件状态表」，其余「亲手试原型」（`build.py` 的 `TRY_TEXT`；案例页顶部按钮同样）。探索三张卡的小标签去掉 CDU / EAI 课程代号，改成「批判性设计 / 数据可视化 / 城市研究」。quantified 那张是 16:9 长条，裁成 3:2 会切掉左边的 Data，改成整张放（`object-fit:contain`，上下补原图底色 `#FFFAF0`）。
- `build.py` `VERSION` 换成 `20261125c`（改了 `styles.css`）。
- quantified 封面：标题不再被裁，但图里的英文小字还是糊的（要重新构图才能去掉，没做）。（2026-11-30 第 3 批做了，见文末）
- 没做（留到第 2、3 批，或要本人定）：各页文字墙和术语、SMT 拆分和气泡标注、iframe 高度、懒加载白框、冰箱 3D 图例；首页插画热点文案和 MBTI 那句；SMT 封面重做和卡 20261118-017 选的 S1 冲突，要本人定。


### 第 1 批第 2 版（本人打回卡 20261126-005 之后，同一天；只合到本机，没部署、没推送）

本人打回的原话要点：展开类的内容（审核中心、PlayBook）滑动时顶部要贴在顶上；滑动时整页跟着滑；左右布局里右边上方会留在上面。改的都是交互，不改内容，只有一句例外：

- 滑动窗（`'scroll'` 图，PlayBook 三张 Remix、Agent Matrix 审核卡）滑到头不再带着整页走（`styles.css` `.shot-scroll__view` 的 `overscroll-behavior` 从 `auto` 改成 `contain`）。
- Agent Matrix 审核卡那张：除了原来的顶部那行和左菜单，底部决定栏也不跟着滑（`'bottom'`、`'fade'`），右栏先跟着上去、到导航下面停住（`'sticky'`，`site.js` 给 `--st`）。数字是在 2880×3674 原图上量的卡片边：右栏 x 1944–2722、y 530–1638，停在 112；决定栏连同上沿渐变 228 高，渐变 72。
- PlayBook「更多系统模块」：点开后那一行吸在顶栏下面（`top: 69px`）；吸住时点收起，页面回到这一行（`site.js`，用 `scrollBy` 不用 `scrollIntoView`，因为页面 `scroll-padding-top: 96px` 会多留一段空）。
- 审核中心小原型：同步审核中心本身 `web/style.css` 末尾「卡片页滑动」一段（电脑版最上面那行导航贴顶、右栏贴在它下面，右栏比一屏高就在栏里自己滑，最大高度减掉卡片底下 56px 留白，滑到底不被推到导航下面）；`mock.js` 嵌在案例页里时给根元素加 `overscroll-behavior: contain`。审核中心本身没部署。
- 删一句防御句：「交易与交换」最后一句「交易市场和以物换物这部分经过了评审，保留在方案里。」（英文同删），违反卡 20261116-007 本人定的「页面不写防御句」，是复核时看到的。
- `VERSION` 换成 `20261125d`。
- 本人通过第 2 版时圈了吸住的标题条两头：下面图框的描边和阴影比正文宽一点，从标题条左右两头露出来，像贴着模块名和减号的两条竖线。吸住的那一行改成左右各伸出一个 gutter（电脑 24px、手机 16px），字和按钮不动，底线仍是正文宽（`styles.css` `.case-module[open]>summary`）。无头 Chrome 中英 × 1440/1280/1024/900/390 量过：两头外侧 6px 宽的一条只剩一种颜色（改之前 5–6 种），页面不横向溢出；`verify.mjs` 46 条全过。没换 `VERSION`（`20261125d` 还没部署过）。证据在 `04-shared/qa/walkthrough/2026-11-25-理解成本优化-第1批-第2版/通过后小修/`。

## 2026-11-26：作品集理解成本优化第 2 批（PlayBook；只在本机，没部署、没推送）

照 `04-shared/作品集理解成本-新方案-2026-11-25.md`「第 2 批」8 条做（卡 20261126-005 本人「新的方案通过」；第 2 条选「挪进主线」）。内容都是页面上原有的图和字重新排，没有加新事实。

- **主线**：二创与联名（Remix）从「更多系统模块」回到主线 05，复盘变 06。原「反馈与协作」模块拆掉：「小进度不弹全屏」做成 04 App 里的第二个决策块（`cases.py` 04 节的 `'then'`，四行决策原样搬过来），配图是原来那组三张（首页 +N、只看活动、领取弹窗），图注换成三条编号说明；原来那两段正文删了（说的就是决策块四行）。
- **更多系统模块**：剩三行，每行左边一张关键屏小图（`thumb-context` 取 `V2/app-search.png` 顶部、`thumb-showcase` 取 `app-showcase-filled@2x.png` 中段、`thumb-trading` 取 `app-barter-request.png` 顶部，`tools/prepare_assets.py`）。
- **03 Studio**：三段还原演示用 Tab 切换；导览和三段录屏收进「看当年的录屏」，点开前不请求封面和视频。开头一句改成「三段交互按原稿还原，没有固定顺序，可以随便拖、来回调。」（删「原始录屏在下面」）。
- **04 演变条**：两大（废案熔炉 `app-furnace-draft` + 团队最终版 `team-inventory`）并排，五版原条收进「看全部 5 版」。
- **编号**：合成确认框（3 个）、轻提示与领取弹窗（3 个）、展示柜三态（各 1 个）、以物换物（2 个）。说明文字是原图注的拆分转述。展示柜和以物换物两张的标签缩短（「未填充」「推荐选择」「发起交换」）；展示柜那条图注去掉（编号说明替代），以物换物共用的图注照旧。
- **图片减重**：三张录屏封面 `dist/assets/motion/{recipe,items,comments}-poster.webp` 从 1920 / 2880 宽缩到 1280 × 720、WebP 质量 82（580 / 1131 / 610 KB → 99 / 64 / 80 KB），一次性处理，不在 `JOBS` 里；原视频不动。Remix 五张页面上用 `studio-remix-*-1200`（1200 宽，共约 338 KB），点放大才加载原来的 2400 宽（`data-full`）。案例正文里的图没到时用页面底色占位（`site.js` `is-wait`）。整页所有图（含折叠区和封面）2.94 MB。
- `VERSION` 换成 `20261126a`。
- 证据：`04-shared/qa/walkthrough/2026-11-26-理解成本优化-第2批/`（`verify.mjs`、`verify.json`、截图）。

## 2026-11-27：PlayBook 按「先 App 后 Studio」重排（卡 20261127-003 本人选方案 A；只在本机，没部署、没推送）

照 `04-shared/作品集-PlayBook故事化方案-2026-11-26.md` 方案 A 做。第 2 批的代码不回滚，在上面改。

- **顺序**：01 问题 → 02 先接手 App → 03 App 的两个决定 → 更多系统模块 → 04 转折 → 05 Studio → 06 二创与联名 → 07 交付与 2026 复盘。`figures.py` 的键跟着挪：App 两个决定 3（小进度 `'3b'`），更多模块 4–6，转折 7，Studio 演示 `section_demo` 8，Remix 9，团队 UI 10。
- **01**：开头一段新写，讲问题和 PlayBook 是什么（换主阵地时粉丝流失、粉丝牌和等级消失、长期支持看不见，都是原 01、原画像里已有的事）。原 02 的画像来源一段和三张画像卡挪到 01。原 01 的「配置 / 参与 / 表达」三步删掉。
- **02**：只加了开头一句「我先接手手机端 App 的改版。」，其余是原 02 的两段；原 02 的 insight 删掉。**功能架构图拿掉**（2024 年秋整理时画的，只画了 App），图和导出设置留着。
- **03**：原 04 App。删了「合成三个状态」那段正文（说的是下面原型里点得到的东西）。两大并排 +「看全部 5 版」挪到合成原型上面（`'before_demo': True`）；合成原型收进一个 Fold「亲手点一遍合成的三个状态」（`prototypes.py` `section_demo('playbook', 3)`），原型本身没改。方案里写的是「三个合成状态图收进看全部」，那三张状态图其实就是这个原型，所以整个原型收起来，不拆。
- **04 转折**（新）：一段话用自己的话讲转折，没放 12 月 5 日那张待办原图（作者没确认）。配图 `duo`：App 活动详情线框（第 2 段上锁）↔ Studio 任务画布。两张都从 Figma 按 2 倍新导出：App 取文件 `3IhJOmCVR6WC8mJYbbYLA7` 节点 `704:62283` 四屏里的第 3 屏（`app-wire-mission-locked`，780 × 1732）；Studio 取文件 `XDyOn5545LrSOsCwqUcED7` 节点 `5562:30168`（`studio-mission-nexus`，1600 × 900）。原图放在 `sources/work/playbook/`（不进仓库）。图注只讲分段结构对得上，不说 Studio 的 Rewards 就是 App 的「最后领取」。
- **05 Studio**：第一段开头加一句「活动页把一场活动的任务、物品和配方放在一起，三种规则用的是同一种画布。」演示和「看当年的录屏」不变。
- **06 Remix**：主线留作品详情（框选批注）和创作者联名两张；挑战列表、新建挑战、挑战页收进一组页签（新图类型 `'tabs'`，`build.py` `figure_html`，样子和行为照 Studio 三段演示的 Tab：`prototype.js` `liveset()`、`.clips__tabs`；藏着的图点开前不加载）。
- **滑动窗修了一处**：页签里藏着的滑动窗初始化时高度是 0，被当成「已经滑到底」，切过去后「可上下滑动」提示和底部渐隐不出来。`site.js` 加了 `ResizeObserver`，面板显示时重新量。
- `VERSION` 换成 `20261127a`。
- 页面长度（无头 Chrome，什么都不展开）：中文 1440 宽 21.0 → 18.4 屏，英文 22.3 → 19.7；中文 390 宽 27.4 → 25.2，英文 30.3 → 28.0。方案稿里「合计约 9 屏」是估错了。
- 证据：`04-shared/qa/walkthrough/2026-11-27-PlayBook方案A/`（`verify.mjs`、`verify.json`、截图）。

### 第 2 版（本人打回卡 20261127-004 之后，同一天；只在本机，没部署、没推送）

照 `D:\claudestudy\PlayBook改版修改清单-电脑端优先-给Claude.md` 做，电脑端 1440 优先，390 只查不横向溢出、不报错。`5a82eca` 不回滚，在上面改。

- **顶部摘要**：「问题」改成先讲创作者换平台时粉丝支持留不下来、PlayBook 让创作者自己配规则把粉丝接住，再讲规则越自由越难看懂；「我的关键决定」按先 App（五个视图串成一条回访链路、合成先看代价再确认、小进度不弹全屏）后 Studio（画布上能看懂因果的积木）重写。中英一起改。
- **角色句**：01 第二段、06 首句里的「我负责……」删掉，顶部写过一次。
- **05 首句**收窄成「任务和配方用的是同一种画布」（页面上只放了这两种画布，物品没有）。
- **01 图名**改成「PlayBook 的两端 · 创作者 Studio 与粉丝 App」；**03 演变图名**改成「合成界面的演变 · 从熔炉到配方列表」。
- **03 两大限宽**：`duo` 新键 `'max'`（整行最宽 px），这里 660。中文 1440 宽 03 节 4.16 → 3.73 屏。
- **04 转折**：1440 宽时 App 线框只有 171px 宽、字看不清。改成 `stack`：上面一行 App 两屏并排（第 1 段进行中、第 2 段上锁，每张最宽 270px），下面 Studio 任务画布满宽。新加的「第 1 段进行中」取 Figma 文件 `3IhJOmCVR6WC8mJYbbYLA7` 节点 `704:62283` 四屏里的第 2 屏，2 倍导出（`app-wire-mission-s1`，780 × 1732），原图在 `sources/work/playbook/`。放大按钮在图下面那行，不再压住 SURE 和 Upload。`stack` 的条目新支持 `{'row': [(图, 图名), …], 'w': 每张最宽}`。
- **06 Remix**：页签组挪到作品详情前面（和正文「发起挑战 → 审稿 → 联名」顺序一致），上面加一行引导标题「发起和管理挑战」（`tabs` 新键 `'head'`）。
- **「可上下滑动」提示**从窗口左下角挪到图名那一行右边（`frame_label()` 新参数 `extra`），不再压住界面；滑到底照旧隐去。只改 PlayBook：Agent Matrix 那张审核卡归另一条线，先不跟，页面除版本号外没变。
- **删掉没用的字段**：`cases.py` 03 节的 `phones` / `caption`、05 节的 `image` / `caption`（`build.py` 不读）。
- **检查**：`tests/test_prototypes.py` 的出处、滑动窗、固定界面三项测试改成连页签里、折叠里、stack 行里的图一起查；滑动窗测试加了「有图名时提示在图名行里」。仓库根 `04-shared/tools/walkthrough/check_figures.py` 改成递归查各种图类型（以前跳过 duo、stack、tabs），exit 0；多出的一条提醒是原来就有的：「看全部 5 版」里 `early-ui` 390 × 812 两侧裁掉 4%。
- `VERSION` 换成 `20261127b`。
- 页面长度（无头 Chrome，什么都不展开，第 1 版 → 第 2 版）：中文 1440 宽 18.4 → 18.9 屏，英文 19.7 → 20.2；中文 390 宽 25.2 → 24.8，英文 28.0 → 27.7。1440 变长是因为 04 从 1.06 屏变成 1.91 屏（App 两屏放大到看得清）。
- 证据：`04-shared/qa/walkthrough/2026-11-27-PlayBook方案A-第2版/`（`verify.mjs`、`verify.json`、`before-after.json`、截图）。没测：4G 慢网、真手机、Safari。

## 2026-11-27：05 Studio 加回「活动页」模拟（卡 20261127-004 本人意见，拍板卡 20261127-006 选 A；只在本机，没部署、没推送）

本人原话：活动页是 Studio 核心的页面和功能；之前模拟的问题是没搞清哪些地方能滑、呈现方式不符合定下的交互：mission、item 和合成配方分别可以滑，查看 item 详情是 hover 悬浮看，点击直接跳到物品详情。

- **原稿**（Figma 文件 `XDyOn5545LrSOsCwqUcED7`，PlayBook Studio）：活动页 Final pages `5685:4981`「Christmas Special Campaign」（1440 × 810，2 倍导出 `campaign-5685-4981@2x.png`）；任务栏 `5685:5034`（2 倍）、物品网格 `5685:5151`、配方网格 `5685:5223`（3 倍）；物品详情 Demo `5101:40697`（2 倍）；悬停卡 `2162:19352`（默认）和 `1368:21372`（带三档价格）；交互稿 `4926:19301`（悬停时卡浮在哪）；组件集「物品栏」`1263:13611`（64 / 悬停 72 加阴影 / Create / 警告）。导出放在 `portfolio-web/sources/work/playbook/campaign/figma/`（不进仓库，`./网站原图.sh save` 存档）。
- **网格最后一行**在 810 页底下面，Figma 导出不画，这 5 格用格子自己的图片填充（`items-row6-*.png`，照 Figma 的 cover 裁）。
- **切图**：`tools/extract_campaign_parts.py` 把两张网格按 64 px 格子、3 倍切圆，存 `icons/*.png`（40 个：37 件物品、配方栏 2 个警告格、虚线 Create），拼成一张 8 × 5 的 `icons.png`；从任务栏导出裁出第一张任务卡和 Create 条（第二张卡原稿里一样）；`contact.png` 是带编号的对照表，核名字用。没有画任何东西。格子的 slug 列表只有一份，在 `prototypes.py`（`CAMPAIGN_ITEMS / RECIPES / ROWS / SPRITE`），切图脚本也读它。
- **导出**：`tools/prepare_assets.py` 的 `playbook/campaign-page`、`campaign-item`（2400 宽）、`campaign-icons`（1536）、`campaign-mission-card`、`campaign-mission-create`。
- **切圆丢了原稿格子外面那圈淡阴影**，用 CSS `box-shadow` 补回（`0 0 8px rgba(0,0,0,.09)`），颜色对着原稿网格看的。
- **名字（选 A）**：红耳机 `Lofi Girl’s Red Headphones`（详情页）、纸鹤 `Lofi Girl’s Paper Crane`（录屏 live-items-02）、磁带 `Lofi Cassette Tape`（`1368:21372`）用原稿名；十一个徽章用印着的字（#LET’S TALK、#GAMES …）；其余 23 件按图起英文短名（Cat、Rocket、Corgi Loaf …），中英文页都用英文。
- **悬停卡（选 A）**：纸鹤用录屏的价格 $23.4 和三档 $20 / $30 / $50（版式照 `1368:21372`，档位数 80/100、90/100、95/100 和条长照这张）；其余（含磁带）照红耳机那张：0.03$ (241sold24h)、Introduction 占位句、No Sales Channels、Create Your First Sales Channel。卡是 HTML 重画的，尺寸、颜色从两张悬停卡量；警告三角和空盒图标是 SVG。
- **物品详情（选 A）**：底图就是 `5101:40697`；点红耳机原样显示；点别的物品，用白块盖住标题、图片框、描述三处，写上这件的名字、放这件的图标，描述留空。标题后面两个头像和图片框角上的铅笔从同一张底图里截回来，位置不变。
- **字体**：站里只自带 Atkinson，原稿字体用退路（标题 Roboto → Segoe UI → Arial，数字 Anton → Impact，地址 Consolas），Windows 上实际是 Segoe UI / Impact。
- **没做**：任务卡点击（原稿有任务详情页 `5562:30762`，本人没提）、配方详情页 `5562:57621`、物品详情页里的 Tab、编辑按钮（都是底图，不能点）。
- `tests/test_drafter.py`：去掉整个类的 skip，删掉要在页面上找起草助手的 7 条（双击、草案规则、新设计示意说明、评分、04 节位置、窗口装饰、从 Create 进入），`test_every_item_has_its_picture` 去掉查 section_demo 的两行；剩 8 条，全过。新加 `tests/test_campaign.py`（12 条）。全部 41 条通过。
- `VERSION` 换成 `20261127c`。
- 证据：`04-shared/qa/walkthrough/2026-11-27-PlayBook-Studio活动页/`（`shots.mjs`、`checks.json`、`run.log`、截图；原稿对照图在 `原稿/`）。无头 Chrome 1440 中英：三栏真滚轮各自滑到底再滑回顶，页面 scrollY 一直不变，别的栏不动；悬停出卡、图标 1.125 倍、卡在页内；点物品进详情，返回后三栏位置和焦点都回来；任务卡点了不动；Tab 到物品出卡、Enter 进详情；重来。390 中英：不横向溢出、不报错、点一下进详情、不出卡。没测：真手机、Safari、4G。
- **2026-11-27 后来：悬停卡换成小卡片。** 上面照原稿重画的悬停卡 582 宽、352～468 高，一出来压住 49 个物品，卡 20261127-007 打回（「物品栏太大了，会影响其他物品的查看……做一个新的小卡片」）。先出图交卡 20261127-008（稿、对照图、规范在 `04-shared/qa/walkthrough/2026-11-27-PlayBook-Studio活动页-小卡片/`），通过后改进网站：216 宽，留物品名（红三角照原稿）、现价和 24 小时成交、销售档位（纸鹤三档，条长按 80/100 这类数算；其余 No Sales Channels）；去掉大图、钱包地址、Introduction 占位句、Create Your First Sales Channel、各档 First / Second / Third Price 字样。贴物品右边 10 px、和格子顶对齐，放不下到左边，底下不出画面。`prototypes.py` 里 card 只留 price / sold / none。`tests/test_campaign.py` 加 1 条（共 13，全部 42 条通过），`shots.mjs` 加记卡的尺寸和压住几个物品：1440 中英都是 216 × 118（纸鹤 216 × 160），压住 8～9 个。`VERSION` 换成 `20261127d`。

## 2026-11-28：Agent Matrix 03 节拆短、04 三行、一张卡走一圈（做法单；只在本机，没部署、没推送）

照 `05-agent-matrix/portfolio/03节拆短-做法单.md` 做（第 1、3、2 部分；第 4 部分 02 小原型加 AI 初审卡没做）。时间都是北京时间。

- **03 节**：原来三组前后对比（四个画框标签 PlayBook 配方编辑等）收成一个前后对比框（首页封面改前 / 改后，拖动或点「改之前」「改之后」），下面三条横向小图折叠行（PlayBook、兴业 SMT、The Commons Fridge），点开是原来那组前后对比，原图注挪进折叠里。SMT 那组加了一个编号。
- **01 节**：两张飞书看板截图收进一条折叠行「当时的飞书看板」，原图注不变。
- **04 节**：三条折叠行（每张都从头读 / 进度不是一条线 / 没交卡的看不到）+ 一句「后来翻它退回的 34 次，66 条意见里 45 条是同一类：卡上写的话比证据多。」；事实卡「交付」加「AI 初审、项目时间表」。
- **05 节**：加两句（各类活在哪一级，照 `~/其他任务/claudestudy/trust.md` 2026-11-27 那版；「给结论的也只有我一个人」）。台账里「设计-生图」没有记录，开工提示按最低一级算，所以写「设计三类还在最低一级」。
- **「一张卡走一圈」**（`#how`，`prototypes.py` 的 `loop()`）：一开始 / 现在 / 往后加三种状态，字照做法单的表。
- **审核中心截图（五张，都是示例数据，1440 × 900 的 1 倍截图，只裁掉侧边栏、不缩放）**，原件在 `~/其他任务/claudestudy/evidence/`：
  - `rc-first-src.png` = `2026-11-26-AI初审/截图/1440-浅色-2-有问题的卡.png`
  - `rc-lines-src.png` = `2026-11-26-谁在干-验收/截图/1440-浅色-只有没动静的.png`。做法单原定 `2026-11-25-时间表分线/` 的「新-1440-浅色」，那组里是真卡标题，换成这张示例数据的分线时间表。
  - `rc-who-src.png` = `2026-11-26-谁在干-验收/截图/1440-浅色-有人在干（额度用完那行是造的）.png`，裁掉第一行（「额度用完」是测试时造的状态）。
  - `rc-proj-src.png` = `2026-11-24-项目搁置/1440-浅色-1-项目管理页.png`
  - `rc-model-src.png` = `2026-11-26-初审模型/截图/1440-浅色-2-改过以后.png`
  - 「部署后-线上数据」两个文件夹是真数据，没用。
- **小图**：三条 03 折叠行的小图从各组「改之后」左上角裁 16:10；飞书看板小图从 `feishu-kanban.png` 左上角裁；04 三张小图从对应的审核中心截图裁。对比框用 1904 宽的 `-w` 那份。都在 `tools/prepare_assets.py`。
- **联系区邮箱**：`build.py` 不再写死，从环境变量 `SITE_EMAIL` 读（本人定，见 README「Build and check」）。
- `VERSION` 换成 `20261128b`。证据：`~/其他任务/claudestudy/evidence/2026-11-28-作品集-AgentMatrix-03拆短和一张卡走一圈/`。
- **11-28 后来：03 节不再直接引本人原话。** 卡 20261128-002 本人打回（「我写一处页面改一处那一块不要直接用我的原话太过于口语化了」）。03 节四行加粗的句子和封面那段引语都改成转述，去掉引号，意思照原话：封面「四张封面不要都用同一种风格」、PlayBook「演示只能照顺序点，和直接放视频没有区别」、SMT「兴业和大通是两个交易系统，一个手机端、一个电脑端，要分开讲」、冰箱「页面 UI 效果不够好，换一种呈现方式，这一版先搁置」、封面那段「只看文字描述，我想象不出做出来的样子，请先出一版风格给我看」；开头一句「写的一句话」改成「提的一条意见」。原话出处没变（各自的审核卡）。04 节里的两句原话（「我不知道这个具体要改什么」「感觉没什么差别啊」）本人没提，没动。

## 2026-11-28：Agent Matrix 07 节原型封面按框宽换图（卡 20261128-003 本人选 A；只在本机，没部署、没推送）
- 新原图 `sources/work/agent-matrix/review-demo-poster-phone.png`（861×1949）、`review-demo-poster-tablet.png`（1250×1440）：在本机网站上点「在这里运行」后按框截的审核中心示例页（8 张示例卡，虚构项目、虚构标题），手机 375 宽 3 倍、平板 768 宽 2 倍。截图脚本 `~/其他任务/claudestudy/evidence/2026-11-28-作品集-AgentMatrix-演示封面窄屏/脚本/shoot-poster.mjs`。电脑那张 `review-demo-poster.png` 不变。
- 哪张显示由 `dist/prototype.js` `reviewDemo()` 按框宽挑（<440 手机，440–800 平板，其余电脑）。详情见 `../05-agent-matrix/portfolio/handoff.md` 第 18 节。

- 2026-11-29 补记：本人说部署后，上面这次封面改动已随 20261128c 版部署到 www.tobiefeng.com（EdgeOne，部署编号 dp4m71ly1589）；portfolio-web 仓库仍未推送。

## 2026-11-29：PlayBook App 部分只放团队成品图（卡 20261129-005 稿已过；只在本机，没部署、没推送）
- 本人 11-28 定「Finished screens only」：前期 App 部分只放最后的成品图，不放本人的中保真线框（不折叠、不重画）。稿卡 20261129-005 第 1 版照 Gemini 意见打回，第 2 版通过（本人意见：「检查一下gemini提的问题，没有的话就给通过了，有的话就进行修改」）。Gemini 第 2 版又挑了两处，代码里一起改了：以物换物两个钉对到栏头、04 活动详情两屏等高。
- **成品图来源**：Figma App UI 文件 `y00wJNpxhYZT2JMmOcXeEf`「UI Pages」页（另一位设计师的 UI，本人做 UX）。UX 文件里紫色的「UI Design」页是早期 UI，不是成品。2026-11-29 用 Figma MCP 按 2 倍导出，原图放 `sources/work/playbook/ui-<名>@2x.png`（25 张），JOBS 在 `tools/prepare_assets.py` 顶部。节点：
  craft-zero `195:3307`、craft-ready `303:8355`、craft-quick `303:10289`、craft-confirm `303:13742`、home-daily-done-long `109:5104`、home-popup `109:2579`、inventory `496:3034`、search-global `392:45525`、search-creators `392:45696`、missions `60:12688`、mission-detail `303:22477`、mission-partial `319:17478`、profile-empty `366:25318`、profile-filled `191:3974`、profile-other `194:1665`、market-search `319:23544`、market-sell-orders `366:15294`、market-data `381:7377`、market-sell `319:25451`、barter-all `365:9279`、barter-1to1 `385:12569`、barter-received `365:12983`、barter-done `391:3183`、demo-flow `980:16677`（团队演示稿，5731×3418 缩到 1600 宽）。
  `ui-home-progress@2x.png` 不是单独的节点：从首页长图 `1:4`（780 宽）裁 y 0–2048，到 Daily Missions 整块为止。
- **换了哪些**（`figures.py`）：01 右边手机 → `ui-missions`；02 只改图注；03 熔炉废案和「看全部 5 版」折叠 → 合成 4 屏；3b → 首页上半截、领取之后、领取弹窗；上下文 → 背包、全局搜索、搜索结果 3 屏（首页那屏只在 3b 出现）；展示柜 4 个状态 → 3 个（成品里没有「推荐选择」）；交易市场、以物换物 → 各 4 屏成品；04 活动详情两屏 → 成品；07 结尾 3 张团队图（已分散进上文）→ 团队演示稿。App 成品图都挂「团队 UI」来源标记（`prov: 'team'`）。
- **撤下**：03 合成三个状态的可点原型（`prototypes.py`），它用的是中保真线框。`flow("playbook-craft")` 和素材都留着，没删文件。原来的 `app-*`、`team-*` 图也都留着（封面拼贴还在用 `team-home`、`team-inventory`、`team-mission`）。
- **正文**（`cases.py`）照成品改了三句：3b「小进展只在右上角留一个小标记，点开才看细节」（成品是「15m ago」小标记）；展示柜「三个状态：未填充、已填充、访客视角」；交易「上架前逐件填价格（附建议价），底部列出总价；发起交换时把会失去和会得到的物品分成上下两栏，再发出」（成品没有购买确认屏，第 4 屏是上架出售）。「约 27 屏线框」那句是本人的 UX，留着。
- **02 流程图**小标题「AFTER · 我的 App UX 线框」→「AFTER · 我的 App UX」（英文去掉 WIREFRAMES）。生成脚本 `02-playbook/portfolio/figures/src/build_flow.py` 只能在 Mac 上跑（字体和 Chrome 写死 Mac 路径），这次没重跑：在 Windows 上把两张 2 倍 PNG 里这两个词所在的白底区域直接涂白，脚本里的字同步改了。下次在 Mac 上重跑结果一样。
- **钉的位置**（按显示出来的那块算，见 `figures.py` 注释）：3b 首页 `(88, 36.2)` 在「15m ago」旁、`(58, 78)` 在 Daily Missions 标题后，弹窗 `(88, 85)` 在 Sure 右端；展示柜 `(22, 60.5)` 在 One-click Show、`(91, 47)` 在展示架右端；以物换物 `(88, 25)` 在蓝色 You's Item 栏头、`(88, 62)` 在橙色 Tobie's Item 栏头。
- **已知重复**：案例顶部封面拼贴的团队首页、背包、任务和下文是同一屏，封面不在这次范围。
- 证据：`~/其他任务/claudestudy/evidence/2026-11-29-作品集-PlayBook-App成品图/`。

## 2026-11-29：Agent Matrix 照 PM 面试官清单的修正（只在本机，没部署、没推送）
- `agent-matrix/fig-trust`（中英）重出：数据照 `~/其他任务/claudestudy/ledger/trust.md` 2026-11-29 那版（上一版图上标的是 2026-11-24）。`agent-matrix/fig-who-waits`（中英）重出：只换了图底一句话，六张卡的数据没变。生成脚本还是 `05-agent-matrix/portfolio/figures/src/build.mjs`，原图拷到 `sources/work/agent-matrix/` 和 `04-shared/网站原图/work/agent-matrix/`，`tools/prepare_assets.py` 只重导这四张。
- `fig-who-waits` 的图名从「当时在等的六张卡」改成「做游戏时在等的六张卡」。上面 2026-11-17 那节写它是「封面（临时）」，那是当时的情况；封面早已换成 `agent-matrix/cover-robots`。
- 正文四处卡数各加了统计范围（所有项目 / 作品集 / 头四天 / 11 月 18 日起），数字出处没变。批次图导语里的 2 张、5 张是 `sittings.json` 按 15 分钟、60 分钟间隔实算的中位数。
- 01 节两张飞书截图各有各的替代文字（`figures.py` 的 `'alts'`），图没换。
- `VERSION` 换成 `20261130a`。详情见 `../05-agent-matrix/portfolio/handoff.md` 第 19 节；证据 `~/其他任务/claudestudy/evidence/2026-11-29-作品集-AgentMatrix-PM面试官清单/`。

- 2026-11-30 补记（北京时间 06:21）：本人说「Deploy everything now」，上面 PlayBook 成品图（代码卡 20261130-003 已过）和 Agent Matrix 照 PM 面试官清单的修正（验收卡还没给本人看；部署时工作目录里还有那边没提交的 figures.py 钉位改动，一起发了）随 20261130a 版部署到 www.tobiefeng.com（EdgeOne，部署编号 dpvuitd6sl6w）。部署前 publish.sh check 通过、重建后 verify.py 通过；部署后中英首页、PlayBook、Agent Matrix 6 页线上和本机 dist 逐字节一样。之后本人说推送，portfolio-web 已推到 c37c4f7（北京时间 2026-11-30 早上 7 点前）。

## 2026-11-30：Agent Matrix 照卡 20261130-004（本人选 A）改的 P1
- 02 节「一张审核卡」从滑动窗换成解剖图。图还是 `agent-matrix/review-card` 原图，没重出、没重导；英文页用同一张中文卡图。五个圆点的位置写在 `figures.py` 那条的 `'anat'` 里（占卡图宽高的百分比：① 52.5/5.7，② 83.9/16.0，③ 32.8/59.3，④ 29.4/15.0，⑤ 91.5/31.0），①–④ 出处是 `~/其他任务/claudestudy/evidence/2026-11-29-作品集-AgentMatrix-PM面试官清单/P1-拍板/五问位置.md`，⑤ 照卡上写的挪进「你定了以后」框里。五行短注是审核卡必答的五个问题，和页面 02 节正文里的五问是同一组。
- 6 处文案的数字都是页面上原来就有的：181 张、中位 38 分钟（02 节）；另一个模型先查、每 5 张抽 1 张（「怎么搭的」图里「AI 初审」「交之前 Codex 先查」两块的原文）；改网页、写小工具两类放手（`ledger/trust.md` 2026-11-29）。逐条出处见同一目录 `P1-拍板/文案草稿-中英对照.md`。
- 「怎么搭的」图切到「现在」不再标橙点和「新加的」图例（推翻卡 20261127-009 选 A）；首页 AI 产品经理那一版标题下那句换了（推翻卡 20261118-022 那句）。
- `VERSION` `20261130b`。上面那条部署补记写的「20261130a 版」不对：06:21 那次部署传的是工作目录，这一节的改动已经在里面，线上是 `20261130b`（06:24 核对，线上四页和三个 js/css 与本机 dist 逐字节一样）。详情见 `../05-agent-matrix/portfolio/handoff.md` 第 19 节。

## 2026-11-30：Agent Matrix、The Commons Fridge、青桔三张封面换成 Figma 稿（卡 20261130-007 本人选 A；只在本机，没部署、没推送）

- 依据：卡 20261130-007 本人选 A，意见原话：「新页的项目就不换封面了，其他的更换封面就好了封面的更换也会影响到在 agent 那个项目中的一些描述，你把它对应进行修改就好了」。「新页」读成「兴业」（语音转文字），所以兴业 SMT 的封面没换；这个读法写在验收卡上请本人确认。PlayBook 这一轮本来就不换。
- 三张稿在 Figma 文件 `uxgTEGzAj6ERQgUn0Pthok`（「作品集封面 第二轮 2026-11」）的「02 封面稿」页：AM-2b（`12:53`）、CF-1（`1:62`）、QJ-1（`1:76`），都是 1600×1050。导出用的是同一页右边的副本（去掉圆角，等比放大 1.5 倍，2400×1575，原稿没动）：中文 `18:2`、`18:78`、`18:91`，英文 `19:2`、`19:78`、`19:91`。英文副本只换了画在图上的小标（AM：Approved、One person decides；CF：MA final project、NFC touchpoints；QJ：Bike sharing、Growth system），英文 AM 的「Approved」沿连线往左下挪了一点，不和「One person decides」叠在一起。手机里的界面中英文是同一张（界面本来只有中文）。
- 每张里用了什么：
  - Agent Matrix（AM-2b）：手机里的页面 = `sources/work/agent-matrix/review-demo-poster-phone.png`（861×1949，本机审核中心示例的截图，只缩放）；头像 = 网站上已有的那张本人头像。网格底、四个模型名、连线、小卡片、「通过」「一个人拍板」都是在 Figma 里画的。没有生成的插画，没有用各家模型的官方标志。
  - The Commons Fridge（CF-1）：左边的厨房 = `01-commons-fridge/3d-小样/定妆图/k1-a.png`（Codex 生成，1024×1536，出图记录在同目录 `codex-log/k1-a-*`）；右边手机里 = `sources/work/fridge/3d-other-on-my-shelf.png`（780×1688，3D 小样的截图，只缩放）；奶酪和鸡蛋 = `01-commons-fridge/3d-小样/试装/img/item-cheese.png`、`item-eggs.png`（Codex 生成）。手机截图里自带一只小企鹅，加上厨房里那只，一个画面两只；这一点卡上写明了，本人选 A 时没改。
  - 青桔（QJ-1）：地图插画 = `sources/work/gen/qj-map.png`，单车和宝箱插画 = `sources/work/gen/qj-bike-chest.png`（都是 Figma AI 生成，11-18 那版封面就在用）；两台手机 = `sources/work/qingju/hifi-phone-map.png`（400×865）、`hifi-phone-discussion.png`（400×863），团队高保真原图，只缩放；三只宝箱从 `sources/work/qingju/team-vault-2021.png`（2000×1303）裁出来。
  - 2400 宽的导出里，k1-a（1024 宽）和青桔两张 400 宽的手机图比原图大，有放大；页面上最宽显示 1200 px。
- 进网站：`sources/work/agent-matrix/cover-flow-zh.png`、`cover-flow-en.png`，`sources/work/fridge/cover-kitchen-zh.png`、`cover-kitchen-en.png`，`sources/work/qingju/cover-grid-zh.png`、`cover-grid-en.png`（都是 2400×1575，私有备份 `04-shared/网站原图/work/`）；`tools/prepare_assets.py` 的 `JOBS` 加同名六条（最大宽 2400，质量 86，不缩）。`build.py` 新加 `flat_cover()`：封面框里只放这一张图，铺满不裁（图的比例和框一样）；`matrix_cover()`、`collage()` 的 commons-fridge 和 qingju 两支都改成调它。首页卡片和案例页开头共用。`dist/styles.css`、`site.js` 没改，`VERSION` 还是 `20261130b`。
- 标签：Agent Matrix 从 `cover-ill` 改成 `original`（不显示来源小标签，因为这张里没有生成的插画了），说明改成「Agent Matrix · 四个模型交卡，一个人拍板」/ “Agent Matrix · four models raise cards, one person decides”。The Commons Fridge 仍是 `cover-ill`（「原始界面 + 生成插画」），说明改成「The Commons Fridge · 黏土厨房与 3D 小样」/ “The Commons Fridge · clay kitchen and the 3D prototype”。青桔的标签和说明没变。
- 跟以前不一样的地方：冰箱、青桔封面上的手机原来是单独一层，鼠标移上去会抬一下；现在整张是一张图，没有这个效果了。
- Agent Matrix 03 节「首页封面」那组前后对比：「改之后」照现在的本机首页重截（四个作品的封面框各截一张，1440 宽 2 倍，拼成 2×2，3192×2104，截法拼法和 11-25 一样，仍不含 Agent Matrix 的封面），中英各一张，覆盖 `sources/work/agent-matrix/ba-covers-after.png`、`ba-covers-after-en.png`，四个导出名（`ba-covers-after`、`-en`、`-w`、`-en-w`）重导。11-18 那版的原图留着：同目录 `ba-covers-after-1118.png`、`ba-covers-after-en-1118.png`。图注补了一句：「图里是现在的首页：冰箱和青桔两张在 11 月底又重做过一轮。」/ “The picture shows the home page as it is now: the Fridge and Qingju covers were redone once more at the end of November.” 这句是 agent 起草的，写在验收卡上请本人看。「改之前」那张和这一节的正文（打回三次、21 分钟、4 分钟）讲的是 11-17、11-18 那一轮，没动。
- 没动：兴业 SMT、PlayBook 的封面；分享图（`share-zh.jpg` / `share-en.jpg`）；换下来的 `cover-robots`、`gen/cf-door` 等旧图和它们的导出，文件都留着没删。
- 证据：`~/其他任务/claudestudy/evidence/2026-11-30-作品集-封面换上/`（中英文首页五张封面、三个案例页开头、03 节对比框，电脑 1440 和手机 390 各一套；`量到的数.json`：16 页都没有横向溢出，三张新封面都铺满框、都载入，控制台没有报错）。`tools/publish.sh check` 通过（42 个测试、verify.py、12 页走查 error 0 warn 0）；`check_figures.py` error 0 warn 0。
- 提交：这些改动被这台电脑的自动同步收进了本机提交 `cc7b8d6`（2026-11-30 00:00 GMT），没推送。

- 2026-11-30 补记（北京时间 22:20）：本人说「部署」，上面三张封面、Agent Matrix 跟着改的两处描述和 03 节对比图、02 节解剖图圆钮上移（`.anat .enlarge::after{bottom:9%}`）随 20261130c 版部署到 www.tobiefeng.com（EdgeOne，部署编号 dpi93d512lw8）。部署前 publish.sh check 通过。部署后 `www.`、`ai.` 两个域名首页都是 20261130c，各 21 个文件（8 页、3 个 js/css、6 张新封面、4 张对比图）和本机 dist 逐字节一样；线上中文 Agent Matrix 页在 1024 宽和模拟 375 宽下圆钮不压「选 C」。真手机没看。portfolio-web 仓库仍未推送。

## 2026-11-30 整站减负第 3 批：冰箱、青桔、兴业 SMT、首页（只在本机，没部署、没推送）

照 `04-shared/作品集理解成本-新方案-2026-11-25.md` 的第 3 批（卡 20261126-005 通过）。Agent Matrix 不在这批。`VERSION` 是 `20261130d`。全文中英一起改。

- 新导出的图都从已有原图裁，只裁，不缩放、不改色、不改字，裁切框写在 `tools/prepare_assets.py` 的 `CROP`：
  - （第 1 版，冰箱这几张已被下面第 2 版换掉：`cut-personas`、`cut-failures`、`cut-rounds` 删了，`cut-curves` 重导）冰箱 `cut-personas`（`sub-L04-personas.png`）、`cut-curves`（`sub-L08-curves.png`）、`cut-failures`（`sub-L09-failures.png`，原稿右边那张卡本来就切掉一点）、`cut-rounds`（`sub-L16-rounds.png`）、`cut-owner`（`3d-other-on-my-shelf.png` 底部物品卡）、`cut-unknown`（`3d-unknown.png` 底部物品卡）。
  - 兴业 SMT `order-collateral`、`order-sell-repay`、`order-buy-return`（`night-credit-order-panel-683-24828.png`，13 态里三态）、`level-5v`、`level-5h`、`level-10v`（`night-level-variants-517-54278.png`，8 态里三态）。
- 图名写明「截局部」，原页整张收在图下面的折叠里。
- 首页「数据可视化」卡：`tools/compose_quantified.py` 从 `sources/work/explore/quantified.webp`（1600×900，私有备份 `04-shared/网站原图/work/explore/`）取出大头像和 27 个小人，原尺寸重排成 1200×800，一个不少，图里的英文小字和标题不带进来。出 `dist/assets/quantified-card.webp`；旧的 `dist/assets/quantified.webp` 删了，`.legacy--contain` 也删了。
- 冰箱：01 画像、曲线截局部加编号，七步链和访谈卡收折叠；03 前三种失效截局部，九种和对应做法收折叠；05 三轮截局部，被否的图收折叠；06 从 7 段 556 字压到 5 段 284 字，配两张 3D 小样的物品卡；3D 小样的圆贴图例放大、一行一项；08 测试材料收折叠。
- 青桔：03 旅程图只放杨志豪一张加 4 个编号，另外两张收折叠；04 主路径 4 屏，21 屏收折叠；07 复盘没动。
- 兴业 SMT：02、03 各先放三块典型状态，全部状态收折叠；05 五张整屏改成页签；06 下单面板、快速交易前后各 3 个编号。
- 方案没写、顺手收的：SMT 03「看全部行情组件」、SMT 05 页签、冰箱七步链 / 访谈卡 / 测试材料。英文论文页的编号有的超过 3 个（最多 9 个）。
- 中文编号说明是照原页写的短句，没有新增事实。产品界面、数字都没改。
- 检查：`tools/publish.sh check` 通过（42 个单元测试、verify.py、12 页走查 error 0 warn 0）；`check_figures.py` error 0 warn 0。`check_figures.py` 加了 `'fold'` 的展开。
- 证据：`04-shared/qa/walkthrough/2026-11-30-理解成本优化-第3批/`（无头 Chrome，中英 × 1440 / 390）。没测：真手机、读屏软件、慢网。
- **第 2 版（卡 20261201-008 打回，图上圈了 4 处，都在冰箱）**，`VERSION` 是 `20261201a`，只在本机：
  - 01 画像：`persona-a` 到 `persona-d` 从 `sub-L04-personas.png` 各裁一个人像（440×444），只裁；名字和一句话用网页文字。
  - 01 曲线：`cut-curves` 从 `sub-L08-curves.png` 裁，页底的浅色换成白（`whiten_chart`），四周补白到 1935×900。线、点、英文标签没动。
  - 03 失灵：不放截图，三张文字卡。05 后三轮：`round-3`、`round-4a`、`round-4b` 从 `sub-L16-rounds.png` 裁（594×394），`round-4b` 的米色底从边缘往里换成白（`whiten_edge`），企鹅没动。
  - 06 物品卡：手机条的截局部切圆角（`'round': 60`），去掉四角黑边。
  - 图名去掉「截局部」，原稿整页仍在折叠里。检查同上一套重跑：`publish.sh check` 通过（54 个单元测试）、折叠 56 / 56、`check_figures.py` error 0 warn 0。
- 青桔 5 处错字（卡 20261201-006 选 A）：卡 20261201-011 选 A，四张图已换进网站（只在本机）：`research-2021`、`journey-guo-2021`、`user-flow-2021`、`team-vault-2021`。原图留在证据文件夹 `青桔错字/原图/`，改法在同一处的 `fix_typos.py`。Figma 源文件没改，里面还是错的。
- **第 2 版又打回（卡 20261201-008）**，`VERSION` 是 `20261201b`，只在本机：冰箱、青桔、SMT 三页的放大圆钮挪到图下面（`build.py` 的 `ZOOM_BELOW`，`tests/test_zoom_below.py` 看着）。PlayBook、Agent Matrix 没动。曲线图重画等卡。
- **第 3 版曲线（卡 20261201-013 选 C）**，`VERSION` 是 `20261201c`，只在本机：冰箱 01 曲线改成网页画（kind `'emotion'`）。24 个数照 `sub-L08-curves.png`，没改；短句的意思也都在那一页上（S4 有人开口、B 挪到公共桌）。线画成平滑的，节点在原位。人像用 `persona-b`、`persona-d`。`cut-curves` 不再用在页面上，文件和裁图写法留着。原稿整页仍在折叠里。
- **冰箱两张图重截（卡 20261202-005 选 A，2026-12-02）**，`VERSION` 是 `20261202b`：04 `3d-other-on-my-shelf`（新小样，多「托企鹅说一声」那行）；06 `cut-owner` 裁切改成 `(0, 1212, 780, 1688)`；07 `3d-drag-shelf` 换短版 18.5 秒，源图改成无损动态 WebP（`sources/work/fridge/3d-drag-shelf.webp`，私有备份同名；旧的 `.gif` 留着没用）。无头 Chrome、模拟鼠标录的，没修图。同排另外两条、`3d-weekly-pass` 和封面里的旧果酱图没动。
- **图片地址带内容号（2026-12-02，本人说「加上并部署」）**：`build.py` `save()` 给页面里的 `/assets/….webp` 等加 `?v=` 加这张图内容的前 8 位 sha1，图变号才变；`tests/test_image_version.py` 看着。没加的：`styles.css` 里直接写的 5 张、分享卡片、视频、PDF、`demo/` 里的小样。
- **PlayBook「更多系统模块」三张小图（2026-12-02，本人指出没换，卡 20261202-008 选 A）**，已上线：从旧线框换成各行点开后已有的那套界面。`thumb-context` 裁自 `ui-search-global@2x`，`thumb-showcase` 裁自 `ui-profile-filled@2x`，`thumb-trading` 裁自 `ui-barter-1to1@2x`，只裁没修图。旧小图和改前改后在 `04-shared/qa/walkthrough/2026-12-02-PlayBook小图/`。

## 2026-12-04 PDF 作品集 v2：照网站改（只在本机，没部署）

本人说「把 PDF 根据网站作品集的内容进行适当的修改，然后交给 codex 和 gemini 进行审查」。`dist/assets/Yucheng-Feng-Portfolio.pdf` 换成新版。网站代码、页面、`VERSION` 都没动。

- Figma：投递稿文件里新建一页「PDF v2 · 2026-12」，从原来那页复制后改。原来那页没动。39 帧，每帧 1920×1080。
- 顺序照网站：封面、总览、Agent Matrix 4 页（新加）、PlayBook 10 页、兴业 SMT 6 页、The Commons Fridge 8 页、青桔 8 页、联系页。旧 PDF 37 页。
  - 青桔新加 1 页「Decide the metrics, then the rewards.」，配 `retro-metric-tree-en`。
- 拿掉两页，两帧都留在 Figma，名字前加「[excluded]」：
  - 旧 p07 版本谱系；
  - 旧 p08，内容并进了搜索那页。
- 换图：
  - PlayBook 的线框全部换成网站上那套团队界面（`ui-*`），图名都标「TEAM UI」。
  - 冰箱「Support the critical moment」那页：旧网页小样（这个小样网站已下线）换成 3D 小样两屏，`3d-home` 和 `3d-add-plan`。
  - 冰箱「Location, ownership and permission」那页配 3D 小样的果酱和「不确定是谁的」两图。
- 照网站改的字，主要的几处：
  - 封面：一句话和项目列表。
  - 总览：五张卡，标题改成「One approach, five projects as evidence.」。
  - Agent Matrix：
    - 181 张卡 / 203 张卡的范围写清楚；
    - 信任等级注明来自 Lauren Tan 的分享，等级由 Claude 起草。
  - PlayBook：
    - 「Refract Labs」改成「Startup founding team」；
    - 结果页改成投资人路演、拿到投资，去掉 NIJISANJI；
    - 「Product reviews then made cross-creator collaboration a central goal」。
  - 兴业 SMT：
    - 用 Industrial Securities 全称，SMT 5.0「built and launched」；
    - 本人一栏写「helped design trading screens」；
    - Daton 适老化方案单独一句，不放在兴业的成果里；
    - 13 个变体只指两融下单面板。
  - 冰箱：
    - 写「五人合租里试用多租户版」，去掉 2026 年 9 月；
    - 加小满果酱的例子；
    - 冰箱门上两张照片标「researcher demo」；
    - 下一步是「tactile and motion feedback」。
  - 青桔：
    - Qingju（DiDi）商业命题，四人团队，2021 年两个月；
    - 智群奖青桔赛道最佳方案奖；
    - 藏龙岛湿地公园实地观察（投放多、骑行少）；
    - 旅程图「骑行后没有成就感和反馈」；
    - 「scenery card」。
- 中文截图都在图名或小标题里注明。
- 链接：
  - 总览五张卡点开英文案例页 `www.tobiefeng.com/en/work/<slug>/`；
  - 联系页的邮箱（mailto）和 `www.tobiefeng.com/en/` 能点。
  - 旧 PDF 链的是旧 vercel 地址。
- 导出：Figma 逐帧截 1920×1080 PNG，转 JPEG（质量 85）后用 PyMuPDF 拼成 PDF。39 页，8.5 MB；旧版 6.8 MB。
- 审查：
  - 另开一个 Claude 独立审了一遍，逐页对网站文字和本文件，提了 19 条。按网站核实后改了大部分。
  - 没改的几条：
    - 联系页 FCA 那句，PlayBook 的「also essential in payment journeys」：这两句是本人的求职定位，不是项目事实，留给本人定；
    - 总览卡仍写「03 / SMT」：全称放不下一行；
    - 两处图重复：16 页和 13 页的展示柜，30 页和 29 页的冰箱；
    - 青桔低保真流程图上原稿带的青色连线。
  - Codex、Gemini 没审：这台云端没有它们的 key，本人两次都没给。审查提示写好交给本人自己跑，结果回来再改。
- 没做：中文版 PDF；打印和手机上看 PDF。PDF 地址不带内容号，部署后浏览器可能还拿旧的。
- 交接约定第 6 条说 PDF 由本人在 Figma 投递稿里同步并重新导出。这次是 agent 在新的一页上改的，请本人在 Figma 里过一遍。

## 2026-12-05 放大圆钮：PlayBook、Agent Matrix 也挪到图下面（卡 20261204-006；只在本机，没部署、没推送）

- 本人在卡 20261204-006 上说「确认现在还是这样吗是的话就改」；总规划师北京时间 12-05 凌晨核对过，线上和本机这两页都还压着。照 12-01 整站减负第 3 批的做法（`33e6512`）补上，中英一起改，`VERSION` 换成 `20261205a`。没换图，没改文字。
- 改了什么：`build.py` 的 `ZOOM_BELOW` 加 `playbook`、`agent-matrix`；PlayBook 06 节「二创与联名」三张上下滑动窗口的放大按钮从窗口里挪到窗口后面（`build.py` scroll 分支），`site.js` 放大时从 figure 里找图，`styles.css` 加了这个按钮的两种位置。`tests/test_zoom_below.py` 看着五页。
- 量的：改前 PlayBook 76 处、Agent Matrix 18 处圆钮压在图上（中英 × 1440 / 390，含折叠里的图，`zoom-overlap.mjs`）；改后五个案例页 0 处。圆钮挪下来以后碰字、碰图、被裁 0 处（`dot-collide.mjs`，五页 448 个，切换面板逐个切出来量）。三张滑动窗口中英 × 1440 / 390 真点了 12 次，都打开了对应的大图。页长每页多 0.23–0.29 屏，键盘 Tab 到滑动窗口圆钮有焦点圈、回车能放大，横向溢出 0。
- 证据：`04-shared/qa/walkthrough/2026-12-05-圆钮-AgentMatrix-PlayBook/`。

## 2026-12-05：打分短板改字（只在本机，没部署、没推送）

- Commons Fridge 事实卡「我的职责」加「独立完成」：本人 2026-12-05 在审核卡 20261205-004 上确认。
- 兴业 SMT 简介新增「按业务划分的这套组件用于跨项目复用和日夜两套主题」：依据 `04-shared/SMT-交接单-存档-2026-11-17.md:314`（本人 2026-09 确认的「组件被用于跨项目复用与日夜主题适配」）。

## 2026-12-09：首页 3D 首屏的生成图（半身像、五个小物件）

- 图：首页首屏的 3D 半身像 `tobie/bust`，「我怎么工作」五行和「关于」四角用的五个小物件 `home3d/prop-compass`、`prop-question`、`prop-bulb`、`prop-pen`、`prop-sparkle`。都是 AI 生成的，2026-12-08 做首页「3D 首屏」试做稿时出的（预览分支 preview/3d-hero，卡 2026-12-09 通过）。
- 怎么生成：用 Codex 出图（透明底），参考图是 ai头像系列那张插画自画像（`sources/tobie-avatar.png`，见文件开头 Personal identity；这是照提示词里「参考插画里的年轻人，周围有小人、图标和物件」推断的，出图时传的是哪个文件：未核实）：半身像照着他本人的样子出 3D 卡通版，五个小物件是自画像周围那几样东西（指南针、问号、灯泡、笔、闪光）的 3D 版。提示词在 `worktrees/portfolio-3d-hero-assets/prompts/`（半身像出了 a、b、c 三版，最后用的是哪一版：未核实），每次出图的记录和 Codex 原图位置在同文件夹 `raw/run-*.txt`；`cut/finish.py` 只清透明边的噪点和溢色、裁边，不抠图、不改画面，半身像另用 `cut/add_rim.py` 加了一道轮廓光。
- 原图：成品 PNG 在 `sources/home3d/`（不进 git），另存一份在 `04-shared/网站原图/home3d/`（2026-12-09 拷入，六个文件和 `portfolio-3d-hero-assets/final/` 的 SHA-256 一致）。网页版由 `tools/prepare_assets.py` 导出（半身像 1040 宽，小物件 420 宽，WebP 82）。
- 页面上怎么标：用站里已有的来源标签「生成插画 / AI illustration」（`figures.py` 的 `cover-gen`），半身像右下、「我怎么工作」列表下、「关于」右下各一个。只当装饰和自我介绍的形象，不当项目成果。规则见 `docs/design-system.md` 5.3 和 4.1。
- 同一天删掉了首页旧头像交互（自画像上的五个热点、两个 MBTI 小人、步骤条）的代码，旧头像图 `tobie/avatar` 留着当半身像导不出来时的占位。

## 2026-12-10：首屏半身像换成 2.5D 视差形象（卡 20261210-003 选 C「保留原表情」）

- 图：`tobie/bust` 换成新形象（桌游、P5、Dota、INTP 元素和本人常穿的衣服，头上不戴面具），另配两张同画框的贴图：深度图 `tobie/bust-depth`、法线图 `tobie/bust-normal`。首页由 `dist/avatar3d.js` 用 WebGL2 把半身像按深度鼓起来，跟着鼠标转、手机上左右拖着转；开不了 WebGL 时就是 `bust.webp` 这张静态图。上一版 3D 半身像的源图 `sources/home3d/bust.png` 留着没删，网页上不再用。
- 怎么生成：彩色图用 Codex 出图（透明底，2026-12-09 第 4 轮 `t-nomask-a`，参考照片是从本人合照里只裁出本人的那几张，本人在卡 20261209-014 选 A 并要求去掉面具）。中间试过用 Tripo 转成真 3D 模型，两轮都没过（卡 20261210-001），改成 2.5D 视差（卡 20261210-002 选 A），又试了两版微笑表情，本人选回原表情（卡 20261210-003 选 C）。深度图、法线图不是 AI 画的：由透明边轮廓解泊松方程鼓出来，再在脸、鼻、衣领等几处按固定坐标加起伏，法线图从深度图算（`worktrees/portfolio-avatar-v2/parallax/depth.py`）。彩色图只裁边、收 2 像素透明边，没改画面。
- 原图：`sources/home3d/bust-25d.png`（1042×1414）、`bust-25d-depth.png`、`bust-25d-normal.png`，不进 git；Codex 原图、出图记录、提示词在本机 `C:/Users/JingYue/worktrees/portfolio-avatar-v2/`（`raw/r4/`、`prompts/r4/`）。证据：`~/其他任务/claudestudy/evidence/2026-12-09-作品集-新形象*`、`2026-12-10-作品集-新形象视差小样`、`2026-12-10-作品集-新形象微笑版`。合进 main 时三张源图要拷进 `04-shared/网站原图/home3d/`。
- 导出：`tools/prepare_assets.py`。彩色图原尺寸 WebP 质量 92（约 130KB，和本人在隐藏页上看过的逐字节一样）；两张贴图是数据，无损 WebP、不缩放不改色（`MAPS`）。
- 页面上怎么标：照旧用「生成插画 / AI illustration」，在半身像右下。

## 2026-12-10：半身像表情改柔和（卡 20261210-008，本人在对话里选 A）

- 起因：上线后本人在卡 20261210-006 说形象“有点 mean”（上眼皮半耷、嘴略往下压）。
- 怎么做的：不是整张重画。Codex 照原图出过三版（只睁眼、睁眼放松、淡淡的笑），都把整张图重画了：皮肤块面被抹平、变粉，人显年轻。所以最后用的版本 A 是在原图上贴补：线上原图一个像素都不动，只把“淡淡的笑”那版的两只眼睛（镜片里面一小块）、“睁眼放松”那版的嘴贴回去。边缘羽化 4–6 像素，按周围皮肤校色；镜框下缘、外眼角的发梢扣回原图；右眼高光改成和左眼一样的小圆点。脚本是 `worktrees/portfolio-avatar-v2/raw/r7/composite.py`（证据文件夹 `卡/附件/` 里也有一份）。深度图、法线图照旧用 `depth.py` 从新图算，和原表情那套只有 700 个像素差 1 级。
- 原图：`sources/home3d/bust-25d.png`、`bust-25d-depth.png`、`bust-25d-normal.png` 换成了版本 A。原表情那三张改名留着：`bust-25d-原表情.png`、`bust-25d-原表情-depth.png`、`bust-25d-原表情-normal.png`。`04-shared/网站原图/home3d/` 里同样换了、同样留着，md5 一致。版本 A 的出图原件在 `worktrees/portfolio-avatar-v2/raw/r7/`（`mix-pad.png`、`maps-mix/`）。证据：`~/其他任务/claudestudy/evidence/2026-12-10-作品集-新形象柔和表情`。
- 回退到原表情：把改名留着的三张改回 `bust-25d*.png`，`python3 tools/prepare_assets.py tobie/bust tobie/bust-depth tobie/bust-normal`，`python3 build.py`，再部署。

## 2026-12-10：Agent Matrix 按三版重排（预览分支 preview/am-regroup，没部署、没推送）

- 依据笔记都在 `简历作品集投递/04-shared/路演录音复盘/2026-12-09-AgentMatrix-依据/`（下面只写文件名）。做法单是协调会话的 `07-改页面做法单.md`。
- 「386 张」：`03-每天卡量.md`，北京时间 12-10 07:43 数的；395 张减 5 张示例卡、减 4 张撤回的。
- 「排队中位数 10 张」「你已经是瓶颈」「建议先接一家只当审查员」：`05-事实核对.md` 第 5 条，出处是 `审核中心/方案稿/2026-11-21-加agent和加人.md`（卡 20261121-013 通过）。
- 「142 张 / 111 张」：`03-每天卡量.md`，`05-事实核对.md` 第 6 条。
- 「8 个 agent 到 14 个」：`02-信任系统和游戏期版本线.md`。
- 封面对比「20 分钟 / 不到 4 分钟」：`05-事实核对.md` 第 3 条（20 分 21 秒、3 分 38 秒）。
- 12-04 唤醒、约 14 秒：`01-审核中心版本线.md`。
- 「12%」= 219 次决定里 27 次；「每次坐下中位数 2 张」：`claudestudy/evidence/2026-11-21-三栏打回后的分析.md` 第 12、17 行。
- 「最多打回两轮」：`03-每天卡量.md` 第 103 行和 `审核中心/review.py`（第 30 行）。
- 四条写卡规矩、信任等级：`02-信任系统和游戏期版本线.md`。
- 新图 `agent-matrix/game-recipe-book`：仙境的明天 `art/ui/screens/13-配方书.png`（UI 稿，场景 AI 生成，界面在 Figma 里叠的），原图拷进 `sources/work/agent-matrix/game-recipe-book.png`；合进 main 时要拷一份进 `04-shared/网站原图/agent-matrix/`。
- 英文是执行会话自己译的，本人没看过。

## 2026-12-10 第二轮：Agent Matrix 补版本概览、决策记录、迭代日志（同一预览分支，没部署、没推送）

- 做法单是协调会话的 `10-第二轮做法单.md`。主来源 `06-每一步的决策过程.md`（同上文件夹），每个数和引语又回原始出处核过一遍：卡用 `review.py get`（只读），PRD、方案稿、`03-每天卡量.md`、`01`、`02` 直接读。
- 三栏打回、选 D：卡 20261121-003（北京 11-21 00:49 打回，两句引语在卡上）、20261121-005（01:02 选 D，约 13 分钟后）；数字出自 `claudestudy/evidence/2026-11-21-三栏打回后的分析.md`（55 秒、10 张、193 次里 114 次、219 次里 27 次）。「还剩几张」两版：卡 20261121-007（v1 打回带两处钉、v2 通过）。C 没做的两条：带图 22 张里 9 张 / 57 张里 9 张，照推荐 70 次里 51 次，同一份分析。
- 加 agent 还是加人：`审核中心/方案稿/2026-11-21-加agent和加人.md` 第 3、13 行和 D1、D5、D6；卡 20261121-013 照建议通过。「Codex 审过」那一格是卡 20261122-001（11-24 通过，部署更早）。
- 交卡前 Codex 先查：到 11-25 的 34 次 / 66 条 / 45 条、第二轮 15 条里 13 条新的，`01`；142 张拆成 31 / 87 / 24，`03`。
- AI 初审：卡 20261125-021（A 推荐，选 A）、20261126-001（5 张回放）；「满一个月或攒够 50 张」是 `审核中心/方案稿/2026-11-25-加同事-Gemini和Codex.md` 第 66 行。线上统计北京 12-10 上午只读拉的，存在证据文件夹 `改后-第2版/检查输出/ai-review-stats-2026-12-10.json`。漏检的口径是「我打回、它没说有问题」，不是「没说中我那条理由」。三类合起来 56 张，过了 50，但满 50 以后那一步没做。
- 时间表：卡 20261125-008（09:09 打回，引语在卡上）、20261125-010（09:25 选 B）；项目管理页打回是卡 20261125-005。叫醒会话：卡 20261204-004（21:00 通过，Gemini 说有问题），「不到 14 秒」在卡上。
- 第一版：33 / 11 / 22、20 分钟、引语，`仙境的明天/复盘/问题与改进.md` §5 和 PRD §1（经 `02` 第 49–51 行）；9.9 天、0 张，`02` 第 54–55 行；卡 20261107-002 照建议通过；「免得我两边去复制」「同意，直接调」、手动跑 0 次，`02`。V1 日期是当时那台电脑的本地时间。
- 第二版：PRD §17（282 px、6.3 屏、两句引语）、§18（「页面的美观度还是较差」、15 → 5 种字号）、§19（卡 20261115-036 上的意见原话）、§20（三个左侧栏方案）；卡 20261117-019（D1–D7，11-17 19:55 通过）；卡 20261118-006、014（07:06 打回，引语在卡上）、015（07:19 通过）；等 3 天是 `决策/2026-11-14-不急的卡等3天默认推进.md`。49 张对比、2 次钉批注，`01`。
- 04 节的数：28.7 → 8.9、按周首次打回 20/78、13/49、2/30、作品集提交 410 → 172 → 92，`03`。纠正落在哪一层（检查 18、底子 5、规则 0）和等级，`02`。
- 卡量图 11-24 那根是 9：图是北京 11-24 21:32 拉的数，那天没数完（`03` 里整天是 13）；图注加了一句，图没重出。
- 没写的：「整页都能接」（拖图范围）在原始记录里没核到；8 秒撤回哪天单独上线没查到；搁置、自动记账几条哪天部署没查到（迭代日志表下注了一句）；升级门槛 3 / 5 / 8 是不是「连续不改」没核清，没写数。
- 首图（`cover-flow-zh/en.png`）上有 DeepSeek：是 Figma 导出的位图，照做法单没动，记进交回。

### 2026-12-10 第二轮收尾（协调会话七处小改 + Codex 核对）

- 决策记录按日期排；第一版默认仍开「五问审核卡」（`decisions_open`）。第一版 11-01 / 11-02 / 11-07，第二版 11-14 审核页 / 11-14 等 3 天 / 11-15 / 11-18。
- 9.9 天：`02` 第 55 行「006–008、010–012 到 11-12 约等了 9.9 天」，终点 11-12 在 11-07 之后，所以只留在「等 3 天」那条；11-07 那条的信号改成当时看得到的事（只在本机能开、人在国外；`02` 第 54 行）。
- 第二版起点：方案原稿 `00` 第 19、52 行写 11-14 到 11-21；审核页第一次改版 11-14 20:26 GMT 改完、北京 11-15 06:01 上线（`01` 第 20、80 行）。三版一览改成 11 月 14 日；第二版 11-14 的两条是这台电脑的 GMT 日期。
- 「5 次改项目里现成的写法和模板」：台账落层「地基」（`claudestudy/ledger/trust.md` 第 27 行），地基的意思照 `claudestudy/README.md` 四层表。
- 「还没解决的」补的约束和原因：分发只列没归档的会话、`limit` 100（审核中心 `定时分发.md` 第 63 行；`data/分发日志.md` 「会话列表里找不到」「100 条内」）；会话关了后台的等待就没了（PRD §39，经 `06` 第 375 行）；等 3 天只管不急 + 拍板 + 恰好一个推荐（`06` 第 390 行）；第一位同事一直没定（第三版「加 agent 还是加人」那条）；拆不开两种原因（`06` 第 387–389 行）。
- Codex 只读核对（原始回答在 `04-shared/路演录音复盘/2026-12-10-AgentMatrix-第2版事实核对-Codex.md`）挑了 14 条，回原始出处核过：
  - 改了 3 条：「我看的数」第一行口径改成「按交卡时间的北京日期」（`03` 口径一节，`created_at` 换北京日期）；「待你处理」表是我提、agent 当晚建（`02` 第 49 行，19:06 提、19:18 A0 汇报）；五个问题是 Claude 写进 PRD 的，我对五问本身没有书面意见（`06` 第 31–34、87–95 行）。
  - 没改：282 px 是高度（审核中心 `PRD.md` 第 317 行：132 + 276 + 121 + 282 = 811，手机 812 高；`01`、`06` 写成宽度是它们抄错）；「直接给我能点开的链接，或者快捷方式」全句在 `PRD.md` 第 385 行；三个顺序 A/B/C 和「单独记一列，先看一个月」在 `方案稿/2026-11-21-加agent和加人.md` 第 142、147 行（D1、D6）；「手机上不要使用这种方案」是卡 20261121-007 第 1 版的钉批注，记在审核中心 `CLAUDE.md` 第 18 行；144 张 / 78 张在 `方案稿/2026-11-25-加同事-Gemini和Codex.md` 第 26 行；初审三行数和统计 JSON 逐格对得上；第 8 步、第 13 步、另 6 步（第 9–12、14、15 步）、16 步在 `方案稿/2026-11-25-进度不是一条线.md` 第 13–21 行；「还剩 4 张」是小原型示例里的界面字。
  - 没改、交协调会话定：首图和图注「四个模型交卡」里的 DeepSeek 没有交过卡（`data/cards` 里没有 DeepSeek 的卡）；首图是本人在卡 20261130-007 选的封面。

## 2026-12-10 第三轮：Agent Matrix 决定并成 9 个、部件改成左选右读（同一预览分支，没部署、没推送）

- 做法单是协调会话的 `13-第三轮做法单-交互.md`（部件）和 `14-第三轮做法单-文字.md`（文字）。数和引语仍以本文件上面两节、`cases.py` 原有的为准；和做法单对不上的，照记录写，逐条列在下面。
- **14 个决定并成 9 个**（第一版 2、第二版 3、第三版 3、04 节 1）。另外 5 个的去处：
  - 直调 Codex → 第一版迭代日志一行，结果列写「0 次」那天的数。
  - 叫醒会话 → 第三版迭代日志 12-04 一行（「初审指出一个场景没测，我仍然批准上线；当时没记为什么接受这个风险」，照 Codex 的说法）；「归档会话送不到」留在 04 节「还没解决的」。
  - 文件点了就开 → 并进「照审批工具重做」：那次漏审成了它的结果数「1 次漏审」；左侧栏三选一挪到第二版日志。
  - 加 agent 还是加人 → 并进「先加审查的」，我提的两个方向用原话，三种顺序列成选项。
  - 时间表分线 → 和总规划师合成「计划要有人统筹」（11-18 → 11-25），放第二版；项目管理页那次打回挪到第三版日志 11-25。
- **和做法单对不上、照记录写的**：
  - 「16 步里 7 步同时在做」：方案稿 `2026-11-25-进度不是一条线.md` 第 13–21 行是第 8 步之外另有 7 步（9–15 步）同时在做，写成「7 步：第 8 步之外同时在做的（共 16 步）」。
  - 「满 50 张」是合计不是每类：`2026-11-25-加同事-Gemini和Codex.md` 第 66 行。
  - 回放 5 张里另两张：`claudestudy/evidence/2026-11-25-加同事-初审回放/回放结果.md`，两张它都和我一样建议通过，其中一张两边都漏了一处真矛盾。
  - 护栏写「没量」：`2026-11-21-加agent和加人.md` 第 154 行只定了要看，没有数。
  - 「按活分模型」记录里没有结果，日志结果列空着。
  - 分级放权的「7 / 112」= 手记那一周 83 通过 + 29 打回里只记了 7 条；「落成规则 0 次」删了。标题里的「抽查」写成两类活的验收看证据，拍板类仍每张我点。
  - 做法单第 5 节列名写「能不能归因」，第 6 节写「能说明什么，不能说明什么」，用了后者。
  - 第三版起点统一成 11 月 21 日（三版一览和记录）。
  - 「等 3 天先推进」的信号里删了「约等了 9.9 天」，这个数只在结果里出现一次。
- **全貌图标签**（`prototypes.py`）：「请 Gemini 出第二份」→「Gemini 另出一份方案」，「接班」→「接班会话、结论分发」，「写完自动查」→「写完文件自动查规则」。小原型说明只留一处「示例卡」。
- **两家意见**：采纳的照做法单第 6 节（结论提句首、外人看不懂的说全、讲两遍的收成一遍、04 两张表改列）。没采纳：Gemini 的去掉「照建议」标签、补当时的理由和假设（记录里没有，不补）、改写「我的职责」。首图和图注没动。04 节原有的那条外部引文留着。
- 英文仍是执行会话自己译的，本人没看过。

## 2026-12-10：PlayBook 滑动窗和活动页三栏滑到头不再卡住整页（设计审查库试审；卡 20261210-012 通过后合进 main 部署）

- 起因：设计审查库第一次试审（`~/其他任务/设计审查库/试用/2026-12-10-作品集-首页和PlayBook.md` 第三节第 1 处）。05 Studio 活动页原型的三栏、06 节的三个滑动窗口一直开着 `overscroll-behavior: contain`（卡 20261126-005 定的 M-11：滑到头那一下不带着整页走），结果滑到头以后，指针或手指在框上，整页怎么都滚不动。1440、390 都复现。
- 改了什么：
  - `styles.css`：框本身不再写 `contain`，只有 `[data-held]` 时才 contain。手机（≤640）框里不滑：活动页三栏 `overflow-y:hidden`，滑动窗也是，点一下打开整张大图（原来的放大灯箱），提示换成「点开看整张 / Tap to see it all」（`build.py` 两句都出，按屏宽显示一句）。打印时窗口和图的高度退回 `auto`。
  - `site.js`「Scroll hand-off」：滚轮或方向键正在滚框时加 `data-held`，框停 350ms 后去掉；顶着头继续滚轮会续上。「滑到头没有」按框上次停下的位置算（滚轮监听是被动的，跑的时候框已经被滚过了，物品、配方两栏只能滑 96，一格滚轮就到底，不这样算永远留不住）。手指不加 `data-held`，浏览器自己会把一次手势留在开始的框里。滑动窗和里面的图高度取整到整像素（526.5 高的窗口配 957.83 高的图，能滑 431.33，手指停在 431，下一下拖会白花在剩下的三分之一像素上）。
  - `prototype.js` 只改了注释；`docs/design-system.md` 原则 5、Figure 滑动窗、活动页三栏三处跟着改。
- 量的：`tests/scroll_handoff.mjs`（新）用本机 Chrome 无头真滚：1440 和 390，滚轮一串（每 50ms 一下）+ `Input.dispatchTouchEvent` 手指拖，每一下记整页 scrollY 和框的 scrollTop。改前 69 项没过 48 项；改后第 1 轮没过 7 项（96 像素的两栏、挑战页窗口的小数高度、测试自己认图地址的正则），改完再量见证据里的 `前后对比.md`。单元测试加 `tests/test_scroll_handoff.py`，改了 `test_campaign.py`、`test_prototypes.py`、`test_case3d.py`（多出的手机提示不算改文案）。
- 证据：`~/其他任务/claudestudy/evidence/2026-12-10-作品集-PlayBook滚动卡住/`（`改前/`、`改后-第1轮/`、`改后/` 各有 `scroll_handoff.json` 和截图，`前后对比.md` 一张表看完）。
- 第 2 版（卡 20261210-012 本人通过，意见「按照 Gemini 的建议修改然后直接部署」）：Gemini 初审挑了两条。
  - 活动页侧边卡第 1 条「任务、物品、配方三栏各自滑」在手机上不对了（手机三栏不在栏里滑）：`prototypes.py` 的 STUDIO 加 `how_wide`（只在宽屏显示的提示序号），出成 `<li class="studio__how-wide">`，`styles.css` 在 ≤640 藏掉，编号跟着变成 1、2。
  - 提示胶囊没拍近景、没查桌面会不会两句重影：`tests/scroll_handoff.mjs` 加「看字」一段，1440 / 390 中英文逐个查滑动窗的提示只显示一句、一行、不出图框，侧边卡宽屏 3 条、手机 2 条，并拍近景图。
  - `VERSION` 换成 `20261210c`。
- 回退：`git revert` 这次的提交，`python3 build.py`。

## 2026-12-11：照叙事审查改首页和四个案例的中英文案（卡 20261211-001 本人答；预览分支 preview/narrative-copy，没部署、没推送）

- 起因：设计审查库叙事复审 `~/其他任务/设计审查库/试用/2026-12-10-作品集-叙事.md`。要本人补的、要本人定的 13 件事放在卡 20261211-001（`~/其他任务/claudestudy/evidence/2026-12-11-作品集-叙事改文案/问题清单.md`），本人 2026-12-11 北京时间 16:29 逐条答完。不用本人答的约 20 处照报告的写法改。
- 本人这次新给的事实（页面上用到的都来自这里，别的都没新增）：
  - 首页留 5 个项目；PlayBook 大标题可以换（换成「创作者配的规则，粉丝要看得懂。」，首页卡片、案例页、`CASE_TITLES` 三处一起；PDF 第 7 页没跟，PDF 那件归 s13）。
  - 「我怎么工作」最后一行不提 AI；第 3 行换成青桔（选项 B）。Agent Matrix 的核心本人的说法是「磨合人和 AI 的认知偏差」，首页导语照这个写。
  - 青桔：激活是第一次使用，频次是每周使用次数，留存是第一周骑行后是否继续用；触点（首页 banner、寻宝地图、路线讨论圈管激活；金币、宝箱、店铺券管频次；骑行回忆、风景卡管留存）和 07 节一致。**07 节和指标树图上的定义（第一次从路线入口完成骑行、30 天内是否回来再骑）和本人这次说的不一样，页面没改，等本人定用哪个。**
  - 青桔 04：砍掉的方案是「大富翁」（拿骰子、再用骰子兑换），太繁琐、认知成本高。
  - PlayBook 01：面向 B 端，向创作者收费。05：比过表单，表单不够直观，要创作者自己想象规则怎么运作；画布的问题是门槛高，客户方 CEO 是程序员，默认大部分人有程序员思维；用 AI 起草当时也提过，技术不成熟。06：修改意见照 Figma 评论做，因为大家拿图改稿多半靠截图加箭头，更低效。07：交付标准是所有流程能在演示原型上跑通，不要求开发还原页面。
  - 冰箱 01：U05 的事（冰箱放不下了才发现有过期的菜，想重新定规矩又怕像指责人）本人确认可以这么写。08：原来的「下一步」不用放了：已经在真实试用里测过、改过页面，demo 已是 3D 版，也不用再放企鹅。试用效果不错但不好量化；食材浪费确实少了，可宿舍换了人，说不清是不是新室友的原因。**这碰到了 `CLAUDE.md` 里「没有减少浪费……之类的数据」那条：页面只写本人看到的、不写数字、写明归因不清，验收卡上请本人确认能不能这么写。**
  - 兴业 SMT 06：几套视觉方案主要差在页面布局，其实是组件的不同组合。
- 改了什么：`build.py`（首页导语、四张卡片摘要、PlayBook 卡片标题、五行方法的小字、`CASE_TITLES`；渲染加两个键：`decision_title` 是第一个决策块上面的小标题，`more_title` 让「更多系统模块」的大标题换成一句结论、模块名退成一行小标签，目录不变）、`cases.py`（四个案例正文）、`figures.py`（冰箱 08 原来挂的两张图「展览动态研究」「备好的比较测试」不再上页面，图文件没删）、`tests/test_case3d.py`（这四页正文不再和 527b18b 比；首页把改了字的几处换成占位以后和 d7a89b7 比，别的地方仍然一个字都不许变）。
- 证据：`~/其他任务/claudestudy/evidence/2026-12-11-作品集-叙事改文案/`（`改前改后-文字对照.md`、`截图/`）。
- 回退：`git revert` 这次的提交，`python3 build.py`。

## 2026-12-11：全站复审电脑端第一轮叙事 17 条（卡 20261211-003 打回后定的；预览分支 preview/desktop-narrative，没部署、没推送）

- 起因：设计审查库全站复审 `~/其他任务/设计审查库/试用/2026-12-11-全站复审/`。本人在卡 20261211-003 上说「现在暂时先只改pc端，其他的先搁置」「先修正叙事方式」，总控照 `07-电脑端先改和待处理.md` 的「第一轮：叙事」17 条派活：首页 2、9、3、14，Agent Matrix 4、8、9、16，PlayBook 6，兴业 SMT 4、5、6、7，冰箱 4、10，青桔 2、4。几处二选一已定：首页 2 选 A，SMT 6 选 A，青桔 2 选 B，冰箱 4 只改标题和第二段。只改中文页；英文只在结构跟着变的地方跟（逐处列在证据的 `改动清单.md`）。
- 本人这次新给的事实只有一条：首页「关于」表在所在地后面加一行工作许可，写「英国 Graduate 签证，可直接入职，不需要担保」。本人在总览这句建议上回了「可以」（卡 20261211-003 的文件批注，交接单 2026-12-11 那节有记）。
- 别的字都来自页面上已有的话，只是挪了位置或换了说法：
  - 冰箱 08 的「室友希望它继续迭代，也都喜欢小企鹅」原来在 06 节，来源见上面 2026-11 那条（卡 20261115-012、20261118-021，本人原话转述，没有人数）；「食材浪费确实少了」照卡 20261211-001 本人的话留着，仍然不写数字、写明说不清是不是工具的作用。
  - 青桔首屏「我们的问卷里，约九成的人没注意过它」来自 02 节原有的问卷结论；05 取舍节的第一句并进 04 节，「首版只保留骑行前后的核心路径」删掉，后面两节编号前移。
  - Agent Matrix 首页摘要的「到 12 月 10 日，这套流程走过 386 张卡」来自案例页已有的数字；「另一家 AI 先审一遍」「我点的结论自动送回干活的 AI」是页面上「AI 初审」「结论分发」的白话说法。
  - 兴业 SMT 适老化那张图的编号说明前面加了规则名，规则名用的是同一节正文里已有的几条；有几处一个编号对得上两条规则，列在证据里等本人看。
- 改了什么：`build.py`（首页卡片的标签换成一行「看点」、Agent Matrix 卡片摘要、作品集导语、「关于」表加工作许可、目录里「更多系统模块」那一行可以用 `more_toc` 换字；`VERSION` 换成 `20261211b`）、`dist/home3d.css`（「看点」一行的样式，去掉药丸标签的样式）、`cases.py`（五个案例的中文正文；Agent Matrix 三节的「其他改动」表删到每节 3–4 行、SMT 04 节第一段、青桔 05 节，这三处中英文一起删）、`figures.py`（SMT 01 节两张信用交易图改成整张并排、06 节的图按段落挂、盘口改名、适老化交易首页两张手机图限宽；青桔 06、07 两个键前移成 5、6）、`prototypes.py`（Agent Matrix 循环图「分发」一块的说明）、`tests/test_case3d.py`（首页比对加两处占位：看点那一行、工作许可那一行）。
- 证据：`~/其他任务/claudestudy/evidence/2026-12-11-作品集-电脑端叙事/`（`改动清单.md`、`测试输出.md`、`图/`）。
- 回退：`git revert` 这次的提交，`python3 build.py`。
- 12-12 补改（卡 20261212-001 本人打回：「查看一下 Gemini 提到的问题进行修改」）：英文首页导语删掉和五行「Look for」重复的部分；英文 SMT 04 标题跟着中文换成这一节自己讲的事，英文 02 末句、05 的「main menu」跟中文对齐；适老化交易首页两张手机图的限宽撤掉，回到原尺寸；Agent Matrix 03「怎么算做成」括号里对误放、误报、漏检的白话解释删掉，改指下面对照表的表注（表注原来就写了分母）。没有新事实。
