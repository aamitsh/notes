#!/usr/bin/env python3
"""Build CBSE-style test papers (PDF) from a plain-text source.

    python3 tools/papers/build_paper.py path/to/Paper_SetA.txt [more.txt ...]
    python3 tools/papers/build_paper.py src.txt --out path/to/Paper_SetA.pdf

Needs:  pip3 install reportlab      (fonts are bundled in tools/papers/fonts)
The source format is described in CLAUDE.md ("Test paper source format").
Header keys:  @header (default CLASS IX), @kind (default Chapter Test), @subject, @chapter,
              @set, @date (optional, shown instead of the set), @time (default 1½ hours), @marks (default 40), @instructions
"""
import os
import re, sys
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts') + os.sep
for name, f in [('Serif', 'DejaVuSerif.ttf'), ('Serif-B', 'DejaVuSerif-Bold.ttf'),
                ('Serif-I', 'DejaVuSerif-Italic.ttf'), ('Serif-BI', 'DejaVuSerif-BoldItalic.ttf'),
                ('Sans', 'DejaVuSans.ttf'), ('Sans-B', 'DejaVuSans-Bold.ttf')]:
    pdfmetrics.registerFont(TTFont(name, D + f))
addMapping('Serif', 0, 0, 'Serif'); addMapping('Serif', 1, 0, 'Serif-B')
addMapping('Serif', 0, 1, 'Serif-I'); addMapping('Serif', 1, 1, 'Serif-BI')

BASE = ParagraphStyle('b', fontName='Serif', fontSize=10.5, leading=14.5)
Q = ParagraphStyle('q', parent=BASE, leftIndent=22, firstLineIndent=-22, spaceBefore=7)
LINE = ParagraphStyle('l', parent=BASE, leftIndent=22)
OPT = ParagraphStyle('o', parent=BASE, fontSize=10.2, leading=13.5)
SEC = ParagraphStyle('s', fontName='Sans-B', fontSize=11, leading=14, spaceBefore=12, spaceAfter=2, textColor=colors.HexColor('#1d3557'))
ORS = ParagraphStyle('or', parent=BASE, fontName='Serif-B', alignment=TA_CENTER, spaceBefore=4, spaceAfter=0)
PAS = ParagraphStyle('p', parent=BASE, fontName='Serif-I', fontSize=10.2, leading=14)
NOTE = ParagraphStyle('n', parent=BASE, fontName='Serif-I', fontSize=9.8, leading=13, spaceBefore=6)
CELL = ParagraphStyle('c', parent=BASE, fontSize=9.8, leading=12.5)
CELLH = ParagraphStyle('ch', parent=CELL, fontName='Serif-B')

def fmt(t):
    t = t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    t = t.replace(' // ', '<br/>')
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'\*(.+?)\*', r'<i>\1</i>', t)
    t = re.sub(r'(\[\d+(?: × \d+ = \d+)?\])', r'<b>\1</b>', t)
    return t

def build(src, out):
    lines = [l.rstrip('\n') for l in open(src, encoding='utf-8')]
    meta = {}
    W = A4[0] - 36 * mm
    story, table_rows, block, pending_head = [], [], [], []

    def flush_table():
        nonlocal table_rows
        if table_rows:
            data = [[Paragraph(fmt(c.strip()), CELLH if i == 0 else CELL) for c in r] for i, r in enumerate(table_rows)]
            n = len(table_rows[0])
            t = Table(data, colWidths=[(W - 22) / n] * n, hAlign='RIGHT')
            t.setStyle(TableStyle([('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#888888')),
                                   ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#e8edf3')),
                                   ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                                   ('TOPPADDING', (0, 0), (-1, -1), 3), ('BOTTOMPADDING', (0, 0), (-1, -1), 3)]))
            block.extend([Spacer(1, 3), t, Spacer(1, 3)])
            table_rows = []

    def flush_block():
        nonlocal block
        flush_table()
        if block:
            story.append(KeepTogether(block)); block = []

    for raw in lines:
        if not raw.strip():
            continue
        if raw.startswith('@'):
            k, v = raw[1:].split(' ', 1); meta[k] = v; continue
        tag, _, rest = raw.partition(' ')
        if tag != 'T':
            flush_table()
        if tag == '##':
            flush_block(); pending_head[:] = [Paragraph(fmt(rest), SEC),
                Table([['']], colWidths=[W], rowHeights=[1], style=[('LINEABOVE', (0, 0), (-1, 0), 0.8, colors.HexColor('#1d3557'))])]
        elif tag == 'Q':
            flush_block()
            num, txt = rest.split('|', 1)
            block.extend(pending_head); pending_head.clear()
            block.append(Paragraph(f'<b>{num}.</b>  ' + fmt(txt), Q))
        elif tag == 'O':
            opts = [o.strip() for o in rest.split('|')]
            longest = max(len(o) for o in opts)
            cols = 4 if longest <= 16 else (2 if longest <= 48 else 1)
            cells = [Paragraph(f'({"abcd"[i]}) ' + fmt(o), OPT) for i, o in enumerate(opts)]
            rows = [cells[i:i + cols] for i in range(0, len(cells), cols)]
            t = Table(rows, colWidths=[(W - 22) / cols] * cols, hAlign='RIGHT')
            t.setStyle(TableStyle([('LEFTPADDING', (0, 0), (-1, -1), 0), ('TOPPADDING', (0, 0), (-1, -1), 1),
                                   ('BOTTOMPADDING', (0, 0), (-1, -1), 1), ('VALIGN', (0, 0), (-1, -1), 'TOP')]))
            block.append(t)
        elif tag == 'L':
            block.extend(pending_head); pending_head.clear()
            block.append(Paragraph(fmt(rest), LINE))
        elif tag == 'P':
            t = Table([[Paragraph(fmt(rest), PAS)]], colWidths=[W - 22], hAlign='RIGHT')
            t.setStyle(TableStyle([('BOX', (0, 0), (-1, -1), 0.6, colors.HexColor('#777777')),
                                   ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#f6f6f2')),
                                   ('LEFTPADDING', (0, 0), (-1, -1), 8), ('RIGHTPADDING', (0, 0), (-1, -1), 8),
                                   ('TOPPADDING', (0, 0), (-1, -1), 6), ('BOTTOMPADDING', (0, 0), (-1, -1), 6)]))
            block.extend([Spacer(1, 3), t, Spacer(1, 3)])
        elif tag == 'T':
            table_rows.append(rest.split('|'))
        elif tag == 'OR':
            flush_block(); pending_head[:] = [Paragraph('OR', ORS)]
        elif tag == 'N':
            flush_block(); story.append(Paragraph(fmt(rest), NOTE))
        else:
            raise ValueError('Unknown line: ' + raw)
    flush_block()
    story.append(Spacer(1, 14))
    story.append(Paragraph('*** End of Question Paper ***', ParagraphStyle('e', parent=ORS, fontName='Serif-I')))

    H1 = ParagraphStyle('h1', fontName='Sans-B', fontSize=14, leading=18, alignment=TA_CENTER)
    H2 = ParagraphStyle('h2', fontName='Serif-B', fontSize=12, leading=16, alignment=TA_CENTER)
    H3 = ParagraphStyle('h3', fontName='Serif', fontSize=10.5, leading=14, alignment=TA_CENTER)
    R = ParagraphStyle('r', parent=BASE, alignment=2)
    label = meta['date'] if 'date' in meta else f"SET {meta['set']}"
    head = [Paragraph(fmt(meta.get('header', 'CLASS IX')), H1),
            Paragraph(f"{fmt(meta.get('kind', 'Chapter Test'))}: {fmt(meta['subject'])} – {fmt(meta['chapter'])}", H2),
            Paragraph(f"<b>{label}</b>", H3), Spacer(1, 6)]
    info = Table([[Paragraph(f"<b>Time allowed:</b> {meta.get('time', '1½ hours')}", BASE), Paragraph(f"<b>Maximum marks:</b> {meta.get('marks', '40')}", R)],
                  [Paragraph('Name: ______________________________', BASE), Paragraph('Roll No.: ________', R)]],
                 colWidths=[W / 2, W / 2])
    info.setStyle(TableStyle([('LINEABOVE', (0, 0), (-1, 0), 1, colors.black), ('LINEBELOW', (0, -1), (-1, -1), 1, colors.black),
                              ('TOPPADDING', (0, 0), (-1, -1), 4), ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
                              ('LEFTPADDING', (0, 0), (-1, -1), 0), ('RIGHTPADDING', (0, 0), (-1, -1), 0)]))
    instr = [Paragraph('<b>General Instructions</b>', ParagraphStyle('gi', parent=BASE, spaceBefore=6))]
    for i, t in enumerate(meta['instructions'].split(' ;; '), 1):
        instr.append(Paragraph(f'{i}. ' + fmt(t), ParagraphStyle('gil', parent=BASE, fontSize=9.8, leading=13, leftIndent=14, firstLineIndent=-12)))
    story = head + [info] + instr + story

    def footer(c, d):
        c.saveState(); c.setFont('Sans', 8.5); c.setFillColor(colors.HexColor('#555555'))
        c.drawString(18 * mm, 10 * mm, f"{meta.get('header', 'CLASS IX')} · {meta['subject']} · {label.replace('SET', 'Set')}")
        c.drawRightString(A4[0] - 18 * mm, 10 * mm, f'Page {d.page}')
        c.restoreState()

    doc = SimpleDocTemplate(out, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=15 * mm, bottomMargin=18 * mm,
                            title=f"{meta['chapter']} – {label.replace('SET', 'Set')}")
    doc.build(story, onFirstPage=footer, onLaterPages=footer)

if __name__ == '__main__':
    args = sys.argv[1:]
    if '--out' in args:
        i = args.index('--out'); out = args[i + 1]; srcs = args[:i] + args[i + 2:]
        build(srcs[0], out); print('built', out)
    else:
        for s in args:
            build(s, s[:-4] + '.pdf'); print('built', s[:-4] + '.pdf')
