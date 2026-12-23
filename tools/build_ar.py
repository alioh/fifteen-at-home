"""Builds ar/index.html (Arabic text already in the HTML, for search engines) from index.html.
Run after every edit to index.html:  python tools/build_ar.py"""
import json, re, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
s = (root / 'index.html').read_text(encoding='utf8')
i = s.index('const AR={') + 9
ar = json.loads(s[i:s.index('};\nconst LK', i) + 1])
seo = (root / 'tools' / 'head-ar.html').read_text(encoding='utf8')
s = re.sub(r'<!--SEO-->.*?<!--/SEO-->', lambda m: '<!--SEO-->\n' + seo + '<!--/SEO-->', s, count=1, flags=re.S)
s = s.replace('<html lang="en">', '<html lang="ar" dir="rtl">', 1)
esc = lambda t: t.replace('&', '&amp;').replace('<', '&lt;')
un = lambda t: t.replace('&lt;', '<').replace('&gt;', '>').replace('&amp;', '&')
def text(m):
    raw = m.group(1); key = re.sub(r'\s+', ' ', un(raw).strip())
    return '>' + raw.replace(raw.strip(), esc(ar[key])) + '<' if key in ar else m.group(0)
parts = re.split(r'(<script.*?</script>|<style.*?</style>)', s, flags=re.S)
for n in range(0, len(parts), 2):
    parts[n] = re.sub(r'>([^<>]+)<', text, parts[n])
    parts[n] = re.sub(r'aria-label="([^"]+)"', lambda m: f'aria-label="{ar.get(m[1], m[1])}"', parts[n])
(root / 'ar').mkdir(exist_ok=True)
(root / 'ar' / 'index.html').write_bytes(''.join(parts).encode('utf8'))
print('ar/index.html built')
