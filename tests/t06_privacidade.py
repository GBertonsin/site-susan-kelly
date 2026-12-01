"""T06 – Revisão de código: ausência de armazenamento próprio de dados pessoais (RQ05 / MQ05).

Varre index.html, css/ e js/ em busca de pontos que gravem ou enviem dados do
visitante: formulários e campos de entrada, armazenamento no navegador,
cookies, chamadas de rede feitas pelo código, e ferramentas de rastreamento.
Também lista os recursos externos carregados, para a revisão manual.
Uso: python3 tests/t06_privacidade.py
"""
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ARQUIVOS = [RAIZ / "index.html", *sorted((RAIZ / "css").glob("*.css")), *sorted((RAIZ / "js").glob("*.js"))]

PADROES = {
    "formulário ou campo de entrada": r"<form\b|<input\b|<textarea\b|<select\b",
    "armazenamento no navegador": r"localStorage|sessionStorage|indexedDB|document\.cookie",
    "chamada de rede feita pelo código": r"\bfetch\s*\(|XMLHttpRequest|sendBeacon|WebSocket|axios",
    "rastreamento ou análise de uso": r"gtag\(|googletagmanager|google-analytics|fbq\(|facebook\.net|hotjar|clarity\.ms",
}

ocorrencias = 0
for nome, regex in PADROES.items():
    achados = []
    for arq in ARQUIVOS:
        for n, linha in enumerate(arq.read_text(encoding="utf-8").splitlines(), 1):
            if re.search(regex, linha):
                achados.append(f"{arq.relative_to(RAIZ)}:{n}")
    ocorrencias += len(achados)
    print(f"{nome}: {len(achados)} ocorrência(s)" + (" -> " + ", ".join(achados) if achados else ""))

print()
print("Recursos externos carregados (revisão manual):")
html = (RAIZ / "index.html").read_text(encoding="utf-8")
css = (RAIZ / "css" / "style.css").read_text(encoding="utf-8")
externos = sorted(set(re.findall(r"""(?:src|href)=["'](https?://[^"']+)["']""", html) + re.findall(r"url\(['\"]?(https?://[^)'\"]+)", css)))
for e in externos:
    print("  -", e.split("?")[0][:110])

print()
print(f"Total de pontos que gravam ou enviam dados do visitante: {ocorrencias}")
sys.exit(1 if ocorrencias else 0)
