"""Evidence figures per case section. Every entry points at an ORIGINAL asset
exported by tools/prepare_assets.py. `prov` sets the provenance tag:
  original  – my original screen / file
  team      – team UI (not my visual design)
  research  – research artefact
  photo     – photograph
  recording – screen recording
  live      – the working prototype
Chinese interface text in some artefacts is the original language of the work.
"""

PROV = {
    'original': (['原始界面', 'Original screen'], ''),
    'wire': (['原始线框', 'Original wireframes'], ''),
    'team': (['团队 UI', 'Team UI'], 'prov--team'),
    'research': (['研究材料', 'Research artefact'], ''),
    'photo': (['实拍', 'Photo'], ''),
    'mixed': (['原稿对比', 'Source comparison'], ''),
    'submission': (['提交稿原页', 'Submitted page'], ''),     # 学术提交稿里的一页，英文原文，只裁掉页脚和空白
    'retro': (['2026 复盘图', '2026 diagram'], ''),           # 2026 年回看时新画的图，不是当年的原稿，也不是研究材料
    'diagram': (['按项目记录绘制', 'Drawn from project records'], ''),   # 2026-11-17，Agent Matrix：照项目自己的记录（分工表、复盘、审核卡、台账）画的图，不是界面截图
    'cover-ill': (['原始界面 + 生成插画', 'Original UI + AI illustration'], ''),   # 2026-11-18 卡 20261118-013：封面底图/图标是 Figma AI 生成的装饰，界面是原图
    'cover-gen': (['生成插画', 'AI illustration'], ''),   # 2026-11-18 卡 20261118-017：兴业 SMT 封面只有文字和 Figma AI 生成的 3D 图标，没有界面
}

# (slug, section number) -> list of figures
FIGURES = {
 # ---------------- Qingju ----------------
 # 2026-11-16 夜（交接单 2g）：01、04 节的三张 2021 原稿配图；label / alt / caption 照交接单
 # 2026-11-17（卡 20261117-002「可以的话把白底去掉」）：三张原图白底换成页面底色 #ECF0ED，图框跟着用 'bg' + 'flat'（和 07 节两张一样）
 ('qingju', 1): [
  {'kind': 'image', 'src': 'qingju/growth-system-2021', 'prov': 'research', 'project': 'qingju', 'bg': '#ECF0ED', 'flat': True,
   'label': ['成长体系痛点分析 · 2021（中文）', 'Growth-system pain points · 2021 (Chinese)'],
   'alt': ['2021 原稿「成长体系痛点分析」：左边三条问题，层级深、模块多、感知度弱；右边一张结构图，入口、成长形式、出口三列，任务中心、骑行累积、每日签到三个入口各自连到“达成特定成就”。', 'The 2021 “growth-system pain points” page: three problems on the left (too deep, too many modules, low visibility) and a diagram on the right with three columns (entry, mechanism, outcome), where the task centre, ride accumulation and daily check-in each lead separately to an achievement.'],
   'caption': ['2021 年对当时青桔成长体系的梳理：任务中心、骑行累积、每日签到三个入口，各自通向“达成特定成就”，彼此不相连。问题归为三点：层级深、模块多（任务、等级、勋章、积分四套）、感知弱。', 'A 2021 map of Qingju’s growth system at the time: three entry points (task centre, ride accumulation, daily check-in) each lead separately to “achievement unlocked”, with nothing linking them. Three problems are named: buried too deep, too many modules (tasks, levels, badges, points) and low visibility.']},
  {'kind': 'image', 'src': 'qingju/active-user-stages-2021', 'prov': 'research', 'project': 'qingju', 'bg': '#ECF0ED', 'flat': True,
   'label': ['定义活跃用户 · 2021（中文）', 'Defining an active rider · 2021 (Chinese)'],
   'alt': ['2021 原稿「定义活跃用户」：四列阶段，试用单车（1–3 天）、体验骑行（7 天）、习惯使用（30 天）、分享推荐（3 个月以上）；每列往下是主要指标和主要标准；最下面归成潜力用户、活跃用户、忠实用户。', 'The 2021 “defining an active rider” page: four stage columns, trial (days 1–3), first rides (day 7), habit (day 30) and advocacy (three months and beyond), each with indicators and a threshold beneath; at the bottom, riders are grouped as potential, active or loyal.'],
   'caption': ['把“提高活跃度”拆成四个阶段：试用单车（1–3 天）、体验骑行（7 天）、习惯使用（30 天）、分享推荐（3 个月以上）。每个阶段写了主要指标和判断标准，再归成潜力、活跃、忠实三类用户。', 'The brief to “increase engagement”, broken into four stages: trial (days 1–3), first rides (day 7), habit (day 30) and advocacy (three months and beyond). Each stage has indicators and a threshold, and riders are grouped as potential, active or loyal.']},
  # 2026-11-18 本人在看板上说「完成这部分」；场景图是 Figma 2206:20030 2 倍导出去白底；画像文字照 2206:20310 原稿，原稿的网上照片换成 AI 头像（本人选的）。
  {'kind': 'image', 'src': 'qingju/scenarios-2021', 'prov': 'research', 'project': 'qingju', 'bg': '#ECF0ED', 'flat': True,
   'label': ['核心使用场景 · 2021（中文）', 'Core riding scenarios · 2021 (Chinese)'],
   'alt': ['2021 原稿「核心使用场景」：左边是场景需求分类柱状图，从高到低是上下班、购物逛街、运动、景区旅游、上学、其他；下面两个数字，74.8% 是上下班和上学的通勤需求比例，118.7% 是购物逛街、运动和景区的休闲需求比例；右边一段结论：休闲场景占比较高，用户骑车的增量空间在休闲时间；最下面是 95 后和 00 后的兴趣圈层。', 'The 2021 “core riding scenarios” page: on the left, a bar chart of riding scenarios from most to least chosen — commuting to work, shopping, exercise, sightseeing, getting to school, other; beneath it two figures, 74.8% for commuting to work and school and 118.7% for shopping, exercise and sightseeing; on the right, the conclusion that leisure scenarios rank high and the room for more riding lies in leisure time; at the bottom, the interest circles of riders born after 1995 and after 2000.'],
   'caption': ['团队问卷里的场景需求（多选，所以各项相加会超过 100%）：上下班和上学两项通勤合计 74.8%，购物逛街、运动、景区三项休闲合计 118.7%。通勤时间是固定的，骑行的增量在休闲时间；95 后、00 后的兴趣圈层里，体育、健身、美拍这类提升自我的爱好排在前面。', 'Riding scenarios from the team’s questionnaire (multiple choice, so the options add up to more than 100%): commuting to work and to school together come to 74.8%; shopping, exercise and sightseeing together come to 118.7%. Commutes follow a fixed timetable, so the room for more riding lies in leisure time; among riders born after 1995 and after 2000, self-improving hobbies such as sport, fitness and photography lead their interest circles.']},
 ],
 ('qingju', 2): [
  {'kind': 'image', 'src': 'qingju/research', 'prov': 'research', 'project': 'qingju', 'bg': '#ECF0ED', 'flat': True,
   'label': ['访谈摘要 · 2021（中文）', 'Interview summary · 2021 (Chinese)'],
   'alt': ['2021 年访谈摘要原稿（中文）：访谈提纲说明；11 位受访者关键表述的气泡；一个标为“没有注意过用户成长体系”的百分比；以及两组关键词——成长体系关注点（权益、优惠、收集、社交）与休闲骑行影响因素（自我情感、社交、环境）。', 'Original 2021 interview summary, in Chinese: the interview guide; speech bubbles with key remarks from 11 interviewees; a percentage labelled “had not noticed the growth system”; and two keyword chains — what riders look for in a growth system (status, discounts, collecting, sharing) and what shapes a leisure ride (personal feelings, social needs, environment).'],
   'caption': ['研究摘要原稿（中文），聚焦休闲骑行场景。', 'Original research summary (in Chinese), focused on leisure riding.']},
  {'kind': 'image', 'src': 'qingju/field', 'prov': 'photo', 'project': 'qingju', 'bg': '#ECF0ED', 'flat': True,
   'label': ['实地观察 · 武汉藏龙岛湿地公园', 'Field observation · Canglongdao Wetland Park, Wuhan'],
   'caption': ['实地观察（2021-05-09 18:00–19:30，武汉藏龙岛湿地公园）：现场投放的车多、在骑的少。', 'Field observation (9 May 2021, 18:00–19:30, Canglongdao Wetland Park, Wuhan): many bikes deployed, few in use.']},
 ],
 ('qingju', 3): [
  # 2026-11-18 本人在看板上说「完成这部分」；场景图是 Figma 2206:20030 2 倍导出去白底；画像文字照 2206:20310 原稿，原稿的网上照片换成 AI 头像（本人选的）。2026-11-18 卡 20261118-026 本人意见：不写 AI 生成、不写重新排版，来源标签用「研究材料」。
  {'kind': 'image', 'src': 'qingju/personas-zh', 'src_en': 'qingju/personas-en', 'prov': 'research', 'project': 'qingju', 'bg': '#ECF0ED', 'flat': True,
   'label': ['用户画像 · 三类休闲骑行者', 'Personas · three kinds of leisure rider'],
   'alt': ['三个用户画像：杨志豪，27 岁，一级用户，游览记录型；郭嘉欣，22 岁，二级用户，社交分享型；林小琳，22 岁，三级用户，逛街探店型。每人一行，写着决策力、诉求、痛点各三到四条。', 'Three personas: Yang Zhihao, 27, primary persona, the explore-and-record rider; Guo Jiaxin, 22, secondary persona, the social sharer; Lin Xiaolin, 22, tertiary persona, the shop explorer. Each row lists three or four points under what they decide on, what they want and their pain points.'],
   'caption': ['三类休闲骑行者的画像（2021），由访谈和问卷综合而来：游览记录型、社交分享型、逛街探店型，各自写了决策力、诉求和痛点。', 'Personas for three kinds of leisure rider (2021), synthesised from the interviews and questionnaire: the explore-and-record rider, the social sharer and the shop explorer, each with what they decide on, what they want and their pain points.']},
  {'kind': 'image', 'src': 'qingju/journey', 'prov': 'research', 'project': 'qingju', 'bg': '#ECF0ED', 'flat': True,
   'label': ['用户旅程图 · 游览记录型（杨志豪）', 'Journey map · explore-and-record rider, Yang Zhihao'],
   # 2026-11-30 整站减负第 3 批：大图只留这一张，加编号；另外两张收进下面两行
   'pins': [(1, 23.8, 77), (2, 49.3, 74.7), (3, 94, 74.7), (4, 28.3, 87.4)],
   'notes': [['出发前：找一条好路线要花很久', 'Before the ride: finding a good route takes a long time'],
             ['骑行中：看到好风景，没法随手记下来', 'On the road: no quick way to note a good view'],
             ['骑完：没有成就感，也没有反馈', 'After the ride: no sense of achievement and no feedback'],
             ['最下面一行是从这些痛点推出来的机会点', 'The bottom row turns those pain points into opportunities']],
   'caption': ['', '']},
  {'kind': 'fold', 'summary': ['另外两类骑行者的旅程图', 'Journey maps for the other two riders'], 'figs': [
  {'kind': 'image', 'src': 'qingju/journey-guo', 'prov': 'research', 'project': 'qingju', 'bg': '#ECF0ED', 'flat': True,
   'label': ['用户旅程图 · 社交分享型（郭嘉欣）', 'Journey map · social sharer, Guo Jiaxin (Chinese)'],
   'caption': ['约男朋友去湿地公园：两个人很难同时找到车，骑久了累，不知道哪里适合拍照。机会点落在推荐拍照位置和热门场景信息。',
               'A ride with her boyfriend to a wetland park: two bikes are hard to find at once, a long ride gets tiring, and she can’t tell where the good photo spots are. The opportunities: suggest photo spots and show which places are popular.']},
  {'kind': 'image', 'src': 'qingju/journey-lin', 'prov': 'research', 'project': 'qingju', 'bg': '#ECF0ED', 'flat': True,
   'label': ['用户旅程图 · 逛街探店型（林小琳）', 'Journey map · shop explorer, Lin Xiaolin (Chinese)'],
   'caption': ['约好友去小红书上的热门店：小店导航不准，店铺太远。机会点落在推荐附近店铺、快到时提醒、店铺带清晰图片和准确定位。',
               'A ride with a friend to a shop trending on Xiaohongshu: navigation can’t find small shops and the shop is far away. The opportunities: suggest nearby shops, remind her when she is close, and give each shop clear photos and an exact location.']}]},
 ],
 ('qingju', 4): [
  {'kind': 'image', 'src': 'qingju/user-flow-2021', 'prov': 'research', 'project': 'qingju', 'bg': '#ECF0ED', 'flat': True,
   'label': ['用户流程 · 2021（中文）', 'User flow · 2021 (Chinese)'],
   'alt': ['2021 原稿「用户流程」流程图：选择路线或店铺、扫码开始骑行、结束骑行、获得宝藏、前往宝库查看、使用金币升级宝箱；下方分支是合并路线、发布骑行感受、发布至讨论圈或查看骑行回忆，以及查看风景卡和优惠券。', 'The 2021 user-flow chart: choose a route or shop, scan to start, end the ride, receive treasure, open the vault, upgrade chests with coins; lower branches cover merging routes, writing up the ride, publishing to the route discussion or viewing ride memories, and viewing scenery cards and coupons.'],
   'caption': ['低保真之前的整条路径：选择路线或店铺 → 扫码骑行 → 结束骑行 → 获得宝藏（优惠券、风景卡、金币）→ 去宝库查看 → 用金币升级宝箱。另一支是记录：可以合并多条路线，发布骑行感受，公开的进讨论圈，不公开的进骑行回忆。', 'The whole path before wireframing: choose a route or shop → scan and ride → end the ride → receive treasure (coupons, scenery cards, coins) → open the vault → upgrade chests with coins. A second branch covers recording: merge several routes, write up the ride, then publish it to the route discussion or keep it in ride memories.']},
  # 2026-11-30 整站减负第 3 批：先放主路径 4 屏（和整板同一批图），21 屏整板收进下面一行
  {'kind': 'phones', 'prov': 'wire', 'project': 'qingju', 'n': 4,
   'label': ['低保真 · 主路径', 'Low fidelity · the main path'],
   'items': [('qingju/lofi-r0c0', ['发现路线', 'Find a route']), ('qingju/lofi-r0c3', ['骑行中', 'Riding']),
             ('qingju/lofi-r0c4', ['获得奖励', 'Get the reward']), ('qingju/lofi-r0c6', ['写下感受', 'Write it up'])],
   'caption': ['', ''],
   'more': {'summary': ['看全部 21 屏', 'See all 21 screens'], 'fig':
  {'kind': 'image', 'src': 'qingju/lofi-board', 'prov': 'wire', 'project': 'qingju', 'bg': '#4F4F4F',
   'label': ['低保真原型板 · 21 个界面', 'Low-fidelity board · 21 screens'],
   'alt': ['21 个灰度低保真界面，三行连线。第一行是主流程：地图发现路线、路线预览、路线详情、骑行中、结束骑行获得金币、骑行汇总、写下感受。第二行是店铺地图、路线讨论圈、宝库、宝箱升级、获得风景卡、获得店铺券、发布成功。第三行是个人中心、优惠券条码、我的风景卡、骑行回忆列表与详情。', 'Twenty-one greyscale wireframes in three connected rows. Row one is the main flow: discover a route on the map, preview, route detail, riding, end of ride with coins, ride summary, write a note. Row two covers the shop map, route discussion, treasure vault, chest upgrade, scenery-card and shop-coupon rewards, and the published post. Row three covers the profile menu, coupon barcode, scenery-card collection, and the ride-memory list and detail.'],
   'caption': ['完整的低保真原型板（2021，本人完成）。第一行是主流程。', 'The full low-fidelity board (2021, my work). The first row is the main flow.']}}},
 ],
 # 2026-11-17（卡 20261117-021 选 A，交接单 3c）：06 节改成四块，按一次骑行的先后：寻宝地图 → 路线发现与讨论圈 → 宝库与宝箱 → 记录与回忆
 # 2026-11-18（卡 20261118-003 本人打回：背景和网站统一，不要一黑一块白一块）：前三块图的底色都换成 #F6F8F6，和第 4 块手机条同一个底
 ('qingju', 6): [
  {'kind': 'image', 'src': 'qingju/team-treasure-map', 'prov': 'team', 'project': 'qingju', 'bg': '#F6F8F6', 'narrow': True,
   'label': ['团队高保真 · 寻宝地图', 'Team high fidelity · treasure map'],
   'alt': ['两屏叠放的高保真：前面是美景地图，路线沿途标着不同等级的宝箱；后面是美食地图，店铺围成的范围中间有一个宝箱。底部分栏选中“寻找宝藏”。', 'Two high-fidelity screens, overlapping: in front, the scenery map with chests of different tiers along its routes; behind, the food map, where a chest sits inside a cluster of shops. The bottom tab “Find treasure” is selected.'],
   'caption': ['寻宝地图放在首页的一级分栏里。美景地图按路线走，骑完一条路线开宝箱；美食地图按范围打卡，到范围内任意一家店就算完成。', 'The treasure map sits in a first-level tab on the home screen. The scenery map works by route: finish a route to open its chest. The food map works by area: reach any shop inside the area to check in.']},
  # 2026-11-16（卡 042）：横向三屏拼图不进手机条，单独一条 image，按原比例完整显示（原图宽 1200，正文栏 936，不放大）
  {'kind': 'image', 'src': 'qingju/team-route', 'prov': 'team', 'project': 'qingju', 'bg': '#F6F8F6',
   'label': ['团队高保真 · 路线发现与讨论圈', 'Team high fidelity · route discovery & discussion'],
   'alt': ['三屏拼在一起的团队高保真：左边是某条路线的讨论圈，中间是路线详情（途经风景、里程、照片、他人感受和“去骑车”按钮），右边是收起后的路线卡。', 'Three team high-fidelity screens shown together: a route’s discussion feed on the left, the route detail in the middle (sights, distance, photos, riders’ notes and a “Ride” button), and the collapsed route card on the right.'],
   'caption': ['团队完成的高保真，三屏拼在一起：路线讨论圈、路线详情、收起后的路线卡。', 'High fidelity by the team, three screens shown together: the route discussion feed, the route detail and the collapsed route card.']},
  {'kind': 'image', 'src': 'qingju/team-vault', 'prov': 'team', 'project': 'qingju', 'bg': '#F6F8F6',
   'label': ['团队高保真 · 宝库与宝箱', 'Team high fidelity · vault and chests'],
   'alt': ['左边是宝库一屏：顶部是金币数，中间是当前的骑行宝箱和升级按钮，下面是“我的优惠券”和“我的风景卡”两个分栏。右边是金、银、铜三个等级的宝箱。', 'On the left, the vault screen: the coin balance at the top, the current ride chest with an upgrade button in the middle, and two tabs below, “My coupons” and “My scenery cards”. On the right, the three chest tiers: gold, silver and bronze.'],
   'caption': ['骑行结束后，金币、店铺券和风景卡都收进宝库。金币可以用来升级宝箱，宝箱分金、银、铜三级。', 'After a ride, coins, shop coupons and scenery cards all land in the vault. Coins upgrade the chest, which comes in three tiers: gold, silver and bronze.']},
  {'kind': 'phones', 'prov': 'team', 'project': 'qingju', 'n': 4,
   'label': ['团队高保真 · 记录与回忆', 'Team high fidelity · recording and memories'],
   'items': [('qingju/team-publish', ['发布成功', 'Published']),
             ('qingju/team-merge', ['合并发布', 'Merge and publish']),
             ('qingju/team-memory-list', ['回忆列表', 'Memory list']),
             ('qingju/team-memory', ['骑行回忆', 'Ride memories'])],
   'caption': ['骑行结束后可以把多条路线合并成一篇发布。骑行回忆里每次骑行一张卡，有风景卡的用风景卡做封面，点开能看到感受、照片和路线。', 'After a ride, several routes can be merged into one post. In ride memories each ride is a card, with a scenery card as its cover when there is one; opening it shows the note, photos and route.']},
 ],
 # 2026-11-16（卡 20261116-012）：07 节「2026 复盘」的两张图，只把正文里已有的内容画出来；中英文各一张（'src' 中文页，'src_en' 英文页）
 # 同日傍晚：本人看了白底版觉得在绿色页面上突兀，原图底色改成页面底色 #ECF0ED（--canvas）；图框跟着用 'bg' + 'flat'（无白底、无投影）
 ('qingju', 7): [
  {'kind': 'image', 'src': 'qingju/retro-metric-tree-zh', 'src_en': 'qingju/retro-metric-tree-en', 'prov': 'retro', 'project': 'qingju', 'bg': '#ECF0ED', 'flat': True,
   'label': ['指标树 · 激活 / 频次 / 留存', 'Metric tree · activation / frequency / retention'],
   'alt': ['一张指标树。最上面一行是 2021 原稿的四个阶段：试用、体验、习惯、分享。往下分成三个数：激活（第一次从路线入口完成骑行）、频次（每周骑行次数）、留存（30 天内是否回来再骑）。每个数下面列出 2021 方案里的触点：激活是首页 banner、寻宝地图、路线讨论圈；频次是骑行后的金币、宝箱、店铺券，其中“奖励跟着骑行结算”标为保留，“宝箱升级”标为砍掉；留存是骑行回忆（保留）和风景卡。', 'A metric tree. The top row shows the four stages from the 2021 deck: trial, first rides, habit, advocacy. Below, three numbers: activation (a first ride started from a route entry point), frequency (rides per week) and retention (riding again within 30 days). Under each are the touchpoints from the 2021 proposal: home banner, treasure map and route discussions for activation; post-ride coins, chests and shop coupons for frequency, with post-ride rewards marked keep and chest upgrades marked cut; ride memories (keep) and scenery cards for retention.'],
   'caption': ['2026 年画的指标树：把当年的四个阶段收成三个数，再把 2021 方案里的触点逐一归位，标出今天会保留和砍掉的部分。', 'A metric tree drawn in 2026: the four 2021 stages reduced to three numbers, with each touchpoint from the 2021 proposal put in its place and marked keep or cut.']},
  {'kind': 'image', 'src': 'qingju/retro-experiment-zh', 'src_en': 'qingju/retro-experiment-en', 'prov': 'retro', 'project': 'qingju', 'bg': '#ECF0ED', 'flat': True,
   'label': ['第一个实验 · 奖励什么时候给', 'First experiment · when the reward arrives'],
   'alt': ['一张实验设计图。骑行用户按用户随机分成两组：A 组锁车后立即结算，时间线上奖励落在锁车那一刻；B 组奖励延后、汇总再发放，时间线上奖励落在锁车之后。两组汇到右边一个框：主指标是 7 天复骑率，同时盯住每次复骑对应的奖励成本。', 'An experiment design. Riders are randomised by user into two groups: group A is rewarded the moment the bike is locked; group B receives a batched reward later. Both lead to one box on the right: the primary metric is the 7-day repeat-ride rate, with reward cost per repeat ride as a guardrail.'],
   'caption': ['2026 年的实验设计：按用户随机分两组，比较锁车后立即结算和延后汇总发放，主指标是 7 天复骑率。', 'An experiment designed in 2026: riders randomised into two groups to compare an immediate reward at lock with a batched one, judged on the 7-day repeat-ride rate.']},
 ],
 # ---------------- PlayBook ----------------
 ('playbook', 1): [
  {'kind': 'pair', 'prov': 'original', 'project': 'playbook',
   # 2026-11-27 第 2 版（卡 20261127-004 打回，修改清单 D:\claudestudy\PlayBook改版修改清单-电脑端优先-给Claude.md）：图名跟 01「问题」走，不再写 Studio → App
   # 2026-11-29（卡 20261129-005，用户定「只放成品图」）：App 屏换成团队成品图（ui-*，Figma y00wJNpxhYZT2JMmOcXeEf「UI Pages」），不再放我的中保真线框
   'label': ['PlayBook 的两端 · 创作者 Studio 与粉丝 App', 'Two sides of PlayBook · creator Studio and fan App'],
   'wide': ('playbook/studio-campaign', ['Studio：配置活动、任务、物品与配方', 'Studio: configure campaigns, tasks, items and recipes']),
   'phone': ('playbook/ui-missions', ['App：参与任务', 'App: take part in missions']),
   'caption': ['左：创作者端 Studio 活动页原稿。右：粉丝端 App 任务页。', 'Left: the creator-side Studio campaign page. Right: the fan-side App missions screen.']},
 ],
 # 2026-11-16：新增 02「用户与动线」、07「收藏与展示」，原 02–06 顺延为 03–06、08（07 这一批没有图）
 ('playbook', 2): [
  # 动线图中英文各一张：'src' 是中文页用的，'src_en' 是英文页用的（build.py figure_html 按语言取）
  {'kind': 'image', 'src': 'playbook/flow-before-after-zh', 'src_en': 'playbook/flow-before-after-en', 'prov': 'mixed', 'project': 'playbook',
   'label': ['用户动线 · 从五个平行视图到一条链路', 'User flow · from five parallel views to one loop'],
   'alt': ['用户动线前后对比：上半是客户方需求文档里的五个平行视图，下半是我按一次回访整理的五步参与链路', 'User flow before and after: the client’s five parallel views above, and the five-step participation loop I organised around a single visit below'],
   'caption': ['上：客户方需求文档里的 App 结构。下：我按粉丝一次回访整理的参与链路，每个节点对应 App 里的一组界面。', 'Top: the app structure in the client’s requirements. Bottom: the participation loop I organised around one fan visit; each node maps to a group of App screens.']},
  # 2026-11-27（卡 20261127-003 方案 A）：功能架构图（2024 年秋整理作品集时画的，只有 App）拿掉；图和导出设置留着没删
 ],
 # 2026-11-24（交接单 ⑧）：起草助手从第 11 节挪到 04（没有图，演示挂在 prototypes.py section_demo），原 4–10 键顺延为 5–11
 ('playbook', 3): [
  # 2026-11-29（卡 20261129-005，用户定「只放成品图」）：App 屏换成团队成品图（ui-*，Figma y00wJNpxhYZT2JMmOcXeEf「UI Pages」），不再放我的中保真线框
  # 熔炉废案、早期 UI 和「看全部 5 版」折叠拿掉；合成三个状态的可点原型（prototypes.py）也撤了，流程代码和素材没删
  {'kind': 'phones', 'prov': 'team', 'project': 'playbook', 'n': 4, 'before_demo': True,
   'label': ['合成前，先看清代价', 'See the cost before crafting'],
   'items': [('playbook/ui-craft-quick', ['会得到什么', 'What you will get']), ('playbook/ui-craft-confirm', ['会消耗什么', 'What you will consume'])],
   'whole': [('playbook/ui-craft-zero', ['材料不足：按钮不可点', 'Not enough materials: button disabled'], 0), ('playbook/ui-craft-ready', ['材料齐了', 'Materials ready'], 1)],
   'cap': {'playbook/ui-craft-zero': 390, 'playbook/ui-craft-ready': 390},
   'caption': ['评审后，熔炉拖拽改成配方列表和配方详情；确认前先列出会得到和会消耗的物品。', 'After review, the furnace drag gave way to a recipe list and recipe detail; before confirming, the screen lists what you will get and what you will consume.']},
 ],
 # 2026-11-26（第 2 批第 2 条）：原「反馈与协作」模块（键 6）的图跟着决策块挪进 04 的第二段（cases.py 'then'）。
 # 'pins'：{图名: [(编号, x%, y%)]}，坐标按格子里看得见的那块算（整屏图是 390:844 那一屏，whole / partials 是整张图）；
 # 'notes'：每个编号一行说明，按编号顺序。
 ('playbook', '3b'): [
  # 2026-11-29（卡 20261129-005，用户定「只放成品图」）：App 屏换成团队成品图（ui-*，Figma y00wJNpxhYZT2JMmOcXeEf「UI Pages」），不再放我的中保真线框
  # 第一屏是首页长图的上半截（ui-home-progress，从 ui-home-long@2x 裁 0–2048），整张显示（'whole'）
  {'kind': 'phones', 'prov': 'team', 'project': 'playbook', 'n': 3,
   'label': ['反馈的分量 · 轻提示与领取弹窗', 'Weight of feedback · light cue vs claim dialog'],
   'whole': [('playbook/ui-home-progress', ['日常进度', 'Routine progress'], 0)],
   'items': [('playbook/ui-home-daily-done-long', ['领取之后：每日任务离开首页', 'After claiming: daily tasks leave Home'])],
   'partials': [('playbook/ui-home-popup', ['重要奖励', 'A significant reward'])],
   'cap': {'playbook/ui-home-popup': 330},
   'pins': {'playbook/ui-home-progress': [(1, 88.0, 36.2), (2, 58.0, 78.0)], 'playbook/ui-home-popup': [(3, 88.0, 85.0)]},
   'notes': [['小进度只在右上角留一个小标记，点开才看细节，不弹窗。', 'Minor progress leaves a small marker in the corner; tap it for details. No dialog.'],
             ['每日任务自动判定完成，可以一键全部领取。', 'Daily tasks are detected automatically and can all be claimed at once.'],
             ['值得停下来的奖励，才用弹窗和一次明确的领取。', 'Only a reward worth pausing for gets a dialog and a deliberate claim.']],
   'caption': ['', '']},
 ],
 ('playbook', 4): [
  # 2026-11-29（卡 20261129-005，用户定「只放成品图」）：App 屏换成团队成品图（ui-*，Figma y00wJNpxhYZT2JMmOcXeEf「UI Pages」），不再放我的中保真线框
  # 首页那屏已在 3b 出现，这里不再放
  {'kind': 'phones', 'prov': 'team', 'project': 'playbook', 'n': 3,
   'label': ['创作者上下文与搜索', 'Creator context and search'],
   'items': [('playbook/ui-inventory', ['背包：关注的创作者和相关物品', 'Inventory: followed creators + related items']), ('playbook/ui-search-global', ['全局搜索：分类筛选', 'Global search: categories']), ('playbook/ui-search-creators', ['搜索结果：创作者', 'Results: creators'])],
   'caption': ['日常任务保留创作者上下文；评审后，搜索改为跨社区的全局入口。', 'Everyday tasks keep the creator context; after a product review, search became a global, cross-community entry point.']},
 ],
 # 2026-11-16 第三批：07 节加展示柜四个状态；新增 08「交易与交换」，原 08「交付与反思」顺延为 09
 # 2026-11-26（第 2 批）：原键 5–10 → 5 上下文、6 展示柜、7 交易、8 Remix、9 团队 UI（反馈那张挪到 '4b'）
 ('playbook', 5): [
  # 2026-11-29（卡 20261129-005，用户定「只放成品图」）：App 屏换成团队成品图（ui-*，Figma y00wJNpxhYZT2JMmOcXeEf「UI Pages」），不再放我的中保真线框
  # 成品里没有「推荐选择」那一屏，四个状态改成三个
  {'kind': 'phones', 'prov': 'team', 'project': 'playbook', 'n': 3,
   'label': ['展示柜的三个状态', 'Three showcase states'],
   'items': [('playbook/ui-profile-empty', ['未填充', 'Empty']), ('playbook/ui-profile-filled', ['已填充', 'Filled']), ('playbook/ui-profile-other', ['访客视角：共同关注的创作者', 'Visitor’s view: creators you both follow'])],
   'pins': {'playbook/ui-profile-empty': [(1, 22.0, 60.5)], 'playbook/ui-profile-filled': [(2, 91.0, 47.0)]},
   'notes': [['空的时候，一键展示。', 'When it is empty, one tap shows items.'],
             ['选好的物品摆上架子。', 'The chosen items go on the shelf.']],
   'caption': ['', '']},
 ],
 ('playbook', 6): [
  # 2026-11-29（卡 20261129-005，用户定「只放成品图」）：App 屏换成团队成品图（ui-*，Figma y00wJNpxhYZT2JMmOcXeEf「UI Pages」），不再放我的中保真线框
  # 成品八屏都是 2 倍图；以物换物的两个钉按 ui-barter-1to1@2x 量的：蓝色 You's Item 栏头在 y≈25%，橙色 Tobie's Item 栏头在 y≈62%
  {'kind': 'phones', 'prov': 'team', 'project': 'playbook', 'n': 4,
   'label': ['交易市场', 'Marketplace'],
   'items': [('playbook/ui-market-search', ['市场：物品和 24 小时热度', 'Market: items and 24-hour popularity']), ('playbook/ui-market-sell-orders', ['物品行情：挂单列表', 'Item page: listings']), ('playbook/ui-market-data', ['价格走势与买卖盘', 'Price trend and order book']), ('playbook/ui-market-sell', ['上架出售', 'Listing for sale'])],
   'caption': ['', '']},
  {'kind': 'phones', 'prov': 'team', 'project': 'playbook', 'n': 4,
   'label': ['以物换物', 'Barter'],
   'items': [('playbook/ui-barter-all', ['换物市场：他给什么、要什么', 'Barter market: what they give, what they want']), ('playbook/ui-barter-1to1', ['发起交换', 'Posting a request']), ('playbook/ui-barter-received', ['收到的交换：接受或忽略', 'A received request: accept or ignore']), ('playbook/ui-barter-done', ['交换完成：双方各得各失', 'Trade done: what each side gave and got'])],
   'pins': {'playbook/ui-barter-1to1': [(1, 88.0, 25.0), (2, 88.0, 62.0)]},
   'notes': [['上栏：会失去的物品。', 'Top: the items you will lose.'], ['下栏：想得到的物品。', 'Bottom: the items you want.']],
   'caption': ['', '']},
 ],
 # 2026-11-27（卡 20261127-003 方案 A）：新 04「转折」（sections 第 7 项）：App 活动详情 ↔ Studio 任务画布，两边的分段结构对得上。
 # 两张都是 2026-11-27 从 Figma 按 2 倍新导的（见 tools/prepare_assets.py、docs/sources.md）；只说分段，Studio 段间的 Rewards 和 App 的「最后领取」是不是一回事图上看不出，不写。
 ('playbook', 7): [
  # 2026-11-27 第 2 版（卡 20261127-004 打回，修改清单 D:\claudestudy\PlayBook改版修改清单-电脑端优先-给Claude.md）：1440 宽时 App 线框只有 171px 宽、字看不清，改成上下排（'stack'）：
  # 上面一行 App 两屏（第 1 段进行中、第 2 段上锁）并排，每张最宽 270px；下面 Studio 任务画布满宽。放大按钮在图下面那行（stack 本来就这样），不压 SURE 和 Upload。
  {'kind': 'stack', 'prov': 'original', 'project': 'playbook',
   'label': ['同一场活动的两端 · App ↔ Studio', 'One campaign, two sides · App ↔ Studio'],
   # 2026-11-29（卡 20261129-005）：App 两屏换成团队成品图
   'items': [{'row': [('playbook/ui-mission-detail', ['App 活动详情 · 第 1 段进行中', 'App campaign detail · stage 1 in progress']),
                      ('playbook/ui-mission-partial', ['App 活动详情 · 第 2 段上锁', 'App campaign detail · stage 2 locked'])], 'w': 270},
             ('playbook/studio-mission-nexus', ['Studio 任务画布 · 第 1 段 → 奖励 → 第 2 段', 'Studio mission canvas · stage 1 → rewards → stage 2'])],
   'caption': ['粉丝完成第 1 段才解锁第 2 段；创作者在画布上把每段要做的任务连起来。', 'Fans unlock stage 2 by finishing stage 1; on the canvas, the creator links the tasks each stage asks for.']},
 ],
 # 2026-11-17（卡 20261115-031、20261117-011）：新增 09「二创与联名 / Remix」，原 09「交付与反思」顺延为 10。
 # 五张 Studio 定稿（UX + UI 都是本人），1440 宽画框的 2 倍图，按原比例整张显示，不裁切。
 # 2026-11-17 第 2 版（卡 20261117-017 本人打回：一屏放不下的做成上下滑动）：比 16:9 高的三张（新建挑战、挑战页、作品详情）
 # 加 'scroll': True，放进 16:9 窗口里按窗口宽度整张显示、上下滑动看；另外两张本来就是 16:9，不开。
 # 第 3 版（卡 20261117-017 本人：「侧边栏都是固定的，不要让侧边栏也一起滑动」）：'fixed' 写哪几块界面不跟着滑，
 # 按 2 倍原图（sources/work/playbook/studio-remix-*@2x.png，2880 宽）上量的像素：
 #   新建挑战、挑战页：顶部搜索栏到 y=96（下沿那条线在 y=94–95），左侧菜单到 x=512（右边那条竖线在 x=510–511）；
 #   作品详情：没有左侧菜单；顶部条到 y=96（白底在 y=95 结束），右侧「Message From The Creator」栏从 x=2238 起（2880−2238=642）。
 # 2026-11-26（第 2 批第 1、8 条）：Remix 回到主线，键 9 → 8；页面上用 1200 宽的图（'-1200'），放大时换成 2400 宽的原图（'full'）
 # 2026-11-27（卡 20261127-003 方案 A）：键 8 → 9；主图留两张（作品详情、联名），另外三张收进一组页签（'tabs'，一次看一张）
 ('playbook', 9): [
  # 2026-11-27 第 2 版（卡 20261127-004 打回，修改清单 D:\claudestudy\PlayBook改版修改清单-电脑端优先-给Claude.md）：页签组挪到作品详情前面，加一行引导标题（'head'）
  {'kind': 'tabs', 'label': ['挑战的三页', 'Three challenge pages'], 'head': ['发起和管理挑战', 'Running a challenge'], 'items': [
    (['挑战列表', 'Challenges'], {'kind': 'image', 'src': 'playbook/studio-remix-fan-challenges-1200', 'full': 'playbook/studio-remix-fan-challenges', 'prov': 'original', 'project': 'playbook',
       'label': ['粉丝挑战列表', 'Fan challenges'],
       'caption': ['Fans 页签：进行中和已结束的挑战分开，右上角新建挑战。', 'The Fans tab: ongoing and expired challenges, with “Create New Challenge” at the top right.']}),
    (['新建挑战', 'New challenge'], {'kind': 'image', 'src': 'playbook/studio-remix-new-challenge-1200', 'full': 'playbook/studio-remix-new-challenge', 'prov': 'original', 'project': 'playbook', 'scroll': True,
       'fixed': {'of': 2880, 'top': 96, 'left': 512},
       'label': ['新建挑战', 'New challenge'],
       'caption': ['名称、说明、可提交的文件类型和数量、阶段时间、给粉丝的分成。', 'Name, description, accepted file types and counts, phase timing and the fan’s share.']}),
    (['挑战页', 'Challenge page'], {'kind': 'image', 'src': 'playbook/studio-remix-challenge-page-1200', 'full': 'playbook/studio-remix-challenge-page', 'prov': 'original', 'project': 'playbook', 'scroll': True,
       'fixed': {'of': 2880, 'top': 96, 'left': 512},
       'label': ['挑战页', 'Challenge page'],
       'caption': ['当前阶段、剩余天数和全部投稿，创作者从这里选出获胜者。', 'The current phase, days left and all submissions. The creator picks the winner here.']}),
  ]},
  {'kind': 'image', 'src': 'playbook/studio-remix-submission-detail-1200', 'full': 'playbook/studio-remix-submission-detail', 'prov': 'original', 'project': 'playbook', 'scroll': True,
   'fixed': {'of': 2880, 'top': 96, 'right': 642},
   'label': ['作品详情', 'Submission detail'],
   'caption': ['在画面上框出一块留修改意见，右侧按版本记录往来。', 'Mark an area of the image to comment on it. The side panel keeps the feedback by revision.']},
  {'kind': 'image', 'src': 'playbook/studio-remix-creator-collab-1200', 'full': 'playbook/studio-remix-creator-collab', 'prov': 'original', 'project': 'playbook',
   'label': ['创作者联名', 'Creator collaborations'],
   'caption': ['已联名的物品按合作的创作者分组，另有待审批和收到的申请两个页签。', 'Collaborated items grouped by partner creator, with tabs for pending approvals and incoming requests.']},
 ],
 ('playbook', 10): [
  # 2026-11-29（卡 20261129-005，用户定「只放成品图」）：App 屏换成团队成品图（ui-*，Figma y00wJNpxhYZT2JMmOcXeEf「UI Pages」），不再放我的中保真线框
  # 三张团队 UI 已在上文各节出现，这里换成团队的整条演示稿
  {'kind': 'image', 'src': 'playbook/ui-demo-flow', 'prov': 'team', 'project': 'playbook', 'bg': '#000000',
   'label': ['团队用于产品与投资沟通的演示稿', 'The team’s demo mockup for product and investor conversations'],
   'caption': ['', '']},
 ],
 # ---------------- SMT ----------------
 # 2026-11-16（卡 20261116-014）：夜间版原稿导出的 8 张，1 倍，按原比例整张显示（kind 'image'，不进手机条）。
 # 02 节 1 张、03 节接 2 张、新 05 节「界面」5 张；原 05 顺延成 06。来源和打码见 docs/sources.md
 # 2026-11-18（卡 20261118-028）：01 节加旧版整屏 1 张；label、caption 照 `04-shared/给本人读-SMT改版前后-2026-11-18.md` 第 2 条
 ('smt', 1): [
  {'kind': 'image', 'src': 'smt/old-client', 'prov': 'original', 'project': 'smt', 'bg': '#1E1E1E',
   'label': ['旧版客户端 · 整屏', 'Old client · full screen'],
   'caption': ['改版前的信用交易客户端：左边下单，中间行情和 K 线，下面是持仓表。账号和姓名已打码。', 'The old margin-trading client before the redesign: order entry on the left, quotes and the K-line chart in the middle, positions below. Account numbers and names are masked.']},
 ],
 ('smt', 2): [
  # 2026-11-30 整站减负第 3 批：13 态先放三块典型的，每类业务一块；整板收进下面一行
  {'kind': 'phones', 'prov': 'original', 'project': 'smt', 'n': 3,
   'label': ['信用交易下单板 · 三类业务各一块', 'Margin-trading order panel · one per business'],
   'items': [],
   'whole': [('smt/order-collateral', ['担保品：只有方向、价格、数量', 'Collateral: just side, price and quantity']),
             ('smt/order-sell-repay', ['融资：卖券还款，多一块负债信息', 'Financing: sell to repay, plus a debt summary']),
             ('smt/order-buy-return', ['融券：买券还券，还要选类别和合约', 'Lending: buy to return, plus type and contracts'])],
   'caption': ['', ''],
   'more': {'summary': ['看全部 13 个变体', 'See all 13 variants'], 'fig':
  {'kind': 'image', 'src': 'smt/credit-order-panel', 'prov': 'original', 'project': 'smt', 'bg': '#1E1E1E',
   'label': ['信用交易下单板 · 按业务拆出的 13 个变体', 'Margin-trading order panel · 13 variants by business'],
   'caption': ['同一块下单板按业务拆出的 13 个变体，三行分别是担保品、融资、融券。', 'Thirteen variants of one order panel; the three rows are collateral, margin financing and securities lending.']}}},
 ],
 ('smt', 3): [
  {'kind': 'image', 'src': 'smt/states', 'prov': 'original', 'project': 'smt', 'pad': True,
   'label': ['行状态', 'Row states'],
   'caption': ['上方复刻所依据的原稿行状态截图（默认、选中、悬停）；无数据变体在原稿中保留行高。', 'The source crop the replica follows (default, selected, hover); the no-data variant keeps the row height in the source.']},
  # 2026-11-30 整站减负第 3 批：8 态先放三块；行情组件那张很长，收进下面一行
  {'kind': 'phones', 'prov': 'original', 'project': 'smt', 'n': 3,
   'label': ['买卖档位 · 三种典型状态', 'Bid/ask levels · three typical states'],
   'items': [],
   'whole': [('smt/level-5v', ['五档，竖排', 'Five levels, vertical']), ('smt/level-5h', ['五档，横排', 'Five levels, horizontal']), ('smt/level-10v', ['十档，竖排', 'Ten levels, vertical'])],
   'caption': ['', ''],
   'more': {'summary': ['看全部 8 个变体', 'See all 8 variants'], 'fig':
  {'kind': 'image', 'src': 'smt/level-variants', 'prov': 'original', 'project': 'smt', 'bg': '#1E1E1E',
   'label': ['买卖档位 · 8 个变体', 'Bid/ask levels · 8 variants'],
   'caption': ['买卖档位的 8 个变体：五档和十档、展开和收起、横排和竖排。', 'Eight variants of the bid/ask levels: five or ten levels, expanded or collapsed, horizontal or vertical.']}}},
  {'kind': 'fold', 'summary': ['看全部行情组件', 'See all market-data components'], 'figs': [
  {'kind': 'image', 'src': 'smt/market-components', 'prov': 'original', 'project': 'smt', 'bg': '#1E1E1E',
   'label': ['行情组件', 'Market-data components'],
   'caption': ['行情类组件排在一起：股票详情头、买卖档位、委托队列、分笔成交、资金流向等。', 'Market-data components side by side: stock header, bid/ask levels, order queue, time and sales, capital flow and more.']}]},
 ],
 ('smt', 4): [
  {'kind': 'image', 'src': 'smt/trade-components', 'prov': 'original', 'project': 'smt', 'bg': '#1E1E1E',
   'label': ['交易控件与变体', 'Trading controls and variants'],
   'caption': ['买入 3 种、卖出 6 种状态（选中、聚焦、未选中，有无角标）。', 'Buy has 3 states and sell has 6 (selected, focused, unselected, with or without a badge).']},
 ],
 ('smt', 5): [
  # 2026-11-30 整站减负第 3 批：五张整屏一次看一张，页签切换（做法同 PlayBook Remix）
  {'kind': 'tabs', 'label': ['五张整屏', 'Five full screens'], 'items': [
   (['资产首页', 'Asset home'],
  {'kind': 'image', 'src': 'smt/screen-asset-home', 'prov': 'original', 'project': 'smt', 'bg': '#1E1E1E',
   'label': ['资产首页', 'Asset home'],
   'caption': ['资产首页：上面是多账户总览，下面是持仓，右边是快捷入口。', 'Asset home: multi-account overview on top, positions below, quick entries on the right.']}),
   (['主菜单', 'Main menu'],
  {'kind': 'image', 'src': 'smt/screen-main-menu', 'prov': 'original', 'project': 'smt', 'bg': '#1E1E1E',
   'label': ['主菜单', 'Main menu'],
   'caption': ['主菜单展开：T+0 套利、网格交易、套利工具、策略研发四组入口。', 'Main menu open: four groups of entries — T+0 arbitrage, grid trading, arbitrage tools and strategy research.']}),
   (['快速挂单', 'Quick order'],
  {'kind': 'image', 'src': 'smt/screen-quick-order', 'prov': 'original', 'project': 'smt', 'bg': '#1E1E1E',
   'label': ['快速挂单', 'Quick order'],
   'caption': ['快速挂单：左边下单板，中间十档盘口和分时图，右边分笔成交，下面持仓表。', 'Quick order: order panel on the left, ten-level order book and intraday chart in the middle, time and sales on the right, positions below.']}),
   (['篮子下单', 'Basket order'],
  {'kind': 'image', 'src': 'smt/screen-basket-order', 'prov': 'original', 'project': 'smt', 'bg': '#1E1E1E',
   'label': ['篮子下单', 'Basket order'],
   'caption': ['篮子算法 · 篮子下单：左边设组合、方向、算法和时段，右边逐只调整成分股的委托方向、数量和权重。', 'Basket algorithm · basket order: set the portfolio, direction, algorithm and time window on the left; adjust each constituent’s side, quantity and weight on the right.']}),
   (['网格策略', 'Grid strategy'],
  {'kind': 'image', 'src': 'smt/screen-grid-strategy', 'prov': 'original', 'project': 'smt', 'bg': '#1E1E1E',
   'label': ['网格策略', 'Grid strategy'],
   'caption': ['网格策略 · 多档预埋：左边设基准价、价差、档位数和每档数量，右边是运行中的网格任务，下面是任务明细。', 'Grid strategy · multi-level pre-set orders: base price, spread, number of levels and quantity per level on the left; running grid tasks on the right; task details below.']}),
  ]},
 ],
 # 2026-11-18（卡 20261118-028）：新 06 节「改版前后」三组图，label、caption 照 `04-shared/给本人读-SMT改版前后-2026-11-18.md` 第 5 条。
 # 下单面板两张是 1 倍截图（518、608 宽），比正文栏窄：放进 'phones' 的 'whole'（不套竖屏框、不带 screen 类、显示宽度上限 = 原图宽），
 # 桌面并排、手机两列；不用 'image'，因为 .frame img{width:100%} 会把它们放大。快速交易「改版后」复用 05 节的 smt/screen-quick-order。
 ('smt', 6): [
  {'kind': 'image', 'src': 'smt/layout-flow', 'prov': 'original', 'project': 'smt', 'bg': '#1E1E1E',
   'label': ['版面动线 · 上下排布到左右分屏', 'Reading path · from top-and-bottom to left-right'],
   'caption': ['左：旧版上下单一布局，查找信息效率低。右：新版左右分屏，合理分配快速入口。虚线是浏览的顺序。', 'Left: the old single top-and-bottom layout, where finding information was slow. Right: the new left-right split, with room set aside for quick entries. The dashed lines show the reading order.']},
  {'kind': 'phones', 'prov': 'original', 'project': 'smt', 'n': 2, 'stack': True,
   'label': ['下单面板 · 改版前后', 'Order panel · before & after'],
   'items': [],
   'whole': [('smt/order-panel-before', ['下单面板 · 改版前', 'Order panel · before']), ('smt/order-panel-after', ['下单面板 · 改版后', 'Order panel · after'])],
   # 2026-11-30 整站减负第 3 批：前后两张钉同一组编号，图注缩短
   'pins': {'smt/order-panel-before': [(1, 41.5, 18.6), (2, 49.2, 39.7), (3, 46.3, 56.2)], 'smt/order-panel-after': [(1, 52.3, 20.9), (2, 52.3, 59.2), (3, 52.3, 70)]},
   'notes': [['方向：两个单选圆圈 → 并排的「买入」「卖出」按钮', 'Direction: two radio buttons → side-by-side Buy and Sell buttons'],
             ['数量：只有一个「全部」→ 全部、1/2、1/3、1/4 一点就填', 'Quantity: only “All” → All, 1/2, 1/3 or 1/4 in one tap'],
             ['下单按钮：和取消一样大 → 更长、更突出', 'Order button: same size as Cancel → longer and more prominent']],
   'caption': ['账号和姓名已打码。', 'Account numbers and names are masked.']},
  {'kind': 'image', 'src': 'smt/quick-trade-before', 'prov': 'original', 'project': 'smt', 'bg': '#1E1E1E',
   'label': ['快速交易 · 改版前', 'Quick trade · before'],
   'pins': [(1, 4.2, 42), (2, 18.1, 18.3), (3, 34, 37)],
   'caption': ['', '']},
  {'kind': 'image', 'src': 'smt/screen-quick-order', 'prov': 'original', 'project': 'smt', 'bg': '#1E1E1E',
   'label': ['快速交易 · 改版后', 'Quick trade · after'],
   'pins': [(1, 45.7, 4.6), (2, 19.6, 41), (3, 30.8, 9.5)],
   'notes': [['主菜单：左边竖排一列 → 顶部横排', 'Main menu: a column on the left → a row along the top'],
             ['十档盘口：买卖左右并排 → 卖盘在上、买盘在下', 'Order book: bids and asks side by side → asks above, bids below'],
             ['账户资产：夹在订单页签后面 → 单独一行，放到最上面', 'Account assets: tucked behind the order tabs → a row of their own at the top']],
   'caption': ['', '']},
 ],
 # 2026-11-17（卡 20261117-013，交接单第 0 节）：新 06 节「适老化方案」，大通证券关怀版五组手机界面，2 倍图（打码版）。
 # 750×1624 的十张和竖屏框（390:844）比例一致，放 'items'；交易首页两张是比一屏长的整页稿（600×1698、600×1860），
 # 放 'whole' 整张显示、顶对齐，关怀版比原版矮一截是稿子本来的样子。
 # 2026-11-18（卡 20261118-028）：前面加了 06 节「改版前后」，这一节顺延成 07，键从 ('smt', 6) 改成 ('smt', 7)，内容没动。
# 2026-11-18（卡 030 选 A）：大通拆成 smt 案例页的第二个 tab（cases.py CASES['smt']['tabs'] 里 id 'daton'），
# 这一节是那个 tab 的 01 节，键从 ('smt', 7) 改成 ('daton', 1)，五组图内容没动。
 ('daton', 1): [
  {'kind': 'phones', 'prov': 'original', 'project': 'smt', 'n': 2,
   'label': ['交易首页 · 关怀版与原版', 'Trading home · Care mode vs Standard'],
   'items': [],
   'whole': [('smt/daton-home-care', ['关怀版', 'Care mode']), ('smt/daton-home-standard', ['原版', 'Standard'])],
   'caption': ['① 常用功能放进大格子，放在好点到的位置 ② 核心功能用高对比的色块，点击范围更大 ③ 主要组件的可点区域大于 60×60pt，底部图标换成文字', '① Frequent functions sit in large tiles within easy reach ② Core functions get high-contrast blocks with larger tap areas ③ Main components have tap areas larger than 60×60pt; bottom-bar icons become text']},
  {'kind': 'phones', 'prov': 'original', 'project': 'smt', 'n': 2,
   'label': ['买入页面 · 关怀版与原版', 'Buy screen · Care mode vs Standard'],
   'items': [('smt/daton-buy-care', ['关怀版', 'Care mode']), ('smt/daton-buy-standard', ['原版', 'Standard'])],
   'caption': ['① 买入、卖出、撤单、查询、持仓的标签放大，可点范围扩大 ② 最新价移到顶部，同时显示涨跌额和涨跌幅 ③ 选市场和输代码合在一起，输入代码后系统判断所属市场 ④ 委托方式和价格合成一栏，价格栏随委托方式变化 ⑤ 最小字号大于 18pt，盘口移到下方并放大 ⑥ 盘口和持仓做成标签切换', '① The Buy, Sell, Cancel, Query and Holdings tabs are enlarged, with wider tap areas ② The latest price moves to the top, shown with its change and change % ③ Market selection merges with the stock-code field: the system detects the market from the code ④ Order type and price share one row; the price field changes with the order type ⑤ Minimum type size above 18pt; the order book moves below the form and is enlarged ⑥ Order book and holdings become two tabs']},
  {'kind': 'phones', 'prov': 'original', 'project': 'smt', 'n': 3,
   'label': ['三种委托方式 · 关怀版', 'Three order types · Care mode'],
   'items': [('smt/daton-order-limit', ['限价', 'Limit order']), ('smt/daton-order-market', ['市价', 'Market order']), ('smt/daton-order-star-market', ['科创板市价', 'STAR Market · market order'])],
   'caption': ['委托方式不同，可选项也不同：系统按股票的市场和类型调整。左起：限价、市价、科创板市价。', 'Options change with the order type: the system adjusts them to the stock’s market and type. From left: limit order, market order, STAR Market market order.']},
  {'kind': 'phones', 'prov': 'original', 'project': 'smt', 'n': 3,
   'label': ['持仓页面 · 关怀版与原版', 'Holdings · Care mode vs Standard'],
   'items': [('smt/daton-holdings-care', ['关怀版', 'Care mode']), ('smt/daton-holdings-care-sheet', ['关怀版 · 点持仓后', 'Care mode · after tapping a holding']), ('smt/daton-holdings-standard', ['原版', 'Standard'])],
   'caption': ['① 币种切换从滑动改成「切换」按钮加底部弹窗 ② 三列改成两列，总资产单独一行 ③ 点一只持仓的股票，从底部弹出买入、卖出、行情', '① Currency switching changes from a swipe to a “Switch” button with a bottom sheet ② Three columns become two, with total assets on its own line ③ Tapping a holding opens a bottom sheet with Buy, Sell and Quote']},
  {'kind': 'phones', 'prov': 'original', 'project': 'smt', 'n': 2,
   'label': ['还款 · 关怀版与原版', 'Margin repayment · Care mode vs Standard'],
   'items': [('smt/daton-repay-care', ['关怀版', 'Care mode']), ('smt/daton-repay-standard', ['原版', 'Standard'])],
   'caption': ['① 最小字号放大到 18pt，最新价放到更显眼的位置 ② 布局和买入、卖出页统一 ③ 可点区域大于 44×44pt，委托方式和价格合成一栏 ④ 持仓从右侧弹出改成标签切换', '① Minimum type size raised to 18pt; the latest price moves to a more prominent position ② Layout matches the buy and sell screens ③ Tap areas larger than 44×44pt; order type and price share one row ④ Holdings move from a right-side panel to a tab']},
 ],
 # ---------------- Commons Fridge ----------------
 # 2026-11-15 加：'fridge/sub-*' 八张取自最终提交稿（23 页横版 PDF）的原页，页码写在 label 里；来源见 docs/sources.md
 # 2026-11-30 整站减负第 3 批：英文论文页改成站内的卡片或白底图，原页收进下面一行
 # 第 2 版（卡 20261201-008 批注）：不带原稿的米底和裁切痕迹
 ('commons-fridge', 1): [
  {'kind': 'cards', 'prov': 'original', 'project': 'fridge', 'n': 4, 'stand': True,
   'label': ['四种行为情境', 'Four behavioural situations'],
   'items': [{'src': 'fridge/persona-a', 'title': ['A 短周期自管', 'A Self-manager'], 'text': ['少买点、快点吃，不想要一张管所有事的清单', 'Buy little, eat soon; no list that runs everything']},
             {'src': 'fridge/persona-b', 'title': ['B 怕得罪人', 'B Negotiator'], 'text': ['宁愿自己清理，也不想在群里像在怪谁', 'Would rather clean up than sound like blaming someone in the group chat']},
             {'src': 'fridge/persona-c', 'title': ['C 照看公共空间', 'C Keeper'], 'text': ['最后总是我收拾，只想坏之前有人说一声', 'Always ends up tidying; just wants a word before things go off']},
             {'src': 'fridge/persona-d', 'title': ['D 守住边界', 'D Defender'], 'text': ['规则一开始没定，后来再提就像指责', 'No rules at the start, so raising them later sounds like an accusation']}],
   'caption': ['说的是情境，不是人格：同一个人会在它们之间移动。人像是示意插画。', 'These are situations, not personality types: the same person moves between them. The portraits are illustrations.'],
   'more': {'summary': ['看原稿整页', 'See the full page'], 'fig':
    {'kind': 'image', 'src': 'fridge/sub-personas', 'prov': 'submission', 'project': 'fridge', 'bg': '#F6F0E3',
     'label': ['四个行为情境画像 · 原稿', 'Four behavioural personas · original page'], 'caption': ['', '']}}},
  {'kind': 'emotion', 'prov': 'original', 'project': 'fridge',   # 2026-12-01（卡 20261201-013 选 C）：原稿 sub-curves 的数照搬，一格不改；线画成平滑的，节点在原位
   'label': ['四条情绪曲线', 'Four emotional curves'],
   'lines': [('a', (2, 1, 1, 0, 1, 0)), ('c', (1, 1, 0, -1, 0, -1)), ('b', (1, 1, 0, -2, 0, 1)), ('d', (0, 0, -1, -2, -2, -2))],
   'names': {'a': ['短周期自管', 'Self-manager'], 'b': ['怕得罪人', 'Negotiator'], 'c': ['照看公共空间', 'Keeper'], 'd': ['守住边界', 'Defender']},
   'notes': [('s4', ['S4，出了问题、得有人开口', 'S4: something is wrong, someone must say so'], ['B、C、D 落到自己的最低点，A 没掉到 0 以下', 'B, C and D hit their lowest; A stays at 0 or above']),
             ('b', ['B 回升得最高', 'B recovers the furthest'], ['把吃的挪到公共桌', 'Moves food to a shared table']),
             ('d', ['D 一直没有回升', 'D never recovers'], ['', ''])],
   'caption': ['最低点在 S4：出了问题、得有人开口。', 'The lowest point is S4: something is wrong and someone must say so.'],
   'more': {'summary': ['看原稿整页', 'See the full page'], 'fig':
    {'kind': 'image', 'src': 'fridge/sub-curves', 'prov': 'submission', 'project': 'fridge', 'bg': '#F6F0E3',
     'label': ['四条情绪曲线 · 原稿', 'Four emotional curves · original page'],
     'caption': ['四条曲线共用一条横轴（S1–S6 六个阶段）。纵轴是相对位置，要看的是形状，不是高度。', 'Four curves share one horizontal axis, stages S1 to S6. The vertical axis is relative: read the shape, not the height.']}}},
  {'kind': 'fold', 'summary': ['从访谈到功能，走了哪七步', 'Seven steps from interviews to features'], 'figs': [
   {'kind': 'image', 'src': 'fridge/sub-chain', 'prov': 'submission', 'project': 'fridge', 'bg': '#F6F0E3',
    'label': ['从访谈到功能的推导链', 'How each step produced the next'],
    'pins': [(n, x, 41.6) for n, x in enumerate((13.2, 26.9, 40.6, 54.4, 68.1, 81.9, 95.6), 1)],
    'notes': [['五场访谈：大家已有的习惯', 'Five interviews: habits people already have'], ['行为卡 U01–U05：按行为编码', 'Behaviour cards U01–U05: coded by behaviour'],
              ['四个画像：按行为分，不按人口特征', 'Four personas: behavioural, not demographic'], ['旅程和情绪：六个阶段，四条曲线', 'Journey and emotion: six stages, four curves'],
              ['失效点：旅程在哪里断掉', 'Failure points: where the journey breaks'], ['设计原则：系统可以做什么', 'Design principles: what the system may do'],
              ['功能与角色：真正做出来的', 'Features and character: what was actually built']],
    'caption': ['前五步来自访谈，后两步是我的设计判断。', 'Steps 1 to 5 rest on the interviews; 6 and 7 are my design decisions.']}]},
  {'kind': 'fold', 'summary': ['五场访谈的卡片', 'Cards from the five interviews'], 'figs': [
   {'kind': 'image', 'src': 'fridge/research', 'prov': 'research', 'project': 'fridge', 'pad': True,
    'label': ['五场共享冰箱习惯访谈 · U01–U05', 'Five shared-fridge habit interviews · U01–U05'],
    'caption': ['访谈卡片（中文原稿）。', 'Interview cards (Chinese originals).']}]},
 ],
 # 2026-11-24（交接单 6h）：02、04 两节的四张 v1.7 截图换成 3D 小样里同一件事的画面（tools/prepare_assets.py 'fridge/3d-*'，docs/sources.md）
 ('commons-fridge', 2): [
  {'kind': 'phones', 'prov': 'original', 'project': 'fridge', 'n': 2,
   'label': ['3D 小样 · 首页与放进去', '3D prototype · home and putting in'],
   'items': [('fridge/3d-home', ['在冰箱前：只做这一刻需要的事', 'At the fridge: only what this moment needs']), ('fridge/3d-add-plan', ['放进去：记下一个计划', 'Put in: record a plan'])],
   'caption': ['不再要求完整库存，只在放入、查看处理、买菜前这几个时刻帮忙。', 'No complete inventory: help only when putting in, checking, and before shopping.']},
 ],
 ('commons-fridge', 3): [
  {'kind': 'cards', 'prov': 'original', 'project': 'fridge', 'n': 3,
   'label': ['九种失灵方式里的前三种', 'Three of the nine failures'],
   'items': [{'title': ['开封的东西被忘掉', 'Opened food is forgotten'], 'text': ['→ 到了计划的时候提醒，卡上写放了几天', '→ It surfaces as its plan comes due, and the card says how many days it has been in']},
             {'title': ['同样的包装没主人，占着好几个月', 'Identical packs with no owner sit for months'], 'text': ['→ 「发现东西」入口，归属锁成未知，留 48 小时', '→ A “found something” entry that locks ownership to unknown for 48 hours']},
             {'title': ['该提醒的没提醒，怕像在抱怨', 'A reminder goes unsent for fear of complaining'], 'text': ['→ 托企鹅说一声，不写是谁（3D 小样）', '→ Ask the penguin to pass it on, unnamed (3D prototype)']}],
   'caption': ['', '']},
  {'kind': 'fold', 'summary': ['看全部九种失灵方式', 'See all nine failures'], 'figs': [
   {'kind': 'image', 'src': 'fridge/sub-failures', 'prov': 'submission', 'project': 'fridge', 'bg': '#F6F0E3',
    'label': ['九种共享冰箱失灵的方式', 'Nine ways a shared fridge fails'],
    'pins': [(1, 33.0, 26.3), (2, 66.9, 26.3), (3, 97, 26.3), (4, 33.4, 50), (5, 67.3, 50), (6, 97, 50), (7, 33.4, 75.4), (8, 67.3, 75.4), (9, 97, 75.4)],
    'notes': [['开封的东西淡出注意，直到坏掉', 'Opened food fades from attention until it spoils'], ['同样的包装没有主人，占位几个月', 'Identical packs with no owner take up space for months'],
              ['该发的提醒没发', 'A prompt that should be sent is not sent'], ['软规则挡不住一直多买', 'Soft rules collapse under constant over-buying'],
              ['规则定得太晚', 'Rules are set too late to work'], ['计划被旅行、截止日期或家里的变动打断', 'A plan is interrupted by travel, deadlines or a change at home'],
              ['剩菜没了时间、状态和负责的人', 'Leftovers lose their time, state and responsible person'], ['整理的活都落在一个人身上', 'Upkeep falls on one person'],
              ['为了避开冲突，干脆退出', 'A user withdraws to avoid conflict']],
    'caption': ['卡片底下的编号（例如 U02 · U05）是它出自哪几场访谈。', 'The codes under each card (for example U02 · U05) name the interviews it came from.']}]},
  {'kind': 'fold', 'summary': ['每种失灵，对应做了什么', 'What was built in answer to each'], 'figs': [
   {'kind': 'image', 'src': 'fridge/sub-failure-to-feature', 'prov': 'submission', 'project': 'fridge', 'bg': '#F6F0E3',
    'label': ['每个失效点，对应做出来的一样东西', 'What was built in answer to each failure'],
    'pins': [(1, 8, 25.8), (2, 8, 32.6), (3, 8, 39.4), (4, 8, 46.1), (5, 8, 52.9), (6, 8, 59.7), (7, 8, 66.5), (8, 8, 73.3), (9, 8, 80.0)],
    'notes': [['按计划提醒，不按保质期；卡上写放了几天', 'Plan, not expiry; the card says how many days it has been in'], ['「发现东西」入口，归属锁成未知，留 48 小时', 'A found-something entry: ownership locked to unknown, held for 48 hours'],
              ['不出现名字，按区域分；处理回执 48 小时后自己消失', 'No names, grouped by area; the handled receipt erases itself after 48 hours'], ['自己声明「这区满了」，加一张买菜前的只读页', 'A self-declared “this area is full”, plus a read-only before-you-shop screen'],
              ['入住时三步设置，带三条约定，可以跳过', 'A three-step move-in setup with three agreements, skippable'], ['不自动过期，没有计时，没有推送', 'Nothing expires on its own: no timers, no notifications'],
              ['限时「请吃」不改归属；快速录入只记打算', 'A time-limited offer never changes ownership; quick entry records intent'], ['归属跟着位置走，整理是这一区的事，不是某个人的事', 'Ownership follows the place, so tidying is about an area, not a person'],
              ['四步搬出交接，至少留一块受保护的个人区', 'A four-step move-out handover and at least one protected personal area']],
    'caption': ['最右一列是它在哪一版做出来。', 'The last column is the version it shipped in.']}]},
 ],
 ('commons-fridge', 4): [
  {'kind': 'phones', 'prov': 'original', 'project': 'fridge', 'n': 2,
   'label': ['3D 小样 · 位置、归属与权限', '3D prototype · location, ownership and permission'],
   'items': [('fridge/3d-other-on-my-shelf', ['小满的果酱在我的层：没有处理按钮', 'Xiaoman’s jam on my shelf: no button to dispose of it']), ('fridge/3d-unknown', ['没人认的保鲜盒：“不知道是谁的”', 'An unclaimed container: “not sure whose”'])],
   'caption': ['没人认的东西一直是“不知道是谁的”，直到有人说“这是我的”。', 'An unclaimed item stays “not sure whose” until someone says “this is mine”.']},
 ],
 ('commons-fridge', 5): [
  {'kind': 'image', 'src': 'fridge/photo-touch', 'prov': 'photo', 'project': 'fridge', 'narrow': True,
   'label': ['冰箱门上的实体入口 · 研究者演示', 'Physical entry on the fridge door · researcher demo'],
   'caption': ['在真实厨房里：碰一下冰箱门上的入口，手机打开对应页面。', 'In a real kitchen: touching the entry on the fridge door opens the matching phone route.']},
  {'kind': 'penguins', 'prov': 'original', 'project': 'fridge',
   'label': ['企鹅角色 · 邀请 / 确认 / 发现', 'Penguin character · invite / acknowledge / found'],
   'items': [('fridge/penguin-add', ['邀请一个动作', 'Invite an action']), ('fridge/penguin-received', ['确认一条记录', 'Acknowledge a record']), ('fridge/penguin-manage', ['一起查看', 'Check together']), ('fridge/penguin-found', ['发现了东西', 'Found something'])],
   'caption': ['用 AI 辅助探索后，我挑选并精修成一套一致的角色，每个表情对应一种交互时刻。', 'Explored with AI assistance, then selected and refined into one consistent character; each expression maps to an interaction moment.']},
  {'kind': 'cards', 'prov': 'original', 'project': 'fridge', 'n': 3,
   'label': ['后三轮修改', 'The last three rounds'],
   'items': [{'src': 'fridge/round-3', 'title': ['第 3 轮', 'Round 3'], 'text': ['先定优先级：性格第一，关系第二', 'Priorities set: personality first, relationship second']},
             {'src': 'fridge/round-4a', 'title': ['第 4a 轮', 'Round 4a'], 'text': ['全身比例换成大头比例', 'Full-body proportions become head-led']},
             {'src': 'fridge/round-4b', 'title': ['第 4b 轮，被选中', 'Round 4b, selected'], 'text': ['只用不透明的平涂', 'Strictly opaque flat fills']}],
   'caption': ['', ''],
   'more': {'summary': ['看原稿整页', 'See the full page'], 'fig':
    {'kind': 'image', 'src': 'fridge/sub-rounds', 'prov': 'submission', 'project': 'fridge', 'bg': '#F6F0E3',
     'label': ['四轮修改，每一轮被要求改什么', 'Four rounds, and what each one was told to fix'], 'caption': ['', '']}}},
  {'kind': 'fold', 'summary': ['前两轮被否掉的图和理由', 'Renders refused in the first two rounds, and why'], 'figs': [
   {'kind': 'image', 'src': 'fridge/sub-refusals', 'prov': 'submission', 'project': 'fridge', 'bg': '#F6F0E3',
    'label': ['否掉一张图的三个理由', 'Three documented reasons for refusing a render'],
    'pins': [(n, x, 30.5) for n, x in enumerate((3.8, 23.2, 42.6, 62, 81.4), 1)],
    'notes': [['猫和狗：像通用的 AI 吉祥物', 'Cat and dog: reads as generic AI mascot art'], ['企鹅 alpha 校准：要透明底，出来的带暗角', 'Penguin alpha test: asked for transparency, came back with a vignette'],
              ['企鹅背景修正：棋盘格被画进图里，透明是假的', 'Penguin background fix: the checkerboard is baked in, so the transparency is fake'], ['企鹅第 2 版：NFC 标太大，身体太像模板', 'Penguins, revision 2: NFC mark too large, bodies too templated'],
              ['双猫第 1 版：渐变和亮眼，违反平涂规则', 'Two cats, revision 1: gradients and glossy eyes break the flat-fill rule']],
    'caption': ['取自生成记录。最终稿放弃透明底，统一用一种米白。', 'Taken from the generation record. The final sources dropped transparency for one uniform off-white.']}]},
 ],
 # 2026-11-30 整站减负第 3 批：06 节配图，用 04 节那两张 3D 小样的物品卡，只截卡片
 ('commons-fridge', 6): [
  {'kind': 'phones', 'prov': 'original', 'project': 'fridge', 'n': 2,
   'label': ['3D 小样 · 两张物品卡', '3D prototype · two item cards'],
   'items': [],
   'partials': [('fridge/cut-owner', ['个人的东西，显示主人的名字', 'A personal item shows its owner’s name']), ('fridge/cut-unknown', ['没有主人的，写“不知道是谁的”', 'An item with no owner reads “not sure whose”'])],
   'cap': {'fridge/cut-owner': 390, 'fridge/cut-unknown': 390},
   'round': {'fridge/cut-owner': 60, 'fridge/cut-unknown': 60},
   'caption': ['', '']},
 ],
 # 2026-11-23：新 07「3D 小样」（交接单 6f ②、6g 第 2、3 条）。五张小样录屏，GIF 转成动态 WebP（tools/prepare_assets.py ANIMS）。
 # 两行：第一行三张整屏（对应正文第 1 段），第二行冰箱贴和每周结算（对应第 2 段）。同一行等高、顶对齐，放不下就等比缩，不换行；
 # 手机上第一行排成 2+1（styles.css .anims）。一张图里只有一只企鹅。待机两张没用（docs/sources.md）
 ('commons-fridge', 7): [
  {'kind': 'anims', 'prov': 'original', 'project': 'fridge',
   'label': ['', ''], 'caption': ['', ''],   # 交接单只给了每张的图注，没给整组的图名和图注：都不出
   'rows': [
    [('fridge/3d-open-door', ['点一下，门开了', 'Tap, and the door opens']),
     ('fridge/3d-drag-shelf', ['拿起来，拖到别的层', 'Pick it up, drag it to another shelf']),
     ('fridge/3d-penguin-cheer', ['吃掉一样，企鹅得一条鱼', 'Eat something, the penguin gets a fish'])],
    [('fridge/3d-magnet-drag-turn', ['冰箱贴：抓中间是挪，抓边上是转', 'Magnets: grab the middle to move, the edge to turn']),
     ('fridge/3d-weekly-pass', ['一周没有东西放坏，得一枚冰箱贴', 'A week with nothing spoiled earns a magnet'])],
   ]},
 ],
 # 2026-11-18：前面插了 06「产品化」（v2.0，交接单 6e），「下一步」从 07 顺延为 08，这两张图跟着挪
 # 2026-11-23：前面又插了 07「3D 小样」，「下一步」顺延为 09
 # 2026-11-24（交接单 6h）：原 08「原型与结果」并进 07，「下一步」回到 08
 ('commons-fridge', 8): [
  {'kind': 'image', 'src': 'fridge/penguin-motion', 'prov': 'original', 'project': 'fridge', 'pad': True,
   'label': ['展览动态研究', 'Exhibition motion study'],
   'caption': ['角色的下一步：把邀请与确认做成触觉和动态反馈。', 'Next for the character: turning invite and acknowledge into tactile and motion feedback.']},
  {'kind': 'fold', 'summary': ['一套备好的比较测试', 'A comparison test, printed and ready'], 'figs': [
   {'kind': 'image', 'src': 'fridge/sub-test-not-run', 'prov': 'submission', 'project': 'fridge', 'bg': '#F6F0E3',
    'label': ['评估材料', 'The evaluation kit'],
    'pins': [(1, 23.5, 28.6), (2, 23.5, 36.4), (3, 23.5, 44.2), (4, 23.5, 52.0), (5, 23.5, 59.8), (6, 23.5, 67.6)],
    'notes': [['参与者说明，每人一页', 'Participant instructions, one page each'], ['观察表，只记事实', 'Observer sheet, facts only'], ['评分表，每个方向五个量表', 'Rating sheet, five scales per direction'],
              ['NFC 读取测试表，每张标签裸读和带壳各 5 次', 'NFC read-test sheet, five bare and five cased reads per tag'], ['顺序卡，三种顺序抵消先后影响', 'Sequence cards, three orders to cancel order effects'], ['选择矩阵，看完证据才填', 'Selection matrix, filled in only after evidence review']],
    'caption': ['获批的伦理路线只覆盖关于已有习惯的访谈，这套测试留到下一轮。', 'The approved ethics route covered interviews about existing habits, so this test is for the next round.']}]},
 ],
 # ---------------- Agent Matrix ----------------
 # 2026-11-17：四张图，中英文各一张（'src' 中文页，'src_en' 英文页）。本人在卡 20261115-001 第 3 版通过；图注照交接单第 3 节。
 # 2026-11-25 重讲成 5 节（交接单第 14 节，卡 20261125-001；卡 20261124-009 选 C、20261124-012 选 A）。图跟着挪：
 #   旧 01 九个问题 + 旧 02 飞书两张 → 新 01；旧 03 审核卡 → 新 02（前面加每天卡数）；新 03 四组前后对照是新出的；
 #   旧 07 撤回 8 秒 → 新 04；旧 06 等着的六张卡 + 旧 08 信任等级 → 新 05。旧 01 的十四个 agent 分工图不再放（文件留着）。
 ('agent-matrix', 1): [
  {'kind': 'image', 'src': 'agent-matrix/fig-sequence-zh', 'src_en': 'agent-matrix/fig-sequence-en', 'prov': 'diagram', 'project': 'matrix',
   'label': ['九个问题，各引出一个机制', 'Nine problems, one mechanism each'],
   'caption': ['每个机制，都是被一个具体的问题逼出来的。', 'Every mechanism was forced by one specific problem.'],
   # 2026-11-28（做法单 03节拆短 · 01 节）：飞书两张截图收成图下面一行折叠（带横向小图）；点开是原来那组上下叠放的图，原样，图注只在折叠那一行里出
   'more': {'name': ['当时的飞书看板', 'The Feishu board at the time'],
            'sub': ['上：我定的计划。下：agent 此刻在做什么。', 'Top: the plan I set. Bottom: what each agent is doing now.'],
            'hint': ['看两张截图', 'See both screenshots'], 'thumb': 'agent-matrix/thumb-feishu-kanban',
            'fig':
   # 2026-11-24（交接单第 11 节，卡 20261124-005 选 A）：飞书多维表两张截图上下叠放（'stack'）：上面甘特（只留前 13 行），下面看板（原样）。
   # 图注已写明上 / 下，每张图下面不再出小字
   # 2026-11-29（PM 面试官清单 P2-8）：两张图各有自己的替代文字和短名（'alts'，build.py 的 stack 读它），不再共用图注那一句
     {'kind': 'stack', 'prov': 'original', 'project': 'matrix',
   'label': ['', ''],
   'items': [('agent-matrix/feishu-gantt-top13', ['', '']), ('agent-matrix/feishu-kanban', ['', ''])],
   'alts': {
    'agent-matrix/feishu-gantt-top13': (['飞书多维表的甘特视图：13 行任务，每行有状态、进度条和横跨 2026 年 10 月到 12 月的时间条。', 'The Gantt view of a Feishu Base table: 13 tasks, each with a status, a progress bar and a time bar running from October to December 2026.'], ['飞书甘特视图', 'Feishu Gantt view']),
    'agent-matrix/feishu-kanban': (['飞书多维表的看板视图：按未开始、进行中、完成分三列，每张卡写着计划开始、计划结束、进度和项目。', 'The kanban view of a Feishu Base table, in three columns (not started, in progress, done); each card shows planned start, planned end, progress and project.'], ['飞书看板视图', 'Feishu kanban view'])},
   'caption': ['上：我定的计划。下：agent 此刻在做什么。', 'Top: the plan I set. Bottom: what each agent is doing now.'],
   'cap_hidden': True}}},
 ],
 # 新 02：每天卡数（cards_full.json 按卡片创建日重算，见 docs/sources.md）和一张示例审核卡，放在正文后、原型前（'before_demo'）；原型是审核中心小原型（#try）。
 # 审核卡是 2026-11-21 用审核中心小原型拍的示例卡，整卡比一屏高，放进 16:9 窗口上下滑，左侧菜单不动
 # 2026-11-25（卡 20261126-005 打回）：照审核中心现在的样子，顶上那行小字导航（到 y=100）、底下的决定栏（最下面 228，上沿 72 渐隐）也不动；
 # 右边那栏（背景 / 你定了以后 / 记录，x 1944–2722、y 530–1638，按 2 倍图量的卡片边框）先跟着往上走，走到离顶 112 停住
 ('agent-matrix', 2): [
  {'kind': 'image', 'src': 'agent-matrix/fig-daily-cards-zh', 'src_en': 'agent-matrix/fig-daily-cards-en', 'prov': 'diagram', 'project': 'matrix', 'before_demo': True,
   'label': ['每天新来的卡', 'New cards each day'],
   'caption': ['柱子上的数是当天所有项目的卡，深色是作品集的。', 'The number above each bar counts every project that day; the dark part is the portfolio.']},
  # 2026-11-30（PM 面试官清单 P1-5，卡 20261130-004 本人选 A）：这张图不再放进滑动窗（它和紧接着的可运行原型长得一样）。
  # 改成解剖图：整张卡缩小放左边，五个问题各钉一个编号，右边五行短注；窄屏短注排到图下面。
  # 'anat'：{'pins': [(编号, x%, y%)]（按整张图算）, 'notes': 每个编号一行 [中, 英]}。编号放在各块标题字的右边，
  # 原图上量的位置见 ~/其他任务/claudestudy/evidence/2026-11-29-作品集-AgentMatrix-PM面试官清单/P1-拍板/五问位置.md（x 往右多挪约 3.4%，不压标题字）；
  # 5 号小样里放在框的右上角、分不清指哪个框，这里挪进「你定了以后」框里、标题那一行的右端（先试过紧挨标题 77.2/32.3，压住框里第一行字的开头，改到右端只碰行尾）。
  # 以前滑动窗的写法（'scroll' 加 'fixed'：顶栏 100、左栏 496、底栏 228 渐隐 72、右栏贴顶 112）在 git 历史里，卡 20261126-005
  {'kind': 'image', 'src': 'agent-matrix/review-card', 'prov': 'original', 'project': 'matrix', 'before_demo': True,
   'anat': {'pins': [(1, 52.5, 5.7), (2, 83.9, 16.0), (3, 32.8, 59.3), (4, 29.4, 15.0), (5, 91.5, 31.0)],
            'notes': [['要我做什么', 'What I am being asked to do'], ['为什么走到这一步', 'Why we are at this point'], ['看哪里', 'Where to look'],
                      ['可以怎么选', 'What the options are'], ['定了以后会怎样', 'What happens once I decide']]},
   'label': ['一张审核卡', 'A review card'],
   'caption': ['五个问题答满才能交，少一个提交时就被拒。这是示例卡，不是真实待办。', 'All five must be answered before a card can be raised; leave one out and the submission is rejected. This is an example card, not a live item.']},
 ],
 # 新 03：四组前后对照，每张从哪来见 docs/sources.md「2026-11-25：Agent Matrix 重讲（5 节）」
 # 2026-11-28（做法单 03节拆短，卡 20261126-009 选 A）：首页封面那组变成一个框里的前后对比（'compare'，'at_feature'：跟在原话下面）；
 # 用的是按这一栏两倍宽另导的一份（-w，1904 宽）。另外三组挪进 03 节三行折叠里（cases.py 'folds'），点开是下面 '3-playbook' 等三组 duo
 ('agent-matrix', 3): [
  {'kind': 'compare', 'prov': 'original', 'project': 'matrix', 'at_feature': True,
   'label': ['', ''],
   'before': ('agent-matrix/ba-covers-before-w', 'agent-matrix/ba-covers-before-en-w'),
   'after': ('agent-matrix/ba-covers-after-w', 'agent-matrix/ba-covers-after-en-w'),
   'tags': [['改之前', 'Before'], ['改之后', 'After']],
   # 2026-11-30（卡 20261130-007 选 A）：冰箱、青桔两张封面换了，「改之后」这张照现在的本机首页重截（截法拼法和 11-25 一样），图注补一句说明。
   # 11-18 那版的原图留着：sources/work/agent-matrix/ba-covers-after-1118.png、ba-covers-after-en-1118.png
   'caption': ['PlayBook 的摆法留着，另外三张各换一种。图里是现在的首页：冰箱和青桔两张在 11 月底又重做过一轮。', 'PlayBook keeps its layout; the other three each get their own. The picture shows the home page as it is now: the Fridge and Qingju covers were redone once more at the end of November.']},
 ],
 ('agent-matrix', '3-playbook'): [
  {'kind': 'duo', 'prov': 'original', 'project': 'matrix', 'label': ['', ''],
   'items': [('agent-matrix/ba-playbook-before', ['改之前', 'Before'], 'agent-matrix/ba-playbook-before-en'), ('agent-matrix/ba-playbook-after', ['改之后', 'After'], 'agent-matrix/ba-playbook-after-en')],
   'caption': ['原来下面是固定的六步，现在没有固定顺序。', 'There used to be six fixed steps below; now there is no set order.']},
 ],
 # 兴业 SMT：两张只差顶上两个标签页，并排后很小；「改之后」那张标一个编号，说明就是原来的图注，下面不再出图注。编号放在标签页右边的空白处
 ('agent-matrix', '3-smt'): [
  {'kind': 'duo', 'prov': 'original', 'project': 'matrix', 'label': ['', ''],
   'items': [('agent-matrix/ba-smt-before', ['改之前', 'Before'], 'agent-matrix/ba-smt-before-en'), ('agent-matrix/ba-smt-after', ['改之后', 'After'], 'agent-matrix/ba-smt-after-en')],
   'pins': {'agent-matrix/ba-smt-after': [(1, 45, 12.6)], 'agent-matrix/ba-smt-after-en': [(1, 66, 12.3)]},   # 编号放在第二个标签字的右边，390 宽也不压字（11-28 验收量过 41 / 62 会压）
   'notes': [['顶部多了两个标签页，兴业和大通各占一个。', 'Two tabs at the top now, one for Industrial Securities and one for Daton.']],
   'caption': ['', '']},
 ],
 ('agent-matrix', '3-fridge'): [
  {'kind': 'duo', 'prov': 'original', 'project': 'matrix', 'label': ['', ''],
   'items': [('agent-matrix/ba-fridge-before', ['停下的那一版', 'The version that stopped'], 'agent-matrix/ba-fridge-before-en'), ('agent-matrix/ba-fridge-after', ['之后上线的 3D 一节', 'The 3D section that went live'], 'agent-matrix/ba-fridge-after-en')],
   'caption': ['停下的那一版只有文字；之后冰箱本身成了界面。', 'The version that stopped was text only; afterwards the fridge itself became the interface.']},
 ],
 # 2026-11-23（交接单第 10 节）：撤回 8 秒。都裁自示例数据截图（卡上有「示例卡片」）；'before_demo'：放在正文后、原型（批次图）前。2026-11-25 从旧 07 挪到新 04
 # 改之前 / 改之后两条 13:1 的扁图并排会缩到三分之一宽、字看不清，所以上下排（'stack'）
 ('agent-matrix', 4): [
  {'kind': 'stack', 'prov': 'original', 'project': 'matrix', 'before_demo': True,
   'label': ['', ''],   # 每张图下面已经写了改之前 / 改之后，上面不再出一行图名
   'items': [('agent-matrix/undo-before', ['改之前', 'Before']), ('agent-matrix/undo-after', ['改之后', 'After'])],
   'caption': ['以前点完只闪一下「已记下」；现在停 8 秒，可以撤回。', 'Before, a decision just flashed “Saved”. Now it stays for eight seconds, with Undo.']},
  {'kind': 'stack', 'prov': 'original', 'project': 'matrix', 'before_demo': True,   # 交接单写的是 image；也是扁图（8:1），用 stack 让放大按钮不盖住「通过」
   'label': ['', ''],   # 交接单只给了图注，没给图名：不出图名那一行
   'items': [('agent-matrix/undo-restored', ['', ''])],
   'caption': ['撤回以后，意见和图上批注都还在。', 'After Undo, the comment and the pinned note are still there.']},
 ],
 # 2026-11-28（做法单第三部分，卡 20261127-009 选 A）：04 节细线表下面三行折叠，点开各一张审核中心截图（示例数据，1440 宽 1 倍截图裁出来，原宽 1054 不放大）。
 # lines 没用做法单写的「新-1440-浅色」（那张带真实卡片标题），换成「谁在干 · 只有没动静的」里示例数据的时间表；who 第一行「额度用完」是造的测试状态，裁掉了
 ('agent-matrix', '4-first'): [
  {'kind': 'image', 'src': 'agent-matrix/rc-first', 'prov': 'original', 'project': 'matrix', 'label': ['', ''],
   'caption': ['审核中心截图，示例数据', 'Review centre screenshot, example data']},
 ],
 ('agent-matrix', '4-lines'): [
  {'kind': 'image', 'src': 'agent-matrix/rc-lines', 'prov': 'original', 'project': 'matrix', 'label': ['', ''],
   'caption': ['审核中心截图，示例数据', 'Review centre screenshot, example data']},
 ],
 ('agent-matrix', '4-who'): [
  {'kind': 'image', 'src': 'agent-matrix/rc-who', 'prov': 'original', 'project': 'matrix', 'label': ['', ''],
   'caption': ['审核中心截图，示例数据', 'Review centre screenshot, example data']},
 ],
 # 2026-11-25：旧 06「等着的六张卡」和旧 08 信任等级并进新 05「下一步」。信任图换成 2026-11-24 的台账（ledger/trust.md 逐格核对）
 # 2026-11-29（PM 面试官清单 P0-1、P1-7③）：信任图换成 2026-11-29 的台账（逐格对照在 claudestudy/evidence/2026-11-29-作品集-AgentMatrix-PM面试官清单/P0-1-信任图/）；
 # 六张卡那张图底的脚注去掉「机制已经上线，还没有一张卡真的这样走过」，图名点明是做游戏时的卡
 ('agent-matrix', 5): [
  {'kind': 'image', 'src': 'agent-matrix/fig-who-waits-zh', 'src_en': 'agent-matrix/fig-who-waits-en', 'prov': 'diagram', 'project': 'matrix',
   'label': ['做游戏时在等的六张卡', 'Six cards waiting during the game work'],
   'caption': ['不急、有推荐选项的可以先走；要我亲眼看、亲手做的仍然等我。', 'Non-urgent cards with a recommended option can go ahead; what I must see or do myself still waits.']},
  {'kind': 'image', 'src': 'agent-matrix/fig-trust-zh', 'src_en': 'agent-matrix/fig-trust-en', 'prov': 'diagram', 'project': 'matrix',
   'label': ['四级信任等级和台账', 'Four trust levels and the ledger'],
   'caption': ['每类任务从最低一级开始。', 'Every task type starts at the lowest level.']},
 ],
}
