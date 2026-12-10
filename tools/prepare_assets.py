"""Export the original project screens used by the website.

Every file written here is a resized copy of an original source screen,
photo or recording poster. Nothing is redrawn. The only edits are:
  * resizing / WebP compression;
  * Qingju wireframes: individual screens cut from the lo-fi board and the
    board's teal flow arrows removed (sources/work/clean_qingju_lines.py);
  * tobie/face.webp: a circular crop of the existing avatar illustration.
  * gen/*: cover decorations generated with Figma AI on 2026-11-18 (card 20261118-013).
    They are not project work, only backdrops/icons on the home covers. qj-bike-chest is
    cut from the clay render by tools/cut_gen_clay.py.

Run:  python3 tools/prepare_assets.py                      (all assets)
      python3 tools/prepare_assets.py playbook/app-home    (only the named ones; the rest stay byte-identical)
Output: dist/assets/work/<project>/*.webp and dist/assets/work/manifest.json
"""
from pathlib import Path
import json
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent                              # 简历作品集投递/
OUT = ROOT / 'dist' / 'assets' / 'work'
SRC = ROOT / 'sources'
EXP = REPO / '04-shared' / 'output' / 'portfolio' / 'assets'      # output/ moved to 04-shared/ on 2026-10-20
V2 = REPO / '04-shared' / 'output' / 'portfolio' / 'v2' / 'assets'

# name -> (source path, max width, quality)
JOBS = {
    # PlayBook App 团队成品图（Figma y00wJNpxhYZT2JMmOcXeEf「UI Pages」，2026-11-29 导出 2x；卡 20261129-005）
    'playbook/ui-demo-flow': (SRC / 'work' / 'playbook' / 'ui-demo-flow@2x.png', 1600, 84),
    'playbook/ui-craft-zero': (SRC / 'work' / 'playbook' / 'ui-craft-zero@2x.png', 780, 86),
    'playbook/ui-craft-ready': (SRC / 'work' / 'playbook' / 'ui-craft-ready@2x.png', 780, 86),
    'playbook/ui-craft-confirm': (SRC / 'work' / 'playbook' / 'ui-craft-confirm@2x.png', 780, 86),
    'playbook/ui-craft-quick': (SRC / 'work' / 'playbook' / 'ui-craft-quick@2x.png', 780, 86),
    'playbook/ui-home-progress': (SRC / 'work' / 'playbook' / 'ui-home-progress@2x.png', 780, 86),
    'playbook/ui-home-popup': (SRC / 'work' / 'playbook' / 'ui-home-popup@2x.png', 780, 86),
    'playbook/ui-home-daily-done-long': (SRC / 'work' / 'playbook' / 'ui-home-daily-done-long@2x.png', 780, 86),
    'playbook/ui-inventory': (SRC / 'work' / 'playbook' / 'ui-inventory@2x.png', 780, 86),
    'playbook/ui-search-global': (SRC / 'work' / 'playbook' / 'ui-search-global@2x.png', 780, 86),
    'playbook/ui-search-creators': (SRC / 'work' / 'playbook' / 'ui-search-creators@2x.png', 780, 86),
    'playbook/ui-missions': (SRC / 'work' / 'playbook' / 'ui-missions@2x.png', 780, 86),
    'playbook/ui-mission-detail': (SRC / 'work' / 'playbook' / 'ui-mission-detail@2x.png', 780, 86),
    'playbook/ui-mission-partial': (SRC / 'work' / 'playbook' / 'ui-mission-partial@2x.png', 780, 86),
    'playbook/ui-profile-empty': (SRC / 'work' / 'playbook' / 'ui-profile-empty@2x.png', 780, 86),
    'playbook/ui-profile-filled': (SRC / 'work' / 'playbook' / 'ui-profile-filled@2x.png', 780, 86),
    'playbook/ui-profile-other': (SRC / 'work' / 'playbook' / 'ui-profile-other@2x.png', 780, 86),
    'playbook/ui-market-search': (SRC / 'work' / 'playbook' / 'ui-market-search@2x.png', 780, 86),
    'playbook/ui-market-sell-orders': (SRC / 'work' / 'playbook' / 'ui-market-sell-orders@2x.png', 780, 86),
    'playbook/ui-market-data': (SRC / 'work' / 'playbook' / 'ui-market-data@2x.png', 780, 86),
    'playbook/ui-market-sell': (SRC / 'work' / 'playbook' / 'ui-market-sell@2x.png', 780, 86),
    'playbook/ui-barter-all': (SRC / 'work' / 'playbook' / 'ui-barter-all@2x.png', 780, 86),
    'playbook/ui-barter-1to1': (SRC / 'work' / 'playbook' / 'ui-barter-1to1@2x.png', 780, 86),
    'playbook/ui-barter-received': (SRC / 'work' / 'playbook' / 'ui-barter-received@2x.png', 780, 86),
    'playbook/ui-barter-done': (SRC / 'work' / 'playbook' / 'ui-barter-done@2x.png', 780, 86),
    # identity
    'tobie/avatar': (SRC / 'tobie-avatar.png', 500, 90),
    # 2026-12-08 首页试做「3D 首屏」版（预览分支）：3D 半身像和五个小物件，透明底 PNG。没导出时 build.py 用旧头像顶着、小物件留空位。
    # 半身像首屏最大显示 520 宽，导 1040（2 倍），≤ 250KB；小物件最大显示 210 宽，导 420，每个 ≤ 80KB。
    # 2026-12-10 卡 20261210-003 选 C：换成 2.5D 视差的新形象（原表情、不戴面具那版），源图 1042×1414 透明底，原尺寸导出。
    # 旧半身像的源图 bust.png 留着没删。新图配的深度图、光照图在下面的 MAPS 里，三张同一个画框，换一张就要三张一起换。
    'tobie/bust': (SRC / 'home3d' / 'bust-25d.png', 1042, 92),     # 质量 92：和本人在隐藏页上看过的那版一样，约 130KB
    'home3d/prop-compass': (SRC / 'home3d' / 'prop-compass.png', 420, 82),
    'home3d/prop-question': (SRC / 'home3d' / 'prop-question.png', 420, 82),
    'home3d/prop-bulb': (SRC / 'home3d' / 'prop-bulb.png', 420, 82),
    'home3d/prop-pen': (SRC / 'home3d' / 'prop-pen.png', 420, 82),
    'home3d/prop-sparkle': (SRC / 'home3d' / 'prop-sparkle.png', 420, 82),
    # Qingju — 2021
    'qingju/cover': (SRC / 'qingju-cover.png', 1920, 82),
    'qingju/research': (SRC / 'work' / 'qingju' / 'research-2021.png', 1920, 82),
    'qingju/journey': (SRC / 'work' / 'qingju' / 'journey-2021.png', 1920, 84),
    'qingju/journey-guo': (SRC / 'work' / 'qingju' / 'journey-guo-2021.png', 1920, 84),
    'qingju/journey-lin': (SRC / 'work' / 'qingju' / 'journey-lin-2021.png', 1920, 84),
    'qingju/field': (SRC / 'work' / 'qingju' / 'field-2021.png', 1920, 82),
    'qingju/team-route': (SRC / 'work' / 'qingju' / 'team-route-2021.png', 1200, 84),   # 2026-11-18 卡 20261118-003：上方白底换成 #F6F8F6，见 docs/sources.md
    'qingju/team-memory': (SRC / 'work' / 'qingju' / 'team-memory@2x.png', 800, 86),   # 2 倍原稿，见 docs/sources.md 2026-11-15
    'qingju/lofi-board': (SRC / 'work' / 'qingju-lofi-board-raw.png', 2400, 80),
    # 2026-11-16：07 节「2026 复盘」的两张图，中英文各一张（03-qingju/portfolio/figures/，2800 宽；正文栏 936，导出 2 倍），见 docs/sources.md
    'qingju/retro-metric-tree-zh': (SRC / 'work' / 'qingju' / 'retro-metric-tree-zh.png', 1920, 86),
    'qingju/retro-metric-tree-en': (SRC / 'work' / 'qingju' / 'retro-metric-tree-en.png', 1920, 86),
    'qingju/retro-experiment-zh': (SRC / 'work' / 'qingju' / 'retro-experiment-zh.png', 1920, 86),
    'qingju/retro-experiment-en': (SRC / 'work' / 'qingju' / 'retro-experiment-en.png', 1920, 86),
    # 2026-11-16 夜：01、04 节的三张 2021 原稿配图（交接单 2g；03-qingju/portfolio/figures/，只缩放压缩，不裁切），见 docs/sources.md
    'qingju/growth-system-2021': (SRC / 'work' / 'qingju' / 'growth-system-2021.png', 1920, 86),
    'qingju/active-user-stages-2021': (SRC / 'work' / 'qingju' / 'active-user-stages-2021.png', 1920, 86),
    'qingju/user-flow-2021': (SRC / 'work' / 'qingju' / 'user-flow-2021.png', 1920, 86),
    # 2026-11-18 本人说「完成这部分」：01 节核心使用场景（2021 原稿）、03 节三个用户画像（中英文各一张），见 docs/sources.md
    'qingju/scenarios-2021': (SRC / 'work' / 'qingju' / 'scenarios-2021.png', 1920, 86),
    'qingju/personas-zh': (SRC / 'work' / 'qingju' / 'personas-zh.png', 1920, 86),
    'qingju/personas-en': (SRC / 'work' / 'qingju' / 'personas-en.png', 1920, 86),
    # 2026-11-17：06 节新增的团队高保真（卡 20261117-021，交接单 3c），见 docs/sources.md
    'qingju/team-treasure-map': (SRC / 'work' / 'qingju' / 'team-treasure-map-2021.png', 1120, 86),
    'qingju/team-vault': (SRC / 'work' / 'qingju' / 'team-vault-2021.png', 1920, 86),
    'qingju/team-publish': (SRC / 'work' / 'qingju' / 'team-publish-2021.png', 800, 86),
    'qingju/team-merge': (SRC / 'work' / 'qingju' / 'team-merge-2021.png', 800, 86),
    'qingju/team-memory-list': (SRC / 'work' / 'qingju' / 'team-memory-list-2021.png', 800, 86),
    # PlayBook — 2023–24
    'playbook/studio-editor': (EXP / 'studio-editor.png', 2400, 84),
    'playbook/studio-campaign': (EXP / 'studio-campaign.png', 1464, 84),
    # cover: team high-fidelity screens cut from the 2021 showcase page (Figma lfqzkEzhH33yq5kvIkNEqW 2206:20841), 2026-11-16
    'qingju/hifi-map': (SRC / 'work' / 'qingju-hifi' / 'map.png', 800, 86),
    'qingju/hifi-route': (SRC / 'work' / 'qingju-hifi' / 'route.png', 795, 86),
    'qingju/hifi-chests': (SRC / 'work' / 'qingju-hifi' / 'chests.png', 890, 88),
    # cover pieces (2026-11-17, card 20261117-020; reused 2026-11-18 for card 20261118-013): single screens cut from the
    # same two exports (see CROP), and the three chests with the page background removed by tools/cut_qingju_chests.py
    'qingju/hifi-phone-map': (SRC / 'work' / 'qingju-hifi' / 'map.png', 800, 90),
    'qingju/hifi-phone-food': (SRC / 'work' / 'qingju-hifi' / 'map.png', 800, 90),
    'qingju/hifi-phone-discussion': (SRC / 'work' / 'qingju-hifi' / 'route.png', 800, 90),
    # 封面装饰（Figma AI 生成，2026-11-18 卡 20261118-013 选 A、-017 SMT 改 S1）——不是项目成果
    'gen/smt-icon-window': (SRC / 'work' / 'gen' / 'smt-icon-window.png', 900, 84),
    'gen/cf-door': (SRC / 'work' / 'gen' / 'cf-door.png', 1200, 84),
    'gen/qj-map': (SRC / 'work' / 'gen' / 'qj-map.png', 1200, 84),
    'gen/qj-bike-chest': (SRC / 'work' / 'gen' / 'qj-bike-chest.png', 900, 88),
    'qingju/hifi-chests-cut': (SRC / 'work' / 'qingju-hifi' / 'chests-cut.png', 890, 92),
    'playbook/app-craft-missing': (EXP / 'app-craft-insufficient.png', 780, 86),
    'playbook/app-craft-ready': (EXP / 'app-craft-ready.png', 780, 86),
    'playbook/app-craft-confirm': (EXP / 'app-craft-confirm.png', 780, 86),
    # live demos: still frames from the original Studio recordings (tools/extract_playbook_frames.py)
    'playbook/live-recipe-00': (SRC / 'work' / 'playbook-live' / 'recipe-00.png', 1440, 76),
    'playbook/live-recipe-01': (SRC / 'work' / 'playbook-live' / 'recipe-01.png', 1440, 76),
    'playbook/live-recipe-02': (SRC / 'work' / 'playbook-live' / 'recipe-02.png', 1440, 76),
    'playbook/live-recipe-03': (SRC / 'work' / 'playbook-live' / 'recipe-03.png', 1440, 76),
    'playbook/live-recipe-04': (SRC / 'work' / 'playbook-live' / 'recipe-04.png', 1440, 76),
    'playbook/live-recipe-05': (SRC / 'work' / 'playbook-live' / 'recipe-05.png', 1440, 76),
    'playbook/live-recipe-06': (SRC / 'work' / 'playbook-live' / 'recipe-06.png', 1440, 76),
    'playbook/live-recipe-07': (SRC / 'work' / 'playbook-live' / 'recipe-07.png', 1440, 76),
    'playbook/live-recipe-08': (SRC / 'work' / 'playbook-live' / 'recipe-08.png', 1440, 76),
    'playbook/live-recipe-09': (SRC / 'work' / 'playbook-live' / 'recipe-09.png', 1440, 76),
    'playbook/live-recipe-10': (SRC / 'work' / 'playbook-live' / 'recipe-10.png', 1440, 76),
    'playbook/live-recipe-11': (SRC / 'work' / 'playbook-live' / 'recipe-11.png', 1440, 76),
    'playbook/live-recipe-12': (SRC / 'work' / 'playbook-live' / 'recipe-12.png', 1440, 76),
    'playbook/live-recipe-13': (SRC / 'work' / 'playbook-live' / 'recipe-13.png', 1440, 76),
    'playbook/live-recipe-14': (SRC / 'work' / 'playbook-live' / 'recipe-14.png', 1440, 76),
    'playbook/live-items-00': (SRC / 'work' / 'playbook-live' / 'items-00.png', 1440, 76),
    'playbook/live-items-01': (SRC / 'work' / 'playbook-live' / 'items-01.png', 1440, 76),
    'playbook/live-items-02': (SRC / 'work' / 'playbook-live' / 'items-02.png', 1440, 76),
    'playbook/live-items-03': (SRC / 'work' / 'playbook-live' / 'items-03.png', 1440, 76),
    'playbook/live-comments-00': (SRC / 'work' / 'playbook-live' / 'comments-00.png', 1440, 76),
    'playbook/live-comments-01': (SRC / 'work' / 'playbook-live' / 'comments-01.png', 1440, 76),
    'playbook/live-comments-02': (SRC / 'work' / 'playbook-live' / 'comments-02.png', 1440, 76),
    'playbook/live-comments-03': (SRC / 'work' / 'playbook-live' / 'comments-03.png', 1440, 76),
    # 2026-11-16：重做的三个演示用到的小部件，裁自上面的画面（tools/extract_playbook_parts.py）
    'playbook/live-recipe-icons': (SRC / 'work' / 'playbook-live' / 'parts' / 'recipe-icons.png', 768, 90),
    'playbook/live-items-nodes': (SRC / 'work' / 'playbook-live' / 'parts' / 'items-nodes.png', 924, 90),
    'playbook/app-home': (SRC / 'work' / 'playbook' / 'app-home@2x.png', 780, 88),   # 2 倍原稿，见 docs/sources.md 2026-11-15
    # 2026-11-16：用户动线前后对比图，中英文各一张（02-playbook/portfolio/figures/，2800×2980；正文栏 936，导出 2 倍），见 docs/sources.md
    'playbook/flow-before-after-zh': (SRC / 'work' / 'playbook' / 'flow-before-after-zh.png', 1920, 86),
    'playbook/flow-before-after-en': (SRC / 'work' / 'playbook' / 'flow-before-after-en.png', 1920, 86),
    'playbook/app-inventory': (EXP / 'app-inventory.png', 390, 88),
    'playbook/app-reward': (SRC / 'work' / 'playbook' / 'app-reward@2x.png', 660, 88),   # 2026-11-16 换成 2 倍图（原来是 EXP 里 330 宽的那张）；页面上显示宽度仍不超过 330
    # 2026-11-16 第三批：02-playbook/portfolio/figures/ 里 2026-11-16 从 Figma 导出后切出来的图，只切、没改内容，见 docs/sources.md
    'playbook/feature-map': (SRC / 'work' / 'playbook' / 'feature-map-2024.png', 1920, 86),   # 2026-11-17 起页面不再引用（换成下面两张重画版），留着只为整批重导时不出错
    # 2026-11-17：功能架构图重画版，内容照 2024 年那张，只换呈现方式；中英文各一张（2800×1944，导出 2 倍），见 docs/sources.md
    'playbook/feature-map-zh': (SRC / 'work' / 'playbook' / 'feature-map-zh.png', 1920, 86),
    'playbook/feature-map-en': (SRC / 'work' / 'playbook' / 'feature-map-en.png', 1920, 86),
    'playbook/app-furnace-draft': (SRC / 'work' / 'playbook' / 'app-furnace-draft@2x.png', 780, 88),
    'playbook/app-home-events-only': (SRC / 'work' / 'playbook' / 'app-home-events-only@2x.png', 780, 88),
    'playbook/app-showcase-empty': (SRC / 'work' / 'playbook' / 'app-showcase-empty@2x.png', 780, 88),
    'playbook/app-showcase-pick': (SRC / 'work' / 'playbook' / 'app-showcase-pick@2x.png', 780, 88),
    'playbook/app-showcase-filled': (SRC / 'work' / 'playbook' / 'app-showcase-filled@2x.png', 780, 88),
    'playbook/app-showcase-visitor': (SRC / 'work' / 'playbook' / 'app-showcase-visitor@2x.png', 780, 88),
    'playbook/app-market-home': (SRC / 'work' / 'playbook' / 'app-market-home.png', 390, 88),            # 交易和以物换物八张是 1 倍图，2 倍图以后再换
    'playbook/app-market-listings': (SRC / 'work' / 'playbook' / 'app-market-listings.png', 390, 88),
    'playbook/app-market-trend': (SRC / 'work' / 'playbook' / 'app-market-trend.png', 390, 88),
    'playbook/app-market-buy-confirm': (SRC / 'work' / 'playbook' / 'app-market-buy-confirm.png', 390, 88),
    'playbook/app-barter-market': (SRC / 'work' / 'playbook' / 'app-barter-market.png', 390, 88),
    'playbook/app-barter-request': (SRC / 'work' / 'playbook' / 'app-barter-request.png', 390, 88),
    'playbook/app-barter-consume': (SRC / 'work' / 'playbook' / 'app-barter-consume.png', 390, 88),
    'playbook/app-barter-received': (SRC / 'work' / 'playbook' / 'app-barter-received.png', 390, 88),
    # 2026-11-17（卡 20261115-031、20261117-011）：新 09 节「二创与联名 / Remix」五张 Studio 定稿，2880 宽的 2 倍图，
    # 设置照 playbook/studio-editor（最大宽 2400，质量 84），只缩放压缩，不裁切。来源见 docs/sources.md
    'playbook/studio-remix-fan-challenges': (SRC / 'work' / 'playbook' / 'studio-remix-fan-challenges@2x.png', 2400, 84),
    'playbook/studio-remix-new-challenge': (SRC / 'work' / 'playbook' / 'studio-remix-new-challenge@2x.png', 2400, 84),
    'playbook/studio-remix-challenge-page': (SRC / 'work' / 'playbook' / 'studio-remix-challenge-page@2x.png', 2400, 84),
    'playbook/studio-remix-submission-detail': (SRC / 'work' / 'playbook' / 'studio-remix-submission-detail@2x.png', 2400, 84),
    'playbook/studio-remix-creator-collab': (SRC / 'work' / 'playbook' / 'studio-remix-creator-collab@2x.png', 2400, 84),
    # 2026-11-26（理解成本优化第 2 批第 8 条）：页面上用 1200 宽（正文栏最宽 936，够 1.3 倍屏），点放大才换上面 2400 宽的
    **{f'playbook/studio-remix-{n}-1200': (SRC / 'work' / 'playbook' / f'studio-remix-{n}@2x.png', 1200, 82)
       for n in ('fan-challenges', 'new-challenge', 'challenge-page', 'submission-detail', 'creator-collab')},
    # 2026-11-27（卡 20261127-003 方案 A，新 04「转折」）：App 活动详情第 3 屏（第 2 段上锁）和 Studio 任务画布，
    # 2026-11-27 从 Figma 按 2 倍导出（3IhJOmCVR6WC8mJYbbYLA7 704:62283 裁第 3 屏；XDyOn5545LrSOsCwqUcED7 5562:30168），见 docs/sources.md
    'playbook/app-wire-mission-locked': (SRC / 'work' / 'playbook' / 'app-wire-mission-locked@2x.png', 780, 88),
    # 2026-11-27 第 2 版（卡 20261127-004 打回）：同一次导出里的第 2 屏（第 1 段进行中），和第 3 屏并排
    'playbook/app-wire-mission-s1': (SRC / 'work' / 'playbook' / 'app-wire-mission-s1@2x.png', 780, 88),
    'playbook/studio-mission-nexus': (SRC / 'work' / 'playbook' / 'studio-mission-nexus@2x.png', 1600, 84),
    # 2026-11-27（卡 20261127-006 选 A）：05 Studio 第一个 Tab「活动页」。Figma XDyOn5545LrSOsCwqUcED7 按 2 倍导出：
    # 活动页 5685:4981、物品详情 5101:40697（只缩放压缩）；图标表和两块任务卡由 tools/extract_campaign_parts.py 从导出里切，见 docs/sources.md
    'playbook/campaign-page': (SRC / 'work' / 'playbook' / 'campaign' / 'figma' / 'campaign-5685-4981@2x.png', 2400, 84),
    'playbook/campaign-item': (SRC / 'work' / 'playbook' / 'campaign' / 'figma' / 'item-detail-5101-40697@2x.png', 2400, 84),
    'playbook/campaign-icons': (SRC / 'work' / 'playbook' / 'campaign' / 'icons.png', 1536, 86),   # 8×5 格，每格 192（64 的 3 倍），透明底
    'playbook/campaign-mission-card': (SRC / 'work' / 'playbook' / 'campaign' / 'mission-card.png', 494, 86),
    'playbook/campaign-mission-create': (SRC / 'work' / 'playbook' / 'campaign' / 'mission-create.png', 498, 86),
    # 2026-11-26（第 2 批第 3 条）：「更多系统模块」三行折叠左边的关键屏缩略图，显示 72×96，导 2 倍；裁切见 CROP
    'playbook/thumb-context': (SRC / 'work' / 'playbook' / 'ui-search-global@2x.png', 144, 84),
    'playbook/thumb-showcase': (SRC / 'work' / 'playbook' / 'ui-profile-filled@2x.png', 144, 84),
    'playbook/thumb-trading': (SRC / 'work' / 'playbook' / 'ui-barter-1to1@2x.png', 144, 84),
    'playbook/app-missions': (V2 / 'app-missions.png', 390, 88),
    'playbook/app-owned': (V2 / 'app-owned.png', 390, 88),
    'playbook/app-unowned': (V2 / 'app-unowned.png', 390, 88),
    'playbook/app-search': (V2 / 'app-search.png', 390, 88),
    'playbook/app-search-creators': (V2 / 'app-search-creators.png', 390, 88),
    'playbook/cauldron-list': (V2 / 'cauldron-list.png', 390, 88),
    'playbook/early-ui': (V2 / 'pb-initial.png', 390, 88),
    'playbook/team-home': (V2 / 'pb-finished-home.png', 390, 86),
    'playbook/team-inventory': (V2 / 'pb-finished-inventory.png', 390, 86),
    'playbook/team-search': (V2 / 'pb-finished-search.png', 390, 86),
    'playbook/team-profile': (V2 / 'pb-finished-profile.png', 390, 86),
    'playbook/team-mission': (V2 / 'pb-finished-mission.png', 390, 86),
    # Industrial Securities SMT — 2022–23
    'smt/overview': (EXP / 'smt-overview.png', 1920, 86),
    'smt/states': (EXP / 'smt-states.png', 1944, 88),
    'smt/trade-components': (EXP / 'smt-trade-components.png', 1797, 86),
    'smt/buy': (V2 / 'smt-buy.png', 153, 92),
    'smt/sell': (V2 / 'smt-sell.png', 263, 92),
    # 2026-11-16：夜间版 Figma 原稿导出的 8 张（1 倍，最大宽 = 原图宽，不放大）。整页 5 张用的是打过码的版本（文件名带 -masked），见 docs/sources.md
    'smt/credit-order-panel': (SRC / 'work' / 'smt' / 'night-credit-order-panel-683-24828.png', 1840, 88),
    # 2026-11-30 整站减负第 3 批：13 态和 8 态各截三块典型状态，原尺寸
    'smt/order-collateral': (SRC / 'work' / 'smt' / 'night-credit-order-panel-683-24828.png', 1840, 90),
    'smt/order-sell-repay': (SRC / 'work' / 'smt' / 'night-credit-order-panel-683-24828.png', 1840, 90),
    'smt/order-buy-return': (SRC / 'work' / 'smt' / 'night-credit-order-panel-683-24828.png', 1840, 90),
    'smt/level-5v': (SRC / 'work' / 'smt' / 'night-level-variants-517-54278.png', 1510, 90),
    'smt/level-5h': (SRC / 'work' / 'smt' / 'night-level-variants-517-54278.png', 1510, 90),
    'smt/level-10v': (SRC / 'work' / 'smt' / 'night-level-variants-517-54278.png', 1510, 90),
    'smt/level-variants': (SRC / 'work' / 'smt' / 'night-level-variants-517-54278.png', 1510, 88),
    'smt/market-components': (SRC / 'work' / 'smt' / 'night-market-components-2492-69029.png', 3309, 86),   # 整张，不裁
    'smt/screen-asset-home': (SRC / 'work' / 'smt' / 'night-asset-home-0-1110-masked.png', 1920, 88),
    'smt/screen-main-menu': (SRC / 'work' / 'smt' / 'night-asset-home-menu-213-5799-masked.png', 1920, 88),
    'smt/screen-quick-order': (SRC / 'work' / 'smt' / 'night-quick-order-656-24252-masked.png', 1920, 88),
    'smt/screen-basket-order': (SRC / 'work' / 'smt' / 'night-basket-order-1759-63399-masked.png', 1920, 88),
    'smt/screen-grid-strategy': (SRC / 'work' / 'smt' / 'night-grid-strategy-1727-54810-masked.png', 1920, 88),
    # 2026-11-17（卡 20261117-013）：06 节「适老化方案」，大通证券关怀版 12 张手机界面。2 倍图，取自 04-shared/大通适老化-裁图-2026-11-17/打码/，
    # 最大宽 = 原图宽（首页 600，其余 750），不放大。来源见 docs/sources.md
    'smt/daton-home-care': (SRC / 'work' / 'smt' / 'daton-home-care.png', 600, 88),
    'smt/daton-home-standard': (SRC / 'work' / 'smt' / 'daton-home-standard.png', 600, 88),
    'smt/daton-buy-care': (SRC / 'work' / 'smt' / 'daton-buy-care.png', 750, 88),
    'smt/daton-buy-standard': (SRC / 'work' / 'smt' / 'daton-buy-standard.png', 750, 88),
    'smt/daton-order-limit': (SRC / 'work' / 'smt' / 'daton-order-limit.png', 750, 88),
    'smt/daton-order-market': (SRC / 'work' / 'smt' / 'daton-order-market.png', 750, 88),
    'smt/daton-order-star-market': (SRC / 'work' / 'smt' / 'daton-order-star-market.png', 750, 88),
    'smt/daton-holdings-care': (SRC / 'work' / 'smt' / 'daton-holdings-care.png', 750, 88),
    'smt/daton-holdings-care-sheet': (SRC / 'work' / 'smt' / 'daton-holdings-care-sheet.png', 750, 88),
    'smt/daton-holdings-standard': (SRC / 'work' / 'smt' / 'daton-holdings-standard.png', 750, 88),
    'smt/daton-repay-care': (SRC / 'work' / 'smt' / 'daton-repay-care.png', 750, 88),
    'smt/daton-repay-standard': (SRC / 'work' / 'smt' / 'daton-repay-standard.png', 750, 88),
    # 2026-11-18（卡 20261118-025、20261118-028）：01 节旧版整屏 1 张、新 06 节「改版前后」4 张。取自 04-shared/SMT-改版前后-裁图-2026-11-18/打码/，
    # 最大宽 = 原图宽，不放大、不改色。06 节「快速交易 · 改版后」复用上面的 smt/screen-quick-order，不另导。来源见 docs/sources.md
    'smt/old-client': (SRC / 'work' / 'smt' / 'old-client-masked.png', 1922, 88),
    'smt/layout-flow': (SRC / 'work' / 'smt' / 'layout-flow.png', 1414, 88),
    'smt/order-panel-before': (SRC / 'work' / 'smt' / 'order-panel-before-masked.png', 518, 90),
    'smt/order-panel-after': (SRC / 'work' / 'smt' / 'order-panel-after.png', 608, 90),
    'smt/quick-trade-before': (SRC / 'work' / 'smt' / 'quick-trade-before.png', 2560, 88),
    # The Commons Fridge — 2026
    'fridge/photo-fridge': (EXP / 'fridge-p1-0.jpg', 2000, 78),
    'fridge/photo-touch': (EXP / 'fridge-p18-1.jpg', 1400, 78),
    'fridge/research': (V2 / 'cf-research.png', 2280, 84),
    # 2026-11-24 页面不再引用，停止导出：'fridge/cf-home': (V2 / 'cf-home.png', 480, 88),
    # 2026-11-24 页面不再引用，停止导出：'fridge/cf-add': (V2 / 'cf-add.png', 480, 88),
    # 2026-11-24 页面不再引用，停止导出：'fridge/cf-house': (V2 / 'cf-house-clean.png', 480, 86),
    # 2026-11-24 页面不再引用，停止导出：'fridge/cf-found': (V2 / 'cf-found-clean.png', 480, 88),
    # 2026-11-24 页面不再引用，停止导出：'fridge/cf-shop': (V2 / 'cf-shop.png', 480, 88),
    'fridge/penguin-duo': (V2 / 'penguin-duo.png', 1200, 86),
    'fridge/penguin-add': (V2 / 'penguin-add.png', 240, 92),
    'fridge/penguin-manage': (V2 / 'penguin-manage.png', 240, 92),
    'fridge/penguin-received': (V2 / 'penguin-received.png', 240, 92),
    'fridge/penguin-found': (V2 / 'penguin-found.png', 240, 92),
    'fridge/penguin-motion': (V2 / 'penguin-motion.png', 985, 88),
    # 2026-11-15：最终提交稿（23 页横版 PDF）里的八页，裁掉页脚和四周空白，见 docs/sources.md
    'fridge/sub-chain': (SRC / 'work' / 'fridge' / 'sub-L02-chain.png', 2000, 86),
    'fridge/sub-personas': (SRC / 'work' / 'fridge' / 'sub-L04-personas.png', 2000, 86),
    'fridge/sub-curves': (SRC / 'work' / 'fridge' / 'sub-L08-curves.png', 2000, 86),
    'fridge/sub-failures': (SRC / 'work' / 'fridge' / 'sub-L09-failures.png', 2000, 86),
    'fridge/sub-failure-to-feature': (SRC / 'work' / 'fridge' / 'sub-L10-failure-to-feature.png', 2000, 86),
    'fridge/sub-refusals': (SRC / 'work' / 'fridge' / 'sub-L15-refusals.png', 2000, 86),
    'fridge/sub-rounds': (SRC / 'work' / 'fridge' / 'sub-L16-rounds.png', 2000, 86),
    'fridge/sub-test-not-run': (SRC / 'work' / 'fridge' / 'sub-L19-test-not-run.png', 2000, 86),
    # 2026-11-30 整站减负第 3 批（第 2 版，卡 20261201-008 批注）：英文论文页里的人像、曲线、三轮企鹅各截一块。
    # CROP 是裁切框（只取格子里面，不带原稿的米底、描边、色条）；曲线和第三轮的米底由 WHITEN 换成白，线条、人物不动
    **{f'fridge/persona-{k}': (SRC / 'work' / 'fridge' / 'sub-L04-personas.png', 460, 90) for k in 'abcd'},
    'fridge/cut-curves': (SRC / 'work' / 'fridge' / 'sub-L08-curves.png', 2000, 90),
    **{f'fridge/round-{k}': (SRC / 'work' / 'fridge' / 'sub-L16-rounds.png', 620, 90) for k in ('3', '4a', '4b')},
    'fridge/cut-owner': (SRC / 'work' / 'fridge' / '3d-other-on-my-shelf.png', 780, 90),   # 06 节：3D 小样里两张物品卡，只截卡片
    'fridge/cut-unknown': (SRC / 'work' / 'fridge' / '3d-unknown.png', 780, 90),
    # 2026-11-24（交接单 6h）：02、04 节换成 3D 小样的画面，替掉上面 cf-home / cf-add / cf-house / cf-found 在正文里的位置。
    # 在打包进站的小样（dist/demo/commons-fridge-3d/）里用真实点击走到，390×844、2 倍截图；3d-home 也当 07 节原型载入前的封面。见 docs/sources.md
    'fridge/3d-home': (SRC / 'work' / 'fridge' / '3d-home.png', 480, 86),
    'fridge/3d-add-plan': (SRC / 'work' / 'fridge' / '3d-add-plan.png', 480, 88),
    'fridge/3d-other-on-my-shelf': (SRC / 'work' / 'fridge' / '3d-other-on-my-shelf.png', 480, 86),
    'fridge/3d-unknown': (SRC / 'work' / 'fridge' / '3d-unknown.png', 480, 86),
    # Agent Matrix — 2026。2026-11-17：四张图，中英文各一张（05-agent-matrix/portfolio/figures/，1800 宽，由 figures/src/build.mjs 生成；
    # 本人在卡 20261115-001 第 3 版通过）。只压缩成 WebP，不缩放不裁切，见 docs/sources.md
    'agent-matrix/fig-agents-zh': (SRC / 'work' / 'agent-matrix' / 'fig-agents-zh.png', 1800, 88),
    'agent-matrix/fig-agents-en': (SRC / 'work' / 'agent-matrix' / 'fig-agents-en.png', 1800, 88),
    'agent-matrix/fig-sequence-zh': (SRC / 'work' / 'agent-matrix' / 'fig-sequence-zh.png', 1800, 88),
    'agent-matrix/fig-sequence-en': (SRC / 'work' / 'agent-matrix' / 'fig-sequence-en.png', 1800, 88),
    'agent-matrix/fig-who-waits-zh': (SRC / 'work' / 'agent-matrix' / 'fig-who-waits-zh.png', 1800, 88),
    'agent-matrix/fig-who-waits-en': (SRC / 'work' / 'agent-matrix' / 'fig-who-waits-en.png', 1800, 88),
    'agent-matrix/fig-trust-zh': (SRC / 'work' / 'agent-matrix' / 'fig-trust-zh.png', 1800, 88),
    'agent-matrix/fig-trust-en': (SRC / 'work' / 'agent-matrix' / 'fig-trust-en.png', 1800, 88),
    # 2026-11-25（卡 20261125-007 第 4 版选 A）：首页和案例页封面。Codex 生成的底图 + 审核中心示例页（按封面上的大小直接渲染）+ 四个名字标签，
    # 合成页在 05-agent-matrix/portfolio/figures/gen/compose-小样v4.html；2400 宽原图，不缩放
    'agent-matrix/cover-robots': (SRC / 'work' / 'agent-matrix' / 'cover-robots.png', 2400, 86),
    # 2026-11-30（卡 20261130-007 选 A）：三张封面换成 Figma 稿整张导出（文件 uxgTEGzAj6ERQgUn0Pthok「02 封面稿」页的「导出用」副本，
    # 1600×1050 的稿等比放大 1.5 倍导出，2400×1575，不再缩）。图上的小标是画在图里的，所以中英各一张。每张里用了哪些原图见 docs/sources.md。
    # 上面的 cover-robots 和 gen/cf-door、gen/qj-map、gen/qj-bike-chest 这次起页面不再直接用，文件留着没删。
    'agent-matrix/cover-flow-zh': (SRC / 'work' / 'agent-matrix' / 'cover-flow-zh.png', 2400, 86),
    'agent-matrix/cover-flow-en': (SRC / 'work' / 'agent-matrix' / 'cover-flow-en.png', 2400, 86),
    'fridge/cover-kitchen-zh': (SRC / 'work' / 'fridge' / 'cover-kitchen-zh.png', 2400, 86),
    'fridge/cover-kitchen-en': (SRC / 'work' / 'fridge' / 'cover-kitchen-en.png', 2400, 86),
    'qingju/cover-grid-zh': (SRC / 'work' / 'qingju' / 'cover-grid-zh.png', 2400, 86),
    'qingju/cover-grid-en': (SRC / 'work' / 'qingju' / 'cover-grid-en.png', 2400, 86),
    # 2026-11-21（交接单第 9 节）：审核中心小原型的截图，1440 宽 2 倍图。03 节一张整卡、07 节原型载入前的封面
    'agent-matrix/review-card': (SRC / 'work' / 'agent-matrix' / 'review-card.png', 2880, 86),
    'agent-matrix/review-demo-poster': (SRC / 'work' / 'agent-matrix' / 'review-demo-poster.png', 2000, 86),
    # 2026-11-28（卡 20261128-003 选 A）：07 节原型封面在窄框里换成「点开后真看到的第一屏」。在真页面上点运行、按框截的：
    # 手机 375×812 3 倍（框 287×650，审核中心手机版）；平板 768×1024 2 倍（框 625×720，电脑版按 1100 宽缩进框里）。原图宽，不缩放
    'agent-matrix/review-demo-poster-phone': (SRC / 'work' / 'agent-matrix' / 'review-demo-poster-phone.png', 861, 86),
    'agent-matrix/review-demo-poster-tablet': (SRC / 'work' / 'agent-matrix' / 'review-demo-poster-tablet.png', 1250, 86),
    # 2026-11-23（交接单第 10 节）：07 节撤回 8 秒，三条裁图，1 倍图，最大宽 = 原图宽
    'agent-matrix/undo-before': (SRC / 'work' / 'agent-matrix' / 'undo-before.png', 1192, 90),
    'agent-matrix/undo-after': (SRC / 'work' / 'agent-matrix' / 'undo-after.png', 1192, 90),
    'agent-matrix/undo-restored': (SRC / 'work' / 'agent-matrix' / 'undo-restored.png', 1032, 90),
    # 2026-11-24（交接单第 11 节，卡 20261124-005 选 A）：02 节飞书多维表两张截图，1 倍图，最大宽 = 原图宽。
    # 甘特只留前 13 行：原图 05-agent-matrix/portfolio/figures/raw/feishu-gantt.png 裁 (0, 0, 1418, 476) 另存为 feishu-gantt-top13.png；看板原样
    'agent-matrix/feishu-gantt-top13': (SRC / 'work' / 'agent-matrix' / 'feishu-gantt-top13.png', 1418, 90),
    'agent-matrix/feishu-kanban': (SRC / 'work' / 'agent-matrix' / 'feishu-kanban.png', 667, 90),
    # 2026-11-25 重讲（交接单第 14 节，卡 20261125-001）：02 节每天的卡数（figures/src/build.mjs 新出，1800 宽）；
    # 03 节四组前后对照，最大宽 = 原图宽，不放大。每张从哪来见 docs/sources.md「2026-11-25：Agent Matrix 重讲（5 节）」
    'agent-matrix/fig-daily-cards-zh': (SRC / 'work' / 'agent-matrix' / 'fig-daily-cards-zh.png', 1800, 88),
    'agent-matrix/fig-daily-cards-en': (SRC / 'work' / 'agent-matrix' / 'fig-daily-cards-en.png', 1800, 88),
    # 2026-12-10（按三版重排，预览分支）：游戏《仙境的明天》界面效果图，原图 ~/其他任务/仙境的明天/art/ui/screens/13-配方书.png（1280×720），场景 AI 生成、界面在 Figma 里叠上去
    'agent-matrix/game-recipe-book': (SRC / 'work' / 'agent-matrix' / 'game-recipe-book.png', 1280, 86),
    'agent-matrix/ba-playbook-before': (SRC / 'work' / 'agent-matrix' / 'ba-playbook-before.png', 906, 88),
    'agent-matrix/ba-playbook-after': (SRC / 'work' / 'agent-matrix' / 'ba-playbook-after.png', 920, 88),
    'agent-matrix/ba-covers-before': (SRC / 'work' / 'agent-matrix' / 'ba-covers-before.png', 3192, 86),
    'agent-matrix/ba-covers-after': (SRC / 'work' / 'agent-matrix' / 'ba-covers-after.png', 3192, 86),
    'agent-matrix/ba-smt-before': (SRC / 'work' / 'agent-matrix' / 'ba-smt-before.png', 2880, 86),
    'agent-matrix/ba-smt-after': (SRC / 'work' / 'agent-matrix' / 'ba-smt-after.png', 2880, 86),
    'agent-matrix/ba-fridge-before': (SRC / 'work' / 'agent-matrix' / 'ba-fridge-before.png', 963, 88),
    'agent-matrix/ba-fridge-after': (SRC / 'work' / 'agent-matrix' / 'ba-fridge-after.png', 984, 88),
    # 2026-11-25 第二轮：03 节英文页配英文截图
    'agent-matrix/ba-playbook-before-en': (SRC / 'work' / 'agent-matrix' / 'ba-playbook-before-en.png', 906, 88),
    'agent-matrix/ba-playbook-after-en': (SRC / 'work' / 'agent-matrix' / 'ba-playbook-after-en.png', 920, 88),
    'agent-matrix/ba-covers-before-en': (SRC / 'work' / 'agent-matrix' / 'ba-covers-before-en.png', 3192, 86),
    'agent-matrix/ba-covers-after-en': (SRC / 'work' / 'agent-matrix' / 'ba-covers-after-en.png', 3192, 86),
    'agent-matrix/ba-smt-before-en': (SRC / 'work' / 'agent-matrix' / 'ba-smt-before-en.png', 2880, 86),
    'agent-matrix/ba-smt-after-en': (SRC / 'work' / 'agent-matrix' / 'ba-smt-after-en.png', 2880, 86),
    'agent-matrix/ba-fridge-before-en': (SRC / 'work' / 'agent-matrix' / 'ba-fridge-before-en.png', 963, 88),
    'agent-matrix/ba-fridge-after-en': (SRC / 'work' / 'agent-matrix' / 'ba-fridge-after-en.png', 984, 88),
    # 2026-11-28 做法单 03节拆短：前后对比框用 2 倍栏宽的一份（栏宽约 950）；折叠行的横向小图 176×110，2 倍导，从「改之后」左上角裁（CROP）
    'agent-matrix/ba-covers-before-w': (SRC / 'work' / 'agent-matrix' / 'ba-covers-before.png', 1904, 86),
    'agent-matrix/ba-covers-after-w': (SRC / 'work' / 'agent-matrix' / 'ba-covers-after.png', 1904, 86),
    'agent-matrix/ba-covers-before-en-w': (SRC / 'work' / 'agent-matrix' / 'ba-covers-before-en.png', 1904, 86),
    'agent-matrix/ba-covers-after-en-w': (SRC / 'work' / 'agent-matrix' / 'ba-covers-after-en.png', 1904, 86),
    'agent-matrix/thumb-ba-playbook': (SRC / 'work' / 'agent-matrix' / 'ba-playbook-after.png', 352, 86),
    'agent-matrix/thumb-ba-playbook-en': (SRC / 'work' / 'agent-matrix' / 'ba-playbook-after-en.png', 352, 86),
    'agent-matrix/thumb-ba-smt': (SRC / 'work' / 'agent-matrix' / 'ba-smt-after.png', 352, 86),
    'agent-matrix/thumb-ba-smt-en': (SRC / 'work' / 'agent-matrix' / 'ba-smt-after-en.png', 352, 86),
    'agent-matrix/thumb-ba-fridge': (SRC / 'work' / 'agent-matrix' / 'ba-fridge-after.png', 352, 86),
    'agent-matrix/thumb-ba-fridge-en': (SRC / 'work' / 'agent-matrix' / 'ba-fridge-after-en.png', 352, 86),
    'agent-matrix/thumb-feishu-kanban': (SRC / 'work' / 'agent-matrix' / 'feishu-kanban.png', 352, 88),
    # 「一张卡走一圈」和 04 节三行用的五张审核中心截图，都是示例数据（小店官网、海边小店、旧画册），原图是 1440×900 的 1 倍截图，
    # 只裁掉侧边栏、留要看的那一块，不缩放。来源见 docs/sources.md。lines 原定的「新-1440-浅色」是真卡，换成「谁在干」示例数据里的分线时间表
    'agent-matrix/rc-first': (SRC / 'work' / 'agent-matrix' / 'rc-first-src.png', 1054, 88),
    'agent-matrix/rc-lines': (SRC / 'work' / 'agent-matrix' / 'rc-lines-src.png', 1054, 88),
    'agent-matrix/rc-who': (SRC / 'work' / 'agent-matrix' / 'rc-who-src.png', 1054, 88),
    'agent-matrix/rc-proj': (SRC / 'work' / 'agent-matrix' / 'rc-proj-src.png', 1054, 88),
    'agent-matrix/rc-model': (SRC / 'work' / 'agent-matrix' / 'rc-model-src.png', 1054, 88),
    'agent-matrix/thumb-rc-first': (SRC / 'work' / 'agent-matrix' / 'rc-first-src.png', 352, 88),
    'agent-matrix/thumb-rc-lines': (SRC / 'work' / 'agent-matrix' / 'rc-lines-src.png', 352, 88),
    'agent-matrix/thumb-rc-who': (SRC / 'work' / 'agent-matrix' / 'rc-who-src.png', 352, 88),
}

# 动图（2026-11-23，冰箱 07「3D 小样」，交接单 6f ②、6g）：小样录屏 GIF → 动态 WebP（有损），不缩放。
# name -> (源 GIF, 质量, 每几帧留一帧)。抽帧时被跳过的帧时长加到留下的那一帧上，总时长和播放速度不变
ANIMS = {
    'fridge/3d-open-door': (SRC / 'work' / 'fridge' / '3d-open-door.gif', 70, 1),
    'fridge/3d-drag-shelf': (SRC / 'work' / 'fridge' / '3d-drag-shelf.webp', 70, 1),   # 2026-12-02 重录，源是无损动态 WebP
    'fridge/3d-magnet-drag-turn': (SRC / 'work' / 'fridge' / '3d-magnet-drag-turn.gif', 70, 1),
    'fridge/3d-weekly-pass': (SRC / 'work' / 'fridge' / '3d-weekly-pass.gif', 70, 1),
    'fridge/3d-penguin-cheer': (SRC / 'work' / 'fridge' / '3d-penguin-cheer.gif', 70, 1),
}
# 2026-12-10：首屏新形象的深度图（灰度）和光照用的法线图（RGB），给 dist/avatar3d.js 当贴图。数值就是数据，只能无损：
# 导成无损 WebP，不缩放、不改色。源图由 claudestudy/evidence/2026-12-10-作品集-新形象视差小样 那套 depth.py 生成，和 tobie/bust 同一个画框。
MAPS = {
    'tobie/bust-depth': SRC / 'home3d' / 'bust-25d-depth.png',
    'tobie/bust-normal': SRC / 'home3d' / 'bust-25d-normal.png',
}


def export_map(name, src):
    im = Image.open(src)
    im = im.convert('L') if im.mode in ('L', 'I', 'I;16') else im.convert('RGB')
    dest = OUT / f'{name}.webp'
    dest.parent.mkdir(parents=True, exist_ok=True)
    im.save(dest, 'WEBP', lossless=True, quality=100, method=6, exact=True)
    return im.width, im.height


# 待机两张（idle-doze、idle-nod）没用：画面是裁出来的，边上露着半截标签和半截气泡（docs/sources.md）
for n in range(5):
    JOBS[f'fridge/submission-{n}'] = (EXP / f'fridge-p22-{n}.jpg', 800, 82)
# 2026-11-18：PlayBook 11 节起草助手的 17 张物品图（交接单第 4 节 ⑥；02-playbook/portfolio/figures/items/，512×512 透明底，Codex 生成）。
# 文件名 = 草案 id + 物品 id（两个草案都有 sticker、badge）。宽 192（页面上显示 32–72 像素），保留透明，见 docs/sources.md
DRAFTER_ITEMS = {
    'halloween': ('candy', 'sticker', 'jack', 'hat', 'badge'),
    'move': ('box', 'sticker', 'key', 'stub', 'plate', 'badge'),
    'newsong': ('note', 'card', 'headphones', 'record', 'signed', 'gold'),
}
for draft, item_ids in DRAFTER_ITEMS.items():
    for item in item_ids:
        JOBS[f'playbook/drafter-items/{draft}-{item}'] = (SRC / 'work' / 'playbook' / 'drafter-items' / f'{draft}-{item}.png', 192, 88)
# 2026-11-25 交接单 ⑬：起草助手三张封面（Codex 生成，原图 1672×941 在 02-playbook/portfolio/figures/起草助手-封面/），只缩放压缩
for cover in ('lumi-halloween', 'ache-moving', 'miyin-new-song'):
    JOBS[f'playbook/drafter-covers/{cover}'] = (SRC / 'work' / 'playbook' / 'drafter-covers' / f'{cover}.png', 1000, 82)
for r in range(3):
    for c in range(7):
        JOBS[f'qingju/lofi-r{r}c{c}'] = (SRC / 'work' / 'qingju-screens' / f'r{r}c{c}.png', 400, 88)


# name -> (left, top, right, bottom) in source pixels. For Figma exports that were not clipped to
# their frame: the export keeps a grey margin and lets overflowing layers hang outside the frame.
CROP = {
    'playbook/studio-campaign': (20, 20, 1460, 830),   # the 1440×810 Studio frame (2026-11-16)
    'qingju/hifi-phone-map': (33, 47, 433, 912),          # the front phone on the map crop (2026-11-17)
    'qingju/hifi-phone-food': (433, 101, 750, 857),       # what shows of the phone behind it: its left edge is hidden in the original
    'qingju/hifi-phone-discussion': (9, 42, 409, 905),    # the discussion phone on the route crop
    # 2026-11-23：录屏右边是米色画布上的演示按钮（快进到周日、重放）和鼠标圈；140 帧逐帧看过，结算卡和企鹅都在手机框里（框右边到 x=217），裁到框
    'fridge/3d-weekly-pass': (0, 0, 221, 449),
    # 2026-11-26：三张缩略图都裁成 3:4，取每屏最能认出来的上半截
    'playbook/thumb-context': (0, 0, 780, 1040),           # 搜索框、分类、第一条结果（2026-12-02 换成点开后那套界面）
    'playbook/thumb-showcase': (0, 90, 780, 1130),         # 头像到摆满物品的展示架、页签
    'playbook/thumb-trading': (0, 340, 780, 1380),         # 发起交换：会失去的一栏和会得到的一栏
    # 2026-11-28：Agent Matrix 折叠行横向小图（16:10），从「改之后」左上角裁
    'agent-matrix/thumb-ba-playbook': (0, 0, 600, 375),
    'agent-matrix/thumb-ba-playbook-en': (0, 0, 600, 375),
    'agent-matrix/thumb-ba-smt': (0, 0, 1280, 800),
    'agent-matrix/thumb-ba-smt-en': (0, 0, 1280, 800),
    'agent-matrix/thumb-ba-fridge': (0, 0, 640, 400),
    'agent-matrix/thumb-ba-fridge-en': (0, 0, 640, 400),
    'agent-matrix/thumb-feishu-kanban': (0, 0, 560, 350),
    # 五张审核中心截图：去掉侧边栏（x<318），只留要看的那块
    'agent-matrix/rc-first': (318, 12, 1372, 332),         # 卡头和「Gemini 初审 有问题」那一块
    'agent-matrix/rc-lines': (318, 284, 1372, 806),        # 「离开业还差 2 条线」：挡着 / 不挡两组
    'agent-matrix/rc-who': (318, 178, 1372, 386),          # 会话列表后三行（第一行「额度用完」是测试时造的状态，不放）
    'agent-matrix/rc-proj': (318, 20, 1372, 470),          # 项目管理：现在 / 搁置 / 归档
    'agent-matrix/rc-model': (318, 20, 1372, 660),         # 项目管理里的「模型」：Gemini、Codex 各选一个
    'agent-matrix/thumb-rc-first': (318, 12, 830, 332),
    'agent-matrix/thumb-rc-lines': (318, 284, 1150, 804),
    'agent-matrix/thumb-rc-who': (318, 178, 651, 386),
    # 2026-11-30 整站减负第 3 批
    **{f'fridge/persona-{k}': (x, 250, x + 440, 694) for k, x in zip('abcd', (58, 546, 1035, 1524))},   # 四张人像，格子里面
    'fridge/cut-curves': (150, 240, 1965, 880),        # 曲线和两条轴，四周的白边在 WHITEN 里补
    'fridge/round-3': (56, 258, 650, 652), 'fridge/round-4a': (714, 258, 1308, 652), 'fridge/round-4b': (1374, 261, 1964, 649),
    'fridge/cut-owner': (0, 1212, 780, 1688),          # 底部物品卡
    'fridge/cut-unknown': (0, 1112, 780, 1688),
    'smt/order-collateral': (20, 20, 364, 505),
    'smt/order-sell-repay': (384, 526, 728, 1012),
    'smt/order-buy-return': (748, 1032, 1092, 1518),
    'smt/level-5v': (20, 20, 376, 389),
    'smt/level-5h': (391, 20, 747, 276),
    'smt/level-10v': (762, 20, 1022, 485),
}


def whiten_chart(im):
    """米底的图表换成白底：离底色越近补得越多，线条本身的颜色不动；四周补白边，放大按钮不压图里的字。"""
    bg = im.getpixel((3, im.height // 2))
    out = []
    for px in im.getdata():
        k = max(0, 1 - sum(abs(c - b) for c, b in zip(px, bg)) / 120)
        out.append(tuple(min(255, round(c + (255 - b) * k)) for c, b in zip(px, bg)))
    im.putdata(out)
    page = Image.new('RGB', (im.width + 120, im.height + 260), (255, 255, 255))
    page.paste(im, (60, 80))
    return page


def whiten_edge(im):
    """从四边往里把和底色一样的地方换成白（只换连到边上的底色，脸上的米色不动）。"""
    for x in range(0, im.width, 4):
        for y in (0, im.height - 1):
            if sum(im.getpixel((x, y))) < 765:
                ImageDraw.floodfill(im, (x, y), (255, 255, 255), thresh=30)
    page = Image.new('RGB', (594, 394), (255, 255, 255))      # 和另外两轮一样大，三张卡的字对齐
    page.paste(im, ((594 - im.width) // 2, (394 - im.height) // 2))
    return page


WHITEN = {'fridge/cut-curves': whiten_chart, 'fridge/round-4b': whiten_edge}


def export(name, src, max_w, quality):
    im = Image.open(src)
    if name in CROP:
        im = im.crop(CROP[name])
    im = WHITEN[name](im.convert('RGB')) if name in WHITEN else im.convert('RGBA') if im.mode in ('RGBA', 'LA', 'P') else im.convert('RGB')
    if im.width > max_w:
        im = im.resize((max_w, round(im.height * max_w / im.width)), Image.LANCZOS)
    dest = OUT / f'{name}.webp'
    dest.parent.mkdir(parents=True, exist_ok=True)
    im.save(dest, 'WEBP', quality=quality, method=6)
    return im.width, im.height


def export_anim(name, src, quality, step):
    im = Image.open(src)
    frames, durations = [], []
    for i in range(im.n_frames):
        im.seek(i)
        im.load()          # WebP 的每帧时长要 load 以后才有
        d = im.info.get('duration', 100)
        if i % step == 0:
            fr = im.convert('RGBA')
            frames.append(fr.crop(CROP[name]) if name in CROP else fr.copy())
            durations.append(d)
        else:
            durations[-1] += d
    dest = OUT / f'{name}.webp'
    dest.parent.mkdir(parents=True, exist_ok=True)
    frames[0].save(dest, 'WEBP', save_all=True, append_images=frames[1:], duration=durations, loop=0,
                   quality=quality, method=4)   # method 6 一张要几分钟，4 体积差不多
    return frames[0].width, frames[0].height


# 2026-12-08 首页试做「3D 首屏」版（修改单第 1 轮 B1）：首页图带单独出一档小图，高 560（图带最高显示 270px 的 2 倍再留一点）。
# 名单要和 build.py 的 BAND 一致（tests/test_home3d.py 会核对）。有原图就从原图缩；工作树里没有 sources/ 时，从已经导出的 webp 再缩一档。
# 输出 dist/assets/work/band/<原名>.webp，manifest 里记成 band/<原名>。只导这一档：python3 tools/prepare_assets.py --band
BAND_H = 560
BAND_NAMES = list(dict.fromkeys(n.format(lang=lang) for lang in ('zh', 'en') for n in [
    'agent-matrix/cover-flow-{lang}', 'playbook/ui-craft-quick', 'smt/screen-asset-home', 'fridge/3d-home', 'qingju/team-route',
    'agent-matrix/review-demo-poster-phone', 'playbook/studio-campaign', 'smt/daton-holdings-standard', 'fridge/photo-fridge', 'qingju/hifi-phone-map',
    'playbook/studio-remix-fan-challenges-1200', 'qingju/team-memory-list', 'smt/screen-quick-order', 'fridge/3d-other-on-my-shelf', 'agent-matrix/review-demo-poster',
    'playbook/ui-market-search', 'qingju/team-treasure-map', 'smt/daton-order-limit', 'fridge/photo-touch', 'agent-matrix/fig-daily-cards-{lang}']))


def export_band(name, quality=80):
    exported = OUT / f'{name}.webp'
    src = JOBS[name][0] if name in JOBS and Path(JOBS[name][0]).is_file() else exported
    im = Image.open(src)
    if src != exported and name in CROP:
        im = im.crop(CROP[name])
    im = im.convert('RGBA') if im.mode in ('RGBA', 'LA', 'P') else im.convert('RGB')
    if im.height > BAND_H:
        im = im.resize((round(im.width * BAND_H / im.height), BAND_H), Image.LANCZOS)
    dest = OUT / 'band' / f'{name}.webp'
    dest.parent.mkdir(parents=True, exist_ok=True)
    im.save(dest, 'WEBP', quality=quality, method=6)
    return im.width, im.height


def face():
    im = Image.open(SRC / 'tobie-avatar.png').convert('RGB')
    w, h = im.size
    box = (int(w * .30), int(h * .12), int(w * .70), int(h * .52))
    crop = im.crop(box).resize((160, 160), Image.LANCZOS)
    dest = OUT / 'tobie' / 'face.webp'
    crop.save(dest, 'WEBP', quality=90, method=6)
    return crop.size


if __name__ == '__main__':
    import sys
    only = sys.argv[1:]          # 只重导指定的几张：python3 tools/prepare_assets.py playbook/app-home qingju/team-memory
    path = OUT / 'manifest.json'
    if only == ['--band']:
        manifest = json.loads(path.read_text(encoding='utf-8'))
        for name in BAND_NAMES:
            manifest['band/' + name] = export_band(name)
            print(f'band/{name}: {manifest["band/" + name][0]} × {manifest["band/" + name][1]}')
    elif only:
        unknown = [n for n in only if n not in JOBS and n not in ANIMS and n not in MAPS]
        if unknown:
            sys.exit(f'JOBS 里没有：{", ".join(unknown)}')
        manifest = json.loads(path.read_text(encoding='utf-8'))
        for name in only:
            if name in ANIMS:
                manifest[name] = export_anim(name, *ANIMS[name])
            elif name in MAPS:
                manifest[name] = export_map(name, MAPS[name])
            else:
                src, max_w, q = JOBS[name]
                manifest[name] = export(name, src, max_w, q)
            print(f'{name}: {manifest[name][0]} × {manifest[name][1]}')
    else:
        manifest = {}
        for name, (src, max_w, q) in JOBS.items():
            manifest[name] = export(name, src, max_w, q)
        for name, args in ANIMS.items():
            manifest[name] = export_anim(name, *args)
        for name, src in MAPS.items():
            manifest[name] = export_map(name, src)
        manifest['tobie/face'] = face()
        for name in BAND_NAMES:          # 放在原尺寸导完之后：没有原图时从刚导出的 webp 缩
            manifest['band/' + name] = export_band(name)
    path.write_text(json.dumps(manifest, indent=1, sort_keys=True), encoding='utf-8', newline='\n')
    total = sum(p.stat().st_size for p in OUT.rglob('*.webp'))
    print(f'{len(manifest)} assets, {total/1e6:.1f} MB')
