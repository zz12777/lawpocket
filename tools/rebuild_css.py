"""重新產生 index.html 內嵌的樣式（只有新增或修改 Tailwind class 時才需要）。

用法（需要 Node.js）：
    npm install tailwindcss@3
    python3 tools/rebuild_css.py

做法：掃描 index.html 用到的 Tailwind class，產生精簡後的 CSS，
再替換 <style id="tailwind-build"> 裡的內容。
"""
import pathlib, re, subprocess, tempfile

root = pathlib.Path(__file__).resolve().parent.parent
page = root / 'index.html'
with tempfile.TemporaryDirectory() as tmp:
    src = pathlib.Path(tmp) / 'in.css'
    out = pathlib.Path(tmp) / 'out.css'
    src.write_text('@tailwind base;@tailwind components;@tailwind utilities;')
    subprocess.run(['npx', 'tailwindcss', '-i', str(src), '-o', str(out),
                    '--content', str(page), '--minify'], check=True)
    css = out.read_text()
html = page.read_text(encoding='utf-8')
html, n = re.subn(r'(<style id="tailwind-build">)[\s\S]*?(</style>)',
                  lambda m: m.group(1) + css + m.group(2), html, count=1)
assert n == 1, '找不到 <style id="tailwind-build">'
page.write_text(html, encoding='utf-8')
print('已更新樣式，共', len(css), 'bytes')
