"""编号钉核对记录（tools/pins_check.py）：图换了、钉动了，没重新核对就过不了发布检查。

Run: python3 -m unittest discover tests
"""
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))

import pins_check as pc  # noqa: E402


class RealSite(unittest.TestCase):
    """这一条就是闸：网站现在的图和钉，要和 docs/pins-checked.json 对得上。"""

    def test_every_pinned_image_was_checked(self):
        found = pc.problems(pc.current(), pc.load_record())
        self.assertEqual(found, [], '\n' + pc.report(found))


class Collect(unittest.TestCase):
    def test_all_the_ways_pins_are_written(self):
        figs = {
            ('a', 1): [
                {'kind': 'phones', 'items': [], 'pins': {'a/one': [(2, 5, 6), (1, 88, 25.0)]}},
                {'kind': 'image', 'src': 'a/two', 'src_en': 'a/two-en', 'pins': [(1, 4.2, 42)]},
                {'kind': 'image', 'src': 'a/three', 'anat': {'pins': [(1, 52.5, 5.7)], 'notes': []}},
                {'kind': 'image', 'src': 'a/plain'},
            ],
            ('a', '3b'): [
                {'kind': 'fold', 'figs': [{'kind': 'image', 'src': 'a/in-fold', 'pins': [(1, 1, 1)]}]},
                {'kind': 'tabs', 'items': [('页签', {'kind': 'duo', 'items': [], 'pins': {'a/in-tab': [(1, 2, 2)]}})]},
                {'kind': 'duo', 'items': [], 'more': {'fig': {'kind': 'image', 'src': 'a/in-more', 'pins': [(1, 3, 3)]}}},
            ],
        }
        got = pc.collect(figs)
        self.assertEqual(sorted(got), ['a/in-fold', 'a/in-more', 'a/in-tab', 'a/one', 'a/three', 'a/two', 'a/two-en'])
        self.assertEqual(got['a/one'], [[1, 88.0, 25.0], [2, 5.0, 6.0]])
        self.assertEqual(got['a/two'], got['a/two-en'])


class Problems(unittest.TestCase):
    def setUp(self):
        self.pinned = {'a/one': [[1, 88.0, 25.0], [2, 88.0, 62.0]]}
        self.sha = {'a/one': 'aaa'}
        self.ok = {'a/one': {'sha256': 'aaa', 'pins': [[1, 88, 25], [2, 88, 62]], 'checked': '2026-12-01'}}

    def run_check(self, record):
        return pc.problems(self.pinned, record, self.sha.get)

    def test_matches(self):
        self.assertEqual(self.run_check(self.ok), [])

    def test_new_pin_without_record(self):
        found = self.run_check({})
        self.assertEqual(len(found), 1)
        self.assertIn('没有核对记录', found[0][1])

    def test_image_replaced_but_pins_kept(self):
        """卡 20261129-005 那种：线框换成成品图，钉还是旧坐标。"""
        self.sha['a/one'] = 'bbb'
        found = self.run_check(self.ok)
        self.assertEqual(len(found), 1)
        self.assertIn('图换过了', found[0][1])

    def test_pins_moved(self):
        self.pinned['a/one'][1] = [2, 88.0, 52.0]
        self.assertIn('改过了', self.run_check(self.ok)[0][1])

    def test_image_file_missing(self):
        self.sha.clear()
        self.assertIn('找不到这张图', self.run_check(self.ok)[0][1])

    def test_report_gives_a_command_that_names_the_image(self):
        text = pc.report(self.run_check({}))
        self.assertIn('python tools/pins_check.py --confirm a/one', text)
        self.assertIn('portfolio-web/', text)


class Confirm(unittest.TestCase):
    def setUp(self):
        self.pinned = {'a/one': [[1, 88.0, 25.0]], 'a/two': [[1, 4.2, 42.0]]}
        self.sha = {'a/one': 'aaa', 'a/two': 'ccc'}.get

    def test_confirm_only_the_named_image(self):
        new, errors = pc.confirm(['a/one'], self.pinned, {}, note='挪到栏头', today='2026-12-01', sha_of=self.sha)
        self.assertEqual(errors, [])
        self.assertEqual(new, {'a/one': {'sha256': 'aaa', 'pins': [[1, 88.0, 25.0]], 'checked': '2026-12-01', 'note': '挪到栏头'}})
        left = pc.problems(self.pinned, new, self.sha)
        self.assertEqual([name for name, _ in left], ['a/two'])

    def test_wrong_name_records_nothing(self):
        new, errors = pc.confirm(['a/one', 'a/nope'], self.pinned, {}, sha_of=self.sha)
        self.assertEqual(new, {})
        self.assertEqual(len(errors), 1)
        self.assertIn('a/nope', errors[0])

    def test_record_of_an_unpinned_image_is_dropped(self):
        old = {'a/gone': {'sha256': 'x', 'pins': [[1, 1.0, 1.0]], 'checked': '2026-11-01'}}
        new, _ = pc.confirm(['a/one'], self.pinned, old, today='2026-12-01', sha_of=self.sha)
        self.assertNotIn('a/gone', new)

    def test_record_file_round_trip(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'pins-checked.json'
            self.assertEqual(pc.load_record(p), {})
            new, _ = pc.confirm(['a/one'], self.pinned, {}, today='2026-12-01', sha_of=self.sha)
            pc.save_record(new, p)
            self.assertEqual(pc.load_record(p), new)


if __name__ == '__main__':
    unittest.main()
