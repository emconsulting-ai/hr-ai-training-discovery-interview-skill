#!/usr/bin/env python3
"""Gera o roteiro de entrevista em Word (.docx) a partir de um JSON.

Uso:
    python scripts/build_interview_docx.py examples/roteiro_exemplo.json --out output/roteiro.docx

Requer: pip install python-docx
"""
import argparse
import json
import os

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt, RGBColor

COR = RGBColor(0x1F, 0x7A, 0x4D)


def titulo(doc, texto, nivel=1):
    h = doc.add_heading(texto, level=nivel)
    for r in h.runs:
        r.font.color.rgb = COR
    return h


def linhas_anotacao(doc, n=3):
    for _ in range(n):
        p = doc.add_paragraph("_" * 90)
        p.paragraph_format.space_after = Pt(2)
        for r in p.runs:
            r.font.color.rgb = RGBColor(0xBB, 0xBB, 0xBB)


def construir(dados, caminho):
    doc = Document()
    estilo = doc.styles["Normal"]
    estilo.font.name = "Calibri"
    estilo.font.size = Pt(11)

    t = doc.add_heading(dados["titulo"], level=0)
    t.alignment = WD_ALIGN_PARAGRAPH.LEFT
    if dados.get("subtitulo"):
        doc.add_paragraph(dados["subtitulo"]).runs[0].italic = True

    meta = doc.add_table(rows=0, cols=2)
    meta.style = "Light Grid Accent 1"
    for k, v in [("Entrevistado(a)", ""), ("Cargo", ""), ("Ramo / porte", ""), ("Data", ""),
                 ("Duração prevista", dados.get("duracao", "25 min"))]:
        c = meta.add_row().cells
        c[0].text, c[1].text = k, v

    titulo(doc, "Para o entrevistador")
    doc.add_paragraph(dados.get("objetivo_interno", ""))
    for instr in dados.get("instrucoes", []):
        doc.add_paragraph(instr, style="List Bullet")

    titulo(doc, "Abertura e consentimento")
    doc.add_paragraph(dados.get("abertura", ""))

    n = 0
    for bloco in dados["blocos"]:
        titulo(doc, bloco["nome"], 2)
        for q in bloco["perguntas"]:
            n += 1
            p = doc.add_paragraph()
            r = p.add_run(f"{n}. {q['pergunta']}")
            r.bold = True
            for s in q.get("sondagens", []):
                sp = doc.add_paragraph(style="List Bullet")
                sr = sp.add_run(f"Sondagem: {s}")
                sr.italic = True
            linhas_anotacao(doc, q.get("linhas", 3))

    titulo(doc, "Fechamento")
    doc.add_paragraph(dados.get("fechamento", ""))
    doc.add_paragraph("Autoriza envio do resumo consolidado?  ( ) Sim  ( ) Não   Canal: ____________________")

    rodape = doc.sections[0].footer.paragraphs[0]
    rodape.text = dados.get("rodape", "Seu Nome · Cargo, Sua Empresa")
    os.makedirs(os.path.dirname(caminho) or ".", exist_ok=True)
    doc.save(caminho)
    return n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("json")
    ap.add_argument("--out", default="output/roteiro_entrevista_rh.docx")
    a = ap.parse_args()
    with open(a.json, encoding="utf-8") as f:
        dados = json.load(f)
    n = construir(dados, a.out)
    print(f"Roteiro com {n} perguntas salvo em {a.out}")


if __name__ == "__main__":
    main()
