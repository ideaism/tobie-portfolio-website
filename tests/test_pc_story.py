"""中文电脑端独立稿。防止静默回退或站内锚点失效。"""
import hashlib
import json
import re
from pathlib import Path
import unittest
import pc_home, pc_story

DIST = Path(__file__).resolve().parents[1] / 'dist'
HOOK = '<script type="application/json" id="pc-copy">'
def load(name):
    html=(DIST/name/'index.html').read_text(encoding='utf8')
    return html, json.loads(html.split(HOOK)[1].split('</script>')[0])

class Story(unittest.TestCase):
    def test_scope_and_hashes(self):
        for name in ['']+['work/'+s for s in pc_story.CASES]:
            en=(DIST/'en'/name/'index.html').read_text(encoding='utf8')
            self.assertNotIn('pc-story.js',en)
            self.assertNotIn(HOOK,en)
            if name == 'work/playbook':
                continue
            raw, data = load(name)
            self.assertEqual(data['width'],1024)
            self.assertEqual(raw.count(HOOK),1)
            self.assertLess(raw.index('/pc-story.js?'),raw.index('/site.js?'))
            for js in ['site','prototype','pc-story']:
                fn=js+'.js'
                sha=hashlib.sha256((DIST/fn).read_text(encoding='utf8').encode('utf8')).hexdigest()[:10]
                self.assertIn('/'+fn+'?v='+sha,raw)

    def test_playbook_uses_one_copy(self):
        html = (DIST/'work/playbook/index.html').read_text(encoding='utf8')
        self.assertNotIn('pc-copy', html)
        self.assertNotIn('pc-story.js', html)

    def test_script_version_for_windows_checkout(self):
        version = pc_story.script_version
        self.assertEqual(version(b'one\r\ntwo\r\n'),version(b'one\ntwo\n'))
        self.assertNotEqual(version(b'one\ntwo\n'),version(b'one\nthree\n'))

    def test_first_and_sections(self):
        first={'agent-matrix':3, 'playbook':3,'smt':1,'commons-fridge':4,'qingju':2}
        for slug, module in pc_story.CASES.items():
            if slug == 'playbook':
                continue
            html, data = load('work/'+slug)
            self.assertEqual(data['order'][0],first[slug])
            self.assertEqual(data['order'],module.ORDER)
            ids=re.findall(r'<section class="case-section[^"]*" id="section-([a-z0-9]+)"',html)
            self.assertCountEqual(ids,map(str,data['order']))
            self.assertCountEqual(ids,data['labels'])
            for k in ids:self.assertIn('href="#section-'+k+'"',html)
            self.assertEqual(html.count('id="try"'),1)
            self.assertEqual(data['text'],pc_story.Copy(html).changed(module))
            self.assertGreater(len(data['text']),24)

    def test_home(self):
        html, data=load('')
        self.assertEqual(data['cards'],{k:list(v) for k,v in pc_home.CARDS.items()})
        self.assertEqual(set(data['leads']),{'ai','www','fin','ux'})
        self.assertIn('>WORK</span></p><h2>精选作品</h2><p>',html)
        self.assertEqual(len(data['methods']),5)
        self.assertIn('13 个变体',data['cards']['smt'][1])
        self.assertIn('85 份',data['cards']['qingju'][1])

    def test_narrative_claims(self):
        texts={s:' '.join(load('work/'+s)[1]['text'].values()) for s in pc_story.CASES if s != 'playbook'}
        for claim in ['56 次初审','219 次结论中有 27 次打回','中位数是 2 次','15 次盲评']:
            self.assertIn(claim,texts['agent-matrix'])
        self.assertNotIn('56 张', texts['agent-matrix'])
        self.assertIn('搬走时交接',texts['commons-fridge'])
        self.assertIn('首次邀请',str(pc_story.CASES['commons-fridge'].LABELS))

    def test_role_loops(self):
        generic=['agent-matrix','playbook','smt','commons-fridge','qingju']
        for track,seq in [('ai',generic),('www',generic),
                          ('ux',['playbook','commons-fridge','smt','agent-matrix','qingju']),
                          ('fin',['smt','playbook','commons-fridge','agent-matrix','qingju'])]:
            for slug,dest in zip(seq,seq[1:]+seq[:1]):
                if slug == 'playbook':
                    continue
                r=load('work/'+slug)[1]['routes']
                self.assertEqual(r.get(track,r['www'])[0],'/work/'+dest+'/')
