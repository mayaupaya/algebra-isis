"""Gera a cópia independente (standalone/) a partir do index.html do artifact.
Uso: python3 build-standalone.py
"""
import pathlib

raiz = pathlib.Path(__file__).parent
s = (raiz / "index.html").read_text(encoding="utf8")
head = """<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Estudos">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="theme-color" content="#6d4cf6">
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="icon" type="image/png" href="icon-192.png">
<meta name="description" content="Treino de Matemática e Inglês do 6º ano com fases, missões, estrelas e o Pi.">
<meta property="og:type" content="website">
<meta property="og:url" content="https://estudos-com-pi.pages.dev/">
<meta property="og:title" content="Estudos com o Pi">
<meta property="og:description" content="Matemática e Inglês do 6º ano, com fases, missões e estrelas. Bora estudar?">
<meta property="og:image" content="https://estudos-com-pi.pages.dev/og.jpg">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Estudos com o Pi: o mascote roxo convidando para estudar Álgebra e Inglês">
<meta property="og:locale" content="pt_BR">
<meta name="twitter:card" content="summary_large_image">
"""
a = s.index('<div class="wrap" id="app"')
out = head + s[:a] + "</head>\n<body>\n" + s[a:]
out = out.replace("</style>", ".sem-claude #ai,.sem-claude .tool.ask{display:none!important}\n</style>", 1)
out = out.replace('"use strict";\n', '"use strict";\ntry{if(!window.claude)document.documentElement.classList.add("sem-claude");}catch(e){}\n', 1)
out = out.rstrip() + "\n</body>\n</html>\n"
# site público: sem o nome da Isis (cada pessoa digita o próprio nome na primeira vez)
out = out.replace('const NOME_PADRAO="Isis";', 'const NOME_PADRAO="";').replace("Isis", "aluna")
assert "Isis" not in out
(raiz / "standalone").mkdir(exist_ok=True)
(raiz / "standalone" / "index.html").write_text(out, encoding="utf8")
(raiz / "standalone" / "manifest.webmanifest").write_text(
    '{\n  "name": "Estudos com o Pi",\n  "short_name": "Estudos",\n  "start_url": "./",\n  "display": "standalone",\n'
    '  "orientation": "any",\n  "background_color": "#f3efff",\n  "icons": [{"src": "icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "icon-512.png", "sizes": "512x512", "type": "image/png"}],\n  "theme_color": "#6d4cf6",\n  "lang": "pt-BR"\n}\n',
    encoding="utf8")
import shutil
for f in ["og.jpg", "apple-touch-icon.png", "icon-192.png", "icon-512.png"]:
    shutil.copy(raiz / "assets" / f, raiz / "standalone" / f)
print("standalone/index.html gerado")
