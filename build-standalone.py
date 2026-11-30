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
    '  "orientation": "any",\n  "background_color": "#f3efff",\n  "theme_color": "#6d4cf6",\n  "lang": "pt-BR"\n}\n',
    encoding="utf8")
print("standalone/index.html gerado")
