"""Checklist de manutenibilidade (MQ04) – itens verificáveis por script: C1, C2 e C4.

C3 (instruções no README) e C5 (teste de compreensão com voluntário externo)
não são verificáveis por script: C3 é lido manualmente e C5 exige uma pessoa
que não participou do desenvolvimento.
Uso: python3 tests/checklist_manutenibilidade.py
"""
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
html = (RAIZ / "index.html").read_text(encoding="utf-8")
css = (RAIZ / "css" / "style.css").read_text(encoding="utf-8")
readme = (RAIZ / "README.md").read_text(encoding="utf-8")
PADRAO = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
falhas = 0

# C1 – nomenclatura: classes, ids e arquivos em minúsculas com hífen
nomes = set(re.findall(r'id="([^"]+)"', html))
for valor in re.findall(r'class="([^"]+)"', html):
    nomes.update(valor.split())
nomes.update(re.findall(r"\.([a-zA-Z][\w-]*)", css))
ruins = sorted(n for n in nomes if not PADRAO.fullmatch(n) and not n.isdigit())
arquivos = [p for p in RAIZ.rglob("*") if p.is_file() and ".git" not in p.parts and "saida" not in p.parts
            and p.suffix in {".jpg", ".png", ".svg", ".css", ".js", ".html"}]
ruins_arq = sorted(p.name for p in arquivos if not PADRAO.fullmatch(p.stem))
c1 = not ruins and not ruins_arq
print(f"C1 nomenclatura: {len(nomes)} classes/ids e {len(arquivos)} arquivos verificados; fora do padrão: {ruins + ruins_arq or 'nenhum'} -> {'ATENDIDO' if c1 else 'NÃO ATENDIDO'}")

# C2 – separação de responsabilidades
inline = len(re.findall(r"\sstyle=", html)) + len(re.findall(r"<style\b", html))
embutidos = len(re.findall(r"<script(?![^>]*\bsrc=)", html))
c2 = inline == 0 and embutidos == 0
print(f"C2 separação: {inline} estilo(s) inline, {embutidos} script(s) embutido(s) -> {'ATENDIDO' if c2 else 'NÃO ATENDIDO'}")

# C4 – todo TODO do código consta no README
todos = len(re.findall(r"TODO", html))
linhas_tabela = len([l for l in readme.split("## Pendências conhecidas")[1].split("\n\n## ")[0].splitlines() if re.match(r"\|\s*\d+\s*\|", l)])
c4 = todos == linhas_tabela
print(f"C4 pendências: {todos} TODO em index.html e {linhas_tabela} linhas na tabela do README -> {'ATENDIDO' if c4 else 'NÃO ATENDIDO'}")

print("C3 (instruções no README): leitura manual. C5 (voluntário externo): não verificável por script.")
sys.exit(0 if (c1 and c2 and c4) else 1)
