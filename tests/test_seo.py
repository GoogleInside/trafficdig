import importlib.machinery
import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
loader = importlib.machinery.SourceFileLoader('seo', str(ROOT / 'cli/trafficdig-seo-check'))
spec = importlib.util.spec_from_loader(loader.name, loader)
seo = importlib.util.module_from_spec(spec); loader.exec_module(seo)

class SEOTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.root = Path(self.tmp.name)
        for p in (ROOT / 'tests/fixtures').iterdir(): (self.root / p.name).write_bytes(p.read_bytes())
    def tearDown(self): self.tmp.cleanup()
    def run_check(self):
        with patch.object(seo, 'urlopen', side_effect=AssertionError('Offline test attempted network')):
            return seo.audit(str(self.root))
    def checks(self): return {f['check'] for f in self.run_check()['findings']}
    def test_valid_fixture_offline(self):
        result = self.run_check()
        self.assertEqual(result['findings'], []); self.assertEqual(result['sitemap_entries'], 1)
    def test_root_url_normalization(self):
        html = (self.root / 'index.html').read_text() + '<link rel="alternate" hreflang="en" href="https://example.com/">'
        from io import BytesIO
        from email.message import Message
        class Response(BytesIO):
            headers = Message()
        def response(req, **kwargs):
            url = req.full_url
            if url.endswith('robots.txt'): return Response(b'User-agent: *\nAllow: /')
            if url.endswith('sitemap.xml'): return Response(b'<urlset><url><loc>https://example.com/</loc></url></urlset>')
            if url.endswith('llms.txt'): return Response(b'# Example')
            return Response(html.encode())
        with patch.object(seo, 'urlopen', side_effect=response):
            self.assertNotIn('hreflang', {f['check'] for f in seo.audit('https://example.com')['findings']})
    def test_metadata(self):
        (self.root / 'index.html').write_text('<title>x</title><h1></h1><h1>two</h1><img src="x"><script type="application/ld+json">{</script>')
        self.assertTrue({'title','description','h1','canonical','json_ld','image_alt','social','internal_links'} <= self.checks())
    def test_robots_and_noindex(self):
        p = self.root / 'index.html'; p.write_text(p.read_text() + '<meta name="robots" content="noindex">')
        (self.root / 'robots.txt').write_text('User-agent: *\nDisallow: /\n')
        self.assertTrue({'robots','noindex'} <= self.checks())
    def test_broken_link_and_invalid_sitemap(self):
        p=self.root/'index.html';p.write_text(p.read_text()+'<a href="/missing.html">Missing</a>')
        (self.root/'sitemap.xml').write_text('bad xml')
        self.assertTrue({'broken_internal_link','sitemap'} <= self.checks())
    def test_reciprocal_hreflang(self):
        p=self.root/'index.html';p.write_text(p.read_text()+'<link rel="alternate" hreflang="fr" href="/fr.html">')
        (self.root/'fr.html').write_text('<title>French version</title>')
        self.assertIn('hreflang',self.checks())
        q=self.root/'fr.html';q.write_text(q.read_text()+'<link rel="alternate" hreflang="en" href="/index.html">')
        self.assertNotIn('hreflang',self.checks())
    def test_path_escape(self):
        p=self.root/'index.html';p.write_text(p.read_text()+'<a href="/%2e%2e/private">bad</a>')
        self.assertIn('broken_internal_link',self.checks())
    def test_optional_llms(self):
        (self.root/'llms.txt').unlink();self.assertIn('llms_txt',self.checks())
    def test_cli_json_exit(self):
        run=subprocess.run(['python3',str(ROOT/'cli/trafficdig-seo-check'),str(self.root),'--json'],capture_output=True,text=True)
        self.assertEqual(run.returncode,0);self.assertEqual(json.loads(run.stdout)['pages_checked'],1)
    def test_invalid_target(self):
        with self.assertRaises(ValueError): seo.audit(str(self.root/'missing'))

class ManifestTest(unittest.TestCase):
    def test_json_and_contract(self):
        for path in ('.mcp.json','.claude-plugin/plugin.json','.claude-plugin/marketplace.json','server.json'):
            self.assertIsInstance(json.loads((ROOT/path).read_text()),dict)
        server=json.loads((ROOT/'server.json').read_text())
        for key in ('name','description','version'): self.assertTrue(server[key])
        remote=server['remotes'][0];self.assertEqual(remote['type'],'streamable-http')
        self.assertTrue(remote['variables']['trafficdig_token']['isSecret'])
