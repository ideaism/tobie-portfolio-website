"""PlayBook 章节稿。文字按（中文，英文）成对填写，图片名对应素材清单。"""

THEME = {
    'bg': '#FFFFFF', 'surface': '#FFFFFF', 'text': '#1A1A1B',
    'accent': '#C93636', 'accent-2': '#FF7A55',
}
INTRO = ('海外虚拟主播在 PlayBook 发起跨平台活动。粉丝在不同平台支持主播，获得数字纪念品。即使主播换了直播平台，这些收藏也能留下来。', '')
META = {
    'title': ('PlayBook — 虚拟主播与粉丝的跨平台社区 — Tobie', ''),
    'desc': INTRO,
}
HOME = {
    'name': 'playbook/ui-home-progress',
    'alt': ('粉丝 App 首页：直播入口、创作者进度与每日任务', ''),
}

SECTIONS = [
    {
        'id': 'overview', 'name': ('项目概述', ''), 'icon': 'home', 'draft': False,
        'blocks': [
            ('title', ('PlayBook', '')),
            ('sub', ('虚拟主播与粉丝的跨平台社区', '')),
            ('intro', INTRO),
            ('facts', [
                (('项目周期', ''), ('2023.10 – 2024.05', ''), ('其中 App 改版历时 3–4 周', '')),
                (('我负责的设计', ''), ('粉丝 App：流程、线框、交互与状态', ''),
                 ('创作者 Studio：交互、视觉、ProtoPie 演示原型', '')),
                (('交付与成果', ''), ('交付开发 · 演示原型用于融资路演', ''), None),
            ]),
            ('hero', {
                'wide': {'name': 'playbook/campaign-page', 'alt': ('Studio 活动页：任务、物品奖励与合成配方放在一起', '')},
                'phone': HOME,
                'caption': ('创作者 Studio 与粉丝 App', ''),
                'credit': ('App 视觉由团队另一位设计师完成', ''),
            }),
        ],
    },
    {
        'id': 'challenge', 'name': ('设计挑战', ''), 'icon': 'target', 'draft': True,
        'blocks': [
            ('h2', ('活动玩法多，参与怎么才能简单？', '')),
            ('p', ('主播从 Twitch 转到 YouTube，粉丝积累的等级和粉丝牌却留在了旧平台。跨平台活动能延续这段联系，也给粉丝多添了一个要打开的 App。', '')),
            ('p', ('主播希望围绕自己的角色和故事设计活动；粉丝打开手机，关心的却是刚才看直播得到了什么、还有什么能领。', '')),
            ('callout', (('设计目标', ''), ('让主播自由编排活动，让粉丝打开首页就能看见自己的进度、待领的奖励和直播入口。', ''))),
            ('phones', {'images': [
                {**HOME, 'pos': 'bottom', 'caption': ('直播入口、创作者进度与每日任务', '')},
                {'name': 'playbook/ui-profile-filled', 'alt': ('个人主页和展示柜', ''), 'caption': ('个人主页和展示柜', '')},
            ]}),
        ],
    },
    {
        'id': 'mechanism', 'name': ('用户与产品机制', ''), 'icon': 'cycle', 'draft': True,
        'blocks': [
            ('h2', ('从主播发起活动，到粉丝交换收藏', '')),
            ('p', ('PlayBook 向创作者收费。主播在 Studio 设置起止时间，把活动分成几段，指定每段的任务和奖励；粉丝在 App 里接任务，到主播的频道互动，再回来领取物品。', '')),
            ('phones', {
                'images': [
                    {'name': 'playbook/ui-missions', 'alt': ('活动列表：奖励和剩余时间', ''),
                     'title': ('参加活动', ''), 'small': ('看奖励和剩余时间', '')},
                    {'name': 'playbook/ui-inventory', 'alt': ('背包：按主播查看物品', ''),
                     'title': ('收入背包', ''), 'small': ('按主播查看物品', '')},
                    {'name': 'playbook/ui-barter-1to1', 'alt': ('交换：双方各拿出什么', ''),
                     'title': ('发起交换', ''), 'small': ('看清双方各拿出什么', '')},
                ],
                'caption': ('老粉把纪念品摆在个人主页；错过活动的新粉，可以购买允许交易的物品，或以物换物。', ''),
            }),
        ],
    },
    {
        'id': 'decisions', 'name': ('关键发现与设计决策', ''), 'icon': 'bulb', 'draft': True,
        'blocks': [
            ('h2', ('哪些操作可以省，哪些选择要留给用户？', '')),
            ('p', ('评审时，我们把任务完成和奖励领取拆开看。系统可以判断任务是否完成，粉丝仍然需要知道自己得到了什么。', '')),
            ('h3', ('消耗收藏前，保留确认', '')),
            ('p', ('最初的「熔炉」让粉丝拖入材料，可同样的材料能用在不同配方里。合成无法撤销，我改为先展示产出；长按能跳过详情，仍要确认消耗。', '')),
            ('phones', {'panel': False, 'images': [
                {'name': 'playbook/ui-craft-zero', 'pos': '40%', 'alt': ('合成：每样材料标着已有 / 需要', ''),
                 'caption': ('每样材料标着「已有 / 需要」', '')},
                {'name': 'playbook/ui-craft-ready', 'pos': '40%', 'alt': ('材料够了，每格打上绿勾', ''),
                 'caption': ('材料够了，每格打上绿勾', '')},
                {'name': 'playbook/ui-craft-quick', 'alt': ('先列出可能拿到的物品', ''),
                 'caption': ('先列出可能拿到的物品', '')},
                {'name': 'playbook/ui-craft-confirm', 'alt': ('确认前列出会消耗的每一件', ''),
                 'caption': ('确认前列出会消耗的每一件', '')},
            ]}),
            ('h3', ('复杂规则画在一张画布上', '')),
            ('p', ('表单要一项项填，主播只能在脑中推演结果。我把材料、条件和产出连在画布上；代价是新手要先学会连接这些条件。', '')),
            ('shot', {'name': 'playbook/studio-editor', 'alt': ('Studio 规则画布：手柄、电池和可选增压器的条件分支', ''),
                      'caption': ('手柄、电池和可选增压器的条件分支', '')}),
        ],
    },
    {
        'id': 'outcome', 'name': ('最终设计与项目成果', ''), 'icon': 'screens', 'draft': True,
        'blocks': [
            ('h2', ('用交互原型演示活动和二创协作', '')),
            ('p', ('我和客户约定，每条流程都要能在演示原型中走通。交给开发的设计稿还标出了不同状态下的操作入口和反馈。', '')),
            ('pair', {
                'id': 'try',
                'wide': {'name': 'playbook/studio-mission-nexus', 'alt': ('Studio 设定每段任务和奖励', '')},
                'phone': {'name': 'playbook/ui-mission-partial', 'alt': ('App 提示先完成第一段', ''), 'pos': 'bottom'},
                'caption': ('Studio 设定每段任务和奖励；第二段锁定时，App 提示先完成第一段。', ''),
            }),
            ('result', (('项目成果', ''), ('方案已交付开发。客户方创始人用演示原型向投资人路演，项目获得投资。', ''))),
        ],
    },
    {
        'id': 'reflection', 'name': ('个人复盘', ''), 'icon': 'review', 'draft': True,
        'blocks': [
            ('h2', ('重做一次，我会和开发一起核对两端的规则', '')),
            ('p', ('为了赶上路演，我很快交出了第一版 App。我和开发主要靠创始人转达意见，没逐项核对主播改动一个设置后，粉丝端应该发生什么变化。', '')),
            ('pair', {
                'wide': {'name': 'playbook/campaign-item', 'alt': ('Studio 物品页：红耳机标着「不可交易」', ''),
                         'crop': {'ratio': 1.48, 'scale': 1.6, 'x': -28.5, 'y': -4}},
                'phone': {'name': 'playbook/ui-market-data', 'alt': ('App 市场页展示红耳机的行情', '')},
                'caption': ('两份独立样稿里，相似的红耳机一边标着「不可交易」，另一边展示了市场行情。', ''),
            }),
            ('p', ('我会把双端对照提前到第一次评审：用同一件物品走完上架和购买，再关掉交易权限，看购买入口是否还在。', '')),
        ],
    },
]
