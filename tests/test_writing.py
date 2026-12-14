"""文章页（2026-12-02，卡 20261202-006）：默认不生成；只有中文；哪一页都不链它；草稿不能上线。

Run: python3 -m unittest discover tests
"""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import build  # noqa: E402
import writing  # noqa: E402

DIST = ROOT / 'dist'
MD = '''# 标题

> 第 1 版，自己看的说明

第一段。

引言最后一段。

## 一、它没做到什么

| 甲 | 乙 |
|---|---|
| 1 | 2 |

> 表下面的说明

| 甲 | 乙 | 丙 | 丁 |
|---|---|---|---|
| 1 | 谁，哪篇 | 3 | https://example.com/a |

- 列表 **粗**
'''


class Writing(unittest.TestCase):
    def test_not_in_dist_until_live(self):
        if not build.ARTICLE_LIVE:
            self.assertFalse((DIST / 'writing').exists(), '文章还没过，dist/ 里不能有 writing/')
        self.assertFalse((DIST / 'en' / 'writing').exists(), '没有英文页')

    def test_nothing_links_to_it(self):
        for f in [DIST / 'sitemap.xml', *DIST.glob('index.html'), *DIST.glob('en/index.html'), *DIST.glob('work/*/index.html'), *DIST.glob('en/work/*/index.html')]:
            self.assertNotIn('/writing/', f.read_text(encoding='utf-8'), f)

    def test_chinese_only_shell(self):
        html = build.article_page(MD)
        self.assertIn('<html lang="zh-CN">', html)
        self.assertIn('<link rel="canonical" href="https://www.tobiefeng.com/writing/trust-levels/">', html)
        self.assertNotIn('rel="alternate"', html)
        self.assertNotIn('/en/writing', html)
        self.assertIn('<a class="topbar__lang" href="/en/"', html)
        self.assertEqual(html.count('<h1>'), 1)

    def test_other_pages_keep_their_language_pair(self):
        self.assertEqual(build.head('t', 'd', 'zh', '/work/smt/').count('rel="alternate"'), 3)

    def test_body(self):
        a = writing.render(MD)
        self.assertEqual((a['title'], a['lead'], a['minutes']), ('标题', '引言最后一段。', 1))
        self.assertNotIn('自己看的说明', a['html'])
        self.assertIn('<h2>一、它没做到什么</h2>', a['html'])
        self.assertIn('<p class="cap">表下面的说明</p>', a['html'])
        self.assertEqual(a['html'].count('tbl--wide'), 1)      # 只有 4 列的表自己左右滑
        self.assertIn('aria-label="原文：谁，哪篇">原文 ↗</a>', a['html'])
        self.assertIn('<li>列表 <strong>粗</strong></li>', a['html'])

    def test_wide_table_scroll_stays_inside(self):
        self.assertRegex(writing.CSS, r'\.tbl\{[^}]*overflow-x:auto;overscroll-behavior-x:contain')
        # 触屏上要写在 html 上、表不写，滑到头才不会翻到上一页（无头 Chrome 实测）
        self.assertIn('@media (pointer:coarse) and (max-width:720px){html{overscroll-behavior-x:contain}.tbl{overscroll-behavior-x:auto}}', writing.CSS)

    def test_drafts_are_refused(self):
        build.check_article_ready(MD)
        for mark in ('【待核对：出处】', '发之前要对原页', '没发到任何地方'):
            with self.assertRaises(SystemExit):
                build.check_article_ready(MD + mark)


if __name__ == '__main__':
    unittest.main()
