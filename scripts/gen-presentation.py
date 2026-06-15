# -*- coding: utf-8 -*-
"""
온길(ONGIL) 플랫폼 설계 종합 발표자료 생성기 (v2 — 시각화 고도화)
- 설계 문서 docs/01~18 + 브랜드 가이드(BI) 전체 근거
- 추가: 브랜드 아이덴티티(BI)·페르소나·경쟁 차별점·생애 타임라인 시각화
- 시각화: 그라데이션 배경·소프트 섀도우·흐르는 길 모티프·컬러 스와치
- 출력: ONGIL_presentation.pptx
"""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.oxml.ns import qn

# ---------------------------------------------------------------- 컬러 (SSOT)
GREEN_900 = RGBColor(0x06, 0x4E, 0x3B)
GREEN_800 = RGBColor(0x06, 0x5F, 0x46)
GREEN_700 = RGBColor(0x0F, 0x6E, 0x56)
GREEN_600 = RGBColor(0x1D, 0x9E, 0x75)
GREEN_400 = RGBColor(0x5D, 0xCA, 0xA5)
GREEN_200 = RGBColor(0x9F, 0xE1, 0xCB)
GREEN_100 = RGBColor(0xE1, 0xF5, 0xEE)
GREEN_50  = RGBColor(0xF0, 0xFD, 0xF9)
AMBER   = RGBColor(0xFA, 0xC7, 0x75)
CORAL   = RGBColor(0xF5, 0xC4, 0xB3)
STONE   = RGBColor(0x44, 0x44, 0x41)
PEBBLE  = RGBColor(0xB4, 0xB2, 0xA9)
WHITE   = RGBColor(0xFF, 0xFF, 0xFF)
INK     = RGBColor(0x1F, 0x29, 0x37)
SUB     = RGBColor(0x4B, 0x55, 0x63)
CAPTION = RGBColor(0x6B, 0x72, 0x80)
LINE    = RGBColor(0xE5, 0xE7, 0xEB)
PAGEBG  = RGBColor(0xF9, 0xFA, 0xFB)
RED     = RGBColor(0xE0, 0x45, 0x45)

DOMAINS = {
    "의료": (RGBColor(0xFE,0xF0,0xF0), RGBColor(0xBF,0x30,0x30), RGBColor(0xE0,0x45,0x45)),
    "교육": (RGBColor(0xEE,0xF4,0xFD), RGBColor(0x2E,0x5F,0xA8), RGBColor(0x43,0x77,0xC0)),
    "복지": (RGBColor(0xED,0xFA,0xF3), RGBColor(0x27,0x6B,0x4C), RGBColor(0x3E,0xA6,0x73)),
    "일상": (RGBColor(0xFF,0xF5,0xE6), RGBColor(0xB5,0x6F,0x10), RGBColor(0xE8,0x99,0x1E)),
    "전환": (RGBColor(0xF4,0xEF,0xFB), RGBColor(0x6A,0x43,0xA8), RGBColor(0x8A,0x5D,0xC6)),
    "법적": (RGBColor(0xEE,0xF2,0xF7), RGBColor(0x3E,0x5E,0x7A), RGBColor(0x5A,0x7F,0xA0)),
}
DOM_ORDER = ["의료","교육","복지","일상","전환","법적"]

FONT = "Malgun Gothic"
EMU_W = Inches(13.333)
EMU_H = Inches(7.5)

prs = Presentation()
prs.slide_width = EMU_W
prs.slide_height = EMU_H
BLANK = prs.slide_layouts[6]
PAGE = {"n": 0}

# ---------------------------------------------------------------- 저수준
def _set_font(run, size, color, bold=False, font=FONT, italic=False):
    run.font.size = Pt(size); run.font.color.rgb = color
    run.font.bold = bold; run.font.italic = italic; run.font.name = font
    rPr = run._r.get_or_add_rPr()
    ea = rPr.find(qn('a:ea'))
    if ea is None:
        ea = rPr.makeelement(qn('a:ea'), {}); rPr.append(ea)
    ea.set('typeface', font)

def _no_autofit(shape):
    shape.shadow.inherit = False

def rect(slide, x, y, w, h, fill, line=None, line_w=None, round_=False, adj=0.08):
    shp = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE if round_ else MSO_SHAPE.RECTANGLE, x, y, w, h)
    shp.fill.solid(); shp.fill.fore_color.rgb = fill
    if line is None: shp.line.fill.background()
    else: shp.line.color.rgb = line; shp.line.width = line_w or Pt(1)
    shp.shadow.inherit = False
    if round_:
        try: shp.adjustments[0] = adj
        except Exception: pass
    return shp

def oval(slide, x, y, w, h, fill, line=None, line_w=None):
    shp = slide.shapes.add_shape(MSO_SHAPE.OVAL, x, y, w, h)
    if fill is None: shp.fill.background()
    else: shp.fill.solid(); shp.fill.fore_color.rgb = fill
    if line is None: shp.line.fill.background()
    else: shp.line.color.rgb = line; shp.line.width = line_w or Pt(1)
    shp.shadow.inherit = False
    return shp

def gradient(shape, c1, c2, angle_deg=90):
    """선형 그라데이션 (c1 → c2)"""
    spPr = shape._element.spPr
    for tag in ('a:noFill','a:solidFill','a:gradFill','a:blipFill','a:pattFill','a:grpFill'):
        e = spPr.find(qn(tag))
        if e is not None: spPr.remove(e)
    g = spPr.makeelement(qn('a:gradFill'), {})
    gsLst = g.makeelement(qn('a:gsLst'), {})
    for pos, c in ((0, c1), (100000, c2)):
        gs = gsLst.makeelement(qn('a:gs'), {'pos': str(pos)})
        srgb = gs.makeelement(qn('a:srgbClr'), {'val': '%02X%02X%02X' % (c[0], c[1], c[2])})
        gs.append(srgb); gsLst.append(gs)
    g.append(gsLst)
    lin = g.makeelement(qn('a:lin'), {'ang': str(int(angle_deg*60000)), 'scaled': '1'})
    g.append(lin)
    ln = spPr.find(qn('a:ln'))
    if ln is not None: ln.addprevious(g)
    else: spPr.append(g)
    return shape

def shadow(shape, blur=10, dist=4, alpha=22):
    spPr = shape._element.spPr
    eff = spPr.find(qn('a:effectLst'))
    if eff is None:
        eff = spPr.makeelement(qn('a:effectLst'), {}); spPr.append(eff)
    sh = eff.makeelement(qn('a:outerShdw'), {
        'blurRad': str(Pt(blur)), 'dist': str(Pt(dist)),
        'dir': '5400000', 'rotWithShape': '0'})
    clr = sh.makeelement(qn('a:srgbClr'), {'val': '1F2937'})
    a = clr.makeelement(qn('a:alpha'), {'val': str(alpha*1000)})
    clr.append(a); sh.append(clr); eff.append(sh)
    return shape

def textbox(slide, x, y, w, h, lines, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, wrap=True):
    tb = slide.shapes.add_textbox(x, y, w, h); tf = tb.text_frame
    tf.word_wrap = wrap; tf.vertical_anchor = anchor
    tf.margin_left = 0; tf.margin_right = 0; tf.margin_top = 0; tf.margin_bottom = 0
    first = True
    for ln in lines:
        p = tf.paragraphs[0] if first else tf.add_paragraph(); first = False
        p.alignment = ln.get("align", align)
        if ln.get("space_after") is not None: p.space_after = Pt(ln["space_after"])
        if ln.get("space_before") is not None: p.space_before = Pt(ln["space_before"])
        p.line_spacing = ln.get("line_spacing", 1.05)
        run = p.add_run(); run.text = ln["text"]
        _set_font(run, ln.get("size", 16), ln.get("color", INK),
                  ln.get("bold", False), ln.get("font", FONT), ln.get("italic", False))
    return tb

def pill(slide, x, y, w, h, text, fill, txtcolor, size=10.5, bold=True):
    p = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
    p.fill.solid(); p.fill.fore_color.rgb = fill; p.line.fill.background()
    p.shadow.inherit = False
    try: p.adjustments[0] = 0.5
    except Exception: pass
    tf = p.text_frame; tf.word_wrap = False
    tf.margin_left = 0; tf.margin_right = 0; tf.margin_top = 0; tf.margin_bottom = 0
    par = tf.paragraphs[0]; par.alignment = PP_ALIGN.CENTER
    r = par.add_run(); r.text = text
    _set_font(r, size, txtcolor, bold)
    return p

# ---------------------------------------------------------------- 공통 템플릿
def base(slide, bg=WHITE):
    rect(slide, 0, 0, EMU_W, EMU_H, bg)

def footer(slide, dark=False):
    PAGE["n"] += 1
    c = GREEN_200 if dark else PEBBLE
    textbox(slide, Inches(0.5), Inches(7.06), Inches(7), Inches(0.32),
            [{"text": "온길 ONGIL  ·  발달장애인 생애전주기 기록 플랫폼", "size": 9, "color": c}])
    textbox(slide, Inches(11.3), Inches(7.06), Inches(1.6), Inches(0.32),
            [{"text": f"{PAGE['n']:02d}", "size": 9, "color": c, "align": PP_ALIGN.RIGHT}],
            align=PP_ALIGN.RIGHT)

def header(slide, kicker, title):
    bar = rect(slide, 0, 0, Inches(0.16), EMU_H, GREEN_600)
    gradient(bar, GREEN_600, GREEN_800, 90)
    textbox(slide, Inches(0.6), Inches(0.42), Inches(11), Inches(0.32),
            [{"text": kicker.upper(), "size": 11, "color": GREEN_600, "bold": True}])
    textbox(slide, Inches(0.6), Inches(0.74), Inches(12.2), Inches(0.7),
            [{"text": title, "size": 25, "color": GREEN_900, "bold": True}])
    rect(slide, Inches(0.62), Inches(1.5), Inches(12.1), Pt(2), LINE)

def flow_motif(slide, y0, color_node, color_line, dark=False):
    """흐르는 길 모티프 — 상승 곡선 위의 생애 마디"""
    xs = [1.2, 3.6, 6.0, 8.4, 10.8, 12.5]
    ys = [y0+0.0, y0-0.28, y0-0.12, y0-0.5, y0-0.34, y0-0.72]
    for i in range(len(xs)-1):
        ln = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,
            Inches(xs[i]+0.12), Inches(ys[i]+0.12),
            Inches(xs[i+1]+0.04), Inches(ys[i+1]+0.12))
        ln.line.color.rgb = color_line; ln.line.width = Pt(2.5)
        ln.shadow.inherit = False
    for i, (x, yy) in enumerate(zip(xs, ys)):
        c = AMBER if i == 0 else color_node
        d = 0.30 if i == 0 else 0.22
        oval(slide, Inches(x), Inches(yy), Inches(d), Inches(d), c,
             line=(WHITE if dark else WHITE), line_w=Pt(1.5))

# ---------------------------------------------------------------- 표지
def slide_cover():
    s = prs.slides.add_slide(BLANK)
    bg = rect(s, 0, 0, EMU_W, EMU_H, GREEN_800)
    gradient(bg, GREEN_900, GREEN_700, 60)
    # 데코
    d1 = oval(s, Inches(9.8), Inches(-1.2), Inches(4.6), Inches(4.6), GREEN_700); d1.fill.fore_color.rgb = GREEN_800
    d2 = oval(s, Inches(11.3), Inches(5.4), Inches(2.6), Inches(2.6), GREEN_600)
    flow_motif(s, 6.4, GREEN_200, GREEN_600, dark=True)
    textbox(s, Inches(0.9), Inches(0.7), Inches(9), Inches(0.5),
            [{"text": "발달장애인 생애전주기 기록 · 권한 관리 플랫폼", "size": 15, "color": GREEN_200, "bold": True}])
    textbox(s, Inches(0.85), Inches(2.45), Inches(11.5), Inches(1.6),
            [{"text": "온길  ONGIL", "size": 70, "color": WHITE, "bold": True}])
    textbox(s, Inches(0.9), Inches(4.1), Inches(11.5), Inches(0.7),
            [{"text": "온(溫) 따뜻함 · 온(全) 온전함 · 길(道) 여정", "size": 16, "color": GREEN_100}])
    amber_line = rect(s, Inches(0.92), Inches(4.75), Inches(0.5), Pt(4), AMBER)
    textbox(s, Inches(0.9), Inches(4.95), Inches(11.5), Inches(0.7),
            [{"text": "내 삶의 모든 길이 여기 있습니다", "size": 24, "color": AMBER, "bold": True}])
    textbox(s, Inches(0.9), Inches(5.95), Inches(11), Inches(0.9),
            [{"text": "설계 종합 발표자료", "size": 17, "color": WHITE, "bold": True, "space_after": 3},
             {"text": "설계 문서 18종 · 화면 96 · 데이터 모델 15테이블 · WBS 402작업 근거",
              "size": 11.5, "color": GREEN_100}])

# ---------------------------------------------------------------- 섹션
def slide_section(num, title, desc, items=None):
    s = prs.slides.add_slide(BLANK)
    bg = rect(s, 0, 0, EMU_W, EMU_H, GREEN_800)
    gradient(bg, GREEN_900, GREEN_700, 50)
    panel = rect(s, 0, 0, Inches(4.7), EMU_H, GREEN_900)
    gradient(panel, GREEN_900, GREEN_800, 90)
    oval(s, Inches(3.4), Inches(5.2), Inches(2.4), Inches(2.4), GREEN_700)
    textbox(s, Inches(0.7), Inches(2.35), Inches(3.6), Inches(2),
            [{"text": "PART", "size": 16, "color": GREEN_400, "bold": True, "space_after": 0},
             {"text": f"{num:02d}", "size": 110, "color": AMBER, "bold": True}])
    textbox(s, Inches(5.15), Inches(2.5), Inches(7.6), Inches(1.3),
            [{"text": title, "size": 34, "color": WHITE, "bold": True, "line_spacing": 1.05}])
    rect(s, Inches(5.18), Inches(3.55), Inches(0.6), Pt(4), AMBER)
    textbox(s, Inches(5.18), Inches(3.75), Inches(7.5), Inches(0.8),
            [{"text": desc, "size": 15, "color": GREEN_100}])
    if items:
        y = 4.55
        for it in items:
            oval(s, Inches(5.2), Inches(y+0.05), Inches(0.14), Inches(0.14), AMBER)
            textbox(s, Inches(5.5), Inches(y-0.04), Inches(7.2), Inches(0.4),
                    [{"text": it, "size": 13, "color": GREEN_200}])
            y += 0.44
    footer(s, dark=True)

# ---------------------------------------------------------------- 불릿
def slide_bullets(kicker, title, bullets, note=None, two_col=False):
    s = prs.slides.add_slide(BLANK); base(s); header(s, kicker, title)
    top = 1.75
    def render(box_x, box_w, items):
        lines = []
        for lvl, txt in items:
            if lvl == 0:
                lines.append({"text": txt, "size": 15.5, "color": GREEN_800, "bold": True,
                              "space_after": 4, "space_before": 8, "line_spacing": 1.1})
            elif lvl == 1:
                lines.append({"text": "•  " + txt, "size": 13.5, "color": INK,
                              "space_after": 4, "line_spacing": 1.12})
            else:
                lines.append({"text": "      –  " + txt, "size": 12, "color": SUB,
                              "space_after": 3, "line_spacing": 1.1})
        textbox(s, Inches(box_x), Inches(top), Inches(box_w), Inches(4.9), lines)
    if two_col:
        half = len(bullets)//2; idx = half
        for i in range(half, len(bullets)):
            if bullets[i][0] == 0: idx = i; break
        render(0.7, 5.9, bullets[:idx]); render(6.95, 5.8, bullets[idx:])
    else:
        render(0.7, 12.0, bullets)
    if note:
        nb = rect(s, Inches(0.7), Inches(6.42), Inches(12.05), Inches(0.52), GREEN_50, round_=True, adj=0.3)
        textbox(s, Inches(0.95), Inches(6.42), Inches(11.6), Inches(0.52),
                [{"text": "▸ " + note, "size": 11.5, "color": GREEN_700, "bold": True}],
                anchor=MSO_ANCHOR.MIDDLE)
    footer(s); return s

# ---------------------------------------------------------------- 표
def slide_table(kicker, title, headers, rows, col_w, note=None, fontsize=11,
                head_fill=GREEN_800, zebra=GREEN_50, top=1.8, row_h=0.34, accent_first=True):
    s = prs.slides.add_slide(BLANK); base(s); header(s, kicker, title)
    nrows = len(rows)+1; ncols = len(headers)
    total_w = sum(col_w); left = (13.333-total_w)/2
    tshape = s.shapes.add_table(nrows, ncols, Inches(left), Inches(top),
                                Inches(total_w), Inches(row_h*nrows))
    table = tshape.table; table.first_row = False; table.horz_banding = False
    for i, w in enumerate(col_w): table.columns[i].width = Inches(w)
    for j, h in enumerate(headers):
        c = table.cell(0, j)
        c.fill.solid(); c.fill.fore_color.rgb = head_fill
        c.vertical_anchor = MSO_ANCHOR.MIDDLE
        c.margin_left = Inches(0.07); c.margin_right = Inches(0.04)
        c.margin_top = Inches(0.02); c.margin_bottom = Inches(0.02)
        p = c.text_frame.paragraphs[0]; p.alignment = PP_ALIGN.LEFT
        r = p.add_run(); r.text = h; _set_font(r, fontsize+0.5, WHITE, True)
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            c = table.cell(i+1, j)
            c.fill.solid(); c.fill.fore_color.rgb = WHITE if i % 2 == 0 else zebra
            c.vertical_anchor = MSO_ANCHOR.MIDDLE
            c.margin_left = Inches(0.07); c.margin_right = Inches(0.04)
            c.margin_top = Inches(0.01); c.margin_bottom = Inches(0.01)
            p = c.text_frame.paragraphs[0]; p.alignment = PP_ALIGN.LEFT
            r = p.add_run(); r.text = str(val)
            bold = (j == 0 and accent_first)
            col = GREEN_800 if bold else INK
            if str(val) == "✓": col = GREEN_600; bold = True
            if str(val) == "✗": col = RED; bold = True
            if str(val) == "△": col = RGBColor(0xB5,0x6F,0x10); bold = True
            _set_font(r, fontsize, col, bold)
    for r_ in table.rows: r_.height = Inches(row_h)
    if note:
        textbox(s, Inches(left), Inches(top+row_h*nrows+0.12), Inches(total_w), Inches(0.5),
                [{"text": "▸ " + note, "size": 11, "color": GREEN_700, "bold": True}])
    footer(s); return s

# ---------------------------------------------------------------- KPI
def slide_kpis(kicker, title, cards, sub=None):
    s = prs.slides.add_slide(BLANK); base(s); header(s, kicker, title)
    n = len(cards); gap = 0.3; total = 12.0; cw = (total-gap*(n-1))/n
    x = 0.7; y = 2.25
    for big, label, col in cards:
        card = rect(s, Inches(x), Inches(y), Inches(cw), Inches(2.35), col, round_=True, adj=0.06)
        gradient(card, col, GREEN_900 if col in (GREEN_700, GREEN_800) else col, 90)
        shadow(card)
        textbox(s, Inches(x), Inches(y+0.42), Inches(cw), Inches(1.0),
                [{"text": big, "size": 42, "color": WHITE, "bold": True, "align": PP_ALIGN.CENTER}],
                align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        rect(s, Inches(x+cw/2-0.25), Inches(y+1.5), Inches(0.5), Pt(3), AMBER)
        textbox(s, Inches(x+0.12), Inches(y+1.62), Inches(cw-0.24), Inches(0.65),
                [{"text": label, "size": 12, "color": WHITE, "bold": True, "align": PP_ALIGN.CENTER}],
                align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        x += cw+gap
    if sub:
        lines = [{"text": "•  " + t, "size": 13.5, "color": INK, "space_after": 7, "line_spacing": 1.15}
                 for t in sub]
        textbox(s, Inches(0.75), Inches(5.05), Inches(12), Inches(1.9), lines)
    footer(s); return s

# ---------------------------------------------------------------- 목차
def slide_toc(parts):
    s = prs.slides.add_slide(BLANK); base(s); header(s, "Contents", "발표 목차")
    x0 = [0.7, 6.95]; y = [1.85, 1.85]; split = (len(parts)+1)//2
    for i, (t, d) in enumerate(parts):
        col = 0 if i < split else 1; cy = y[col]
        chip = rect(s, Inches(x0[col]), Inches(cy), Inches(0.62), Inches(0.78), GREEN_100, round_=True, adj=0.2)
        textbox(s, Inches(x0[col]), Inches(cy+0.1), Inches(0.62), Inches(0.58),
                [{"text": f"{i+1:02d}", "size": 17, "color": GREEN_700, "bold": True, "align": PP_ALIGN.CENTER}],
                align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        textbox(s, Inches(x0[col]+0.78), Inches(cy+0.02), Inches(5.2), Inches(0.78),
                [{"text": t, "size": 14.5, "color": GREEN_900, "bold": True, "space_after": 1},
                 {"text": d, "size": 10, "color": CAPTION}])
        y[col] += 0.9
    footer(s)

# ---------------------------------------------------------------- 페르소나 카드
def persona_card(s, x, w, initial, av_color, name, meta, quote, goals, pains, uses):
    card = rect(s, Inches(x), Inches(1.75), Inches(w), Inches(4.95), WHITE, round_=True, adj=0.04)
    card.line.color.rgb = LINE; card.line.width = Pt(1); shadow(card)
    # 헤더 밴드
    band = rect(s, Inches(x), Inches(1.75), Inches(w), Inches(1.15), GREEN_800, round_=True, adj=0.05)
    gradient(band, GREEN_800, GREEN_600, 0)
    rect(s, Inches(x), Inches(2.55), Inches(w), Inches(0.35), GREEN_800)  # 하단 직각 보정
    av = oval(s, Inches(x+0.28), Inches(1.98), Inches(0.78), Inches(0.78), av_color, line=WHITE, line_w=Pt(2))
    textbox(s, Inches(x+0.28), Inches(1.98), Inches(0.78), Inches(0.78),
            [{"text": initial, "size": 26, "color": WHITE, "bold": True, "align": PP_ALIGN.CENTER}],
            align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    textbox(s, Inches(x+1.2), Inches(2.02), Inches(w-1.4), Inches(0.8),
            [{"text": name, "size": 16, "color": WHITE, "bold": True, "space_after": 2},
             {"text": meta, "size": 10.5, "color": GREEN_100}])
    textbox(s, Inches(x+0.28), Inches(3.05), Inches(w-0.56), Inches(0.7),
            [{"text": "“" + quote + "”", "size": 12, "color": GREEN_700, "bold": True,
              "italic": True, "line_spacing": 1.15}])
    yy = 3.95
    for label, items, col in (("목표", goals, GREEN_600), ("불편", pains, RED), ("온길 활용", uses, GREEN_800)):
        pill(s, Inches(x+0.28), Inches(yy), Inches(1.05), Inches(0.26), label, col, WHITE, size=9.5)
        lines = [{"text": "· " + it, "size": 10.5, "color": INK, "space_after": 2, "line_spacing": 1.05}
                 for it in items]
        textbox(s, Inches(x+0.28), Inches(yy+0.32), Inches(w-0.56), Inches(0.8), lines)
        yy += 0.32 + 0.2*len(items) + 0.16

def slide_personas(title, p1, p2):
    s = prs.slides.add_slide(BLANK); base(s); header(s, "Persona", title)
    persona_card(s, 0.7, 5.9, *p1)
    persona_card(s, 6.75, 5.9, *p2)
    footer(s); return s

# ---------------------------------------------------------------- 타임라인 시각화
def slide_timeline_visual():
    s = prs.slides.add_slide(BLANK); base(s)
    header(s, "Visualization", "생애주기 통합 타임라인 — 흩어진 기록이 하나의 길로")
    stages = [
        ("영유아기", "0–5세", "의료", "진단·조기중재"),
        ("아동기", "6–12세", "교육", "IEP·ISP 시작"),
        ("청소년기", "13–18세", "전환", "전환·자기표현"),
        ("성인전환기", "19–24세", "복지", "자립·후견"),
        ("성인기", "25–39세", "복지", "ISP·사회참여"),
        ("노년기", "40세+", "의료", "노화·돌봄전환"),
    ]
    n = len(stages); x0 = 1.15; span = 11.1; step = span/(n-1)
    ybase = [4.7, 4.35, 4.0, 3.65, 3.5, 3.2]
    # 곡선(연결선)
    for i in range(n-1):
        ln = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,
            Inches(x0+i*step+0.22), Inches(ybase[i]+0.22),
            Inches(x0+(i+1)*step+0.0), Inches(ybase[i+1]+0.22))
        ln.line.color.rgb = GREEN_400; ln.line.width = Pt(3); ln.shadow.inherit = False
    # 노드 + 라벨 + 도메인 점
    for i, (name, age, dom, desc) in enumerate(stages):
        x = x0+i*step; y = ybase[i]
        dcol = DOMAINS[dom][2]
        # 도메인 점들(위쪽 스택)
        for k in range(3):
            oval(s, Inches(x+0.02+k*0.16), Inches(y-0.55), Inches(0.12), Inches(0.12),
                 DOMAINS[DOM_ORDER[(i+k) % 6]][2])
        # 메인 노드
        node_c = AMBER if i == 0 else GREEN_600
        nd = oval(s, Inches(x), Inches(y), Inches(0.44), Inches(0.44), node_c, line=WHITE, line_w=Pt(2.5))
        shadow(nd, blur=6, dist=2, alpha=30)
        textbox(s, Inches(x), Inches(y), Inches(0.44), Inches(0.44),
                [{"text": str(i+1), "size": 14, "color": WHITE, "bold": True, "align": PP_ALIGN.CENTER}],
                align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        # 카드 라벨(아래)
        ly = 5.55
        lab = rect(s, Inches(x-0.55), Inches(ly), Inches(1.55), Inches(0.95), WHITE, round_=True, adj=0.12)
        lab.line.color.rgb = LINE; lab.line.width = Pt(1)
        textbox(s, Inches(x-0.5), Inches(ly+0.08), Inches(1.45), Inches(0.85),
                [{"text": name, "size": 11.5, "color": GREEN_900, "bold": True, "align": PP_ALIGN.CENTER, "space_after": 1},
                 {"text": age, "size": 9.5, "color": CAPTION, "align": PP_ALIGN.CENTER, "space_after": 2},
                 {"text": desc, "size": 9, "color": SUB, "align": PP_ALIGN.CENTER, "line_spacing": 1.0}],
                align=PP_ALIGN.CENTER)
    # 시작점 표식
    textbox(s, Inches(0.7), Inches(3.55), Inches(2.2), Inches(0.4),
            [{"text": "● 출발점(출생)", "size": 10, "color": RGBColor(0xB5,0x6F,0x10), "bold": True}])
    # 범례 (도메인)
    lx = 0.95
    textbox(s, Inches(0.7), Inches(2.0), Inches(3), Inches(0.3),
            [{"text": "기록 분야 (6):", "size": 11, "color": SUB, "bold": True}])
    lx = 2.6
    for dom in DOM_ORDER:
        oval(s, Inches(lx), Inches(2.04), Inches(0.16), Inches(0.16), DOMAINS[dom][2])
        textbox(s, Inches(lx+0.2), Inches(1.98), Inches(1.0), Inches(0.3),
                [{"text": dom, "size": 10.5, "color": INK}])
        lx += 1.05
    nb = rect(s, Inches(0.7), Inches(6.65), Inches(12.05), Inches(0.32), GREEN_50, round_=True, adj=0.4)
    textbox(s, Inches(0.95), Inches(6.63), Inches(11.6), Inches(0.34),
            [{"text": "▸ 각 마디는 생애주기 1단계 · 노드 위 점은 그 시기 활성 기록 분야 · 한 사람의 평생이 끊김 없이 하나의 타임라인으로 이어진다",
              "size": 10.5, "color": GREEN_700, "bold": True}], anchor=MSO_ANCHOR.MIDDLE)
    footer(s)

# ---------------------------------------------------------------- 로고 콘셉트
def slide_logo_concepts():
    s = prs.slides.add_slide(BLANK); base(s)
    header(s, "Brand · Logo", "로고 디자인 — 3가지 콘셉트")
    cards = [
        ("A", "물방울과 갈래길", "기록이 모여 길이 된다",
         ["물방울 — 매일의 기록 한 방울", "방울 속 원 = 당사자의 존재", "두 갈래길 = 자기결정·권한 이양"]),
        ("B", "이어지는 원", "끊기지 않는 연속성",
         ["네 호(弧)가 모여 하나의 원", "6단계 생애주기의 순환", "12시 앰버 점 = 생애의 시작"]),
        ("C", "걸어가는 발자국", "한 걸음씩 쌓이는 기록",
         ["커지는 4개 원 = 쌓이는 가치", "상승 곡선 = 자립의 방향", "보호 → 자립의 성장 여정"]),
    ]
    w = 3.9; x = 0.72
    for letter, title, sub, pts in cards:
        card = rect(s, Inches(x), Inches(1.8), Inches(w), Inches(4.9), WHITE, round_=True, adj=0.04)
        card.line.color.rgb = LINE; card.line.width = Pt(1); shadow(card)
        sym = rect(s, Inches(x+0.25), Inches(2.05), Inches(w-0.5), Inches(1.6), GREEN_900, round_=True, adj=0.06)
        gradient(sym, GREEN_900, GREEN_700, 45)
        cx = x + w/2
        if letter == "A":
            oval(s, Inches(cx-0.32), Inches(2.2), Inches(0.64), Inches(0.78), AMBER)
            oval(s, Inches(cx-0.1), Inches(2.45), Inches(0.2), Inches(0.2), GREEN_900)
            l1 = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(cx-0.05), Inches(3.0), Inches(cx-0.45), Inches(3.45))
            l2 = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(cx+0.05), Inches(3.0), Inches(cx+0.45), Inches(3.45))
            for l in (l1, l2): l.line.color.rgb = GREEN_200; l.line.width = Pt(3); l.shadow.inherit = False
        elif letter == "B":
            ring = oval(s, Inches(cx-0.5), Inches(2.32), Inches(1.0), Inches(1.0), None, line=GREEN_200, line_w=Pt(5))
            oval(s, Inches(cx-0.08), Inches(2.26), Inches(0.18), Inches(0.18), AMBER)
        else:
            for k, dia in enumerate([0.22, 0.32, 0.44, 0.58]):
                oval(s, Inches(x+0.7+k*0.62), Inches(3.3-k*0.28), Inches(dia), Inches(dia), GREEN_200)
        pill(s, Inches(x+0.25), Inches(3.78), Inches(0.7), Inches(0.32), "CONCEPT " + letter, AMBER, GREEN_900, size=10)
        textbox(s, Inches(x+0.25), Inches(4.18), Inches(w-0.5), Inches(0.6),
                [{"text": title, "size": 16, "color": GREEN_900, "bold": True, "space_after": 1},
                 {"text": sub, "size": 11, "color": CAPTION}])
        lines = [{"text": "· " + p, "size": 11, "color": INK, "space_after": 4, "line_spacing": 1.1} for p in pts]
        textbox(s, Inches(x+0.25), Inches(5.0), Inches(w-0.5), Inches(1.6), lines)
        x += w + 0.18
    footer(s)

# ---------------------------------------------------------------- 컬러 스와치
def slide_color_swatches():
    s = prs.slides.add_slide(BLANK); base(s)
    header(s, "Brand · Color", "컬러 시스템 — Deep Green 8단계 + Accent")
    primary = [("900", GREEN_900, "#064E3B"), ("800", GREEN_800, "#065F46"), ("700", GREEN_700, "#0F6E56"),
               ("600", GREEN_600, "#1D9E75"), ("400", GREEN_400, "#5DCAA5"), ("200", GREEN_200, "#9FE1CB"),
               ("100", GREEN_100, "#E1F5EE"), ("50", GREEN_50, "#F0FDF9")]
    textbox(s, Inches(0.7), Inches(1.75), Inches(6), Inches(0.3),
            [{"text": "Primary — Deep Green", "size": 14, "color": GREEN_800, "bold": True}])
    x = 0.7; w = 1.45
    for tone, col, hx in primary:
        sw = rect(s, Inches(x), Inches(2.15), Inches(w), Inches(1.3), col, round_=True, adj=0.08)
        sw.line.color.rgb = LINE; sw.line.width = Pt(0.75)
        tcol = WHITE if tone in ("900","800","700","600") else GREEN_900
        textbox(s, Inches(x+0.12), Inches(2.25), Inches(w-0.24), Inches(1.1),
                [{"text": tone, "size": 15, "color": tcol, "bold": True, "space_after": 2},
                 {"text": hx, "size": 9, "color": tcol}], anchor=MSO_ANCHOR.BOTTOM)
        x += w + 0.04
    textbox(s, Inches(0.7), Inches(3.75), Inches(6), Inches(0.3),
            [{"text": "Accent — 온기 보조색", "size": 14, "color": GREEN_800, "bold": True}])
    acc = [("Amber", AMBER, "#FAC775", "경고·D-day·시작점", GREEN_900),
           ("Coral", CORAL, "#F5C4B3", "감성·자기표현", GREEN_900),
           ("Stone", STONE, "#444441", "텍스트·단색", WHITE),
           ("Pebble", PEBBLE, "#B4B2A9", "보조 텍스트", WHITE)]
    x = 0.7; w = 2.95
    for name, col, hx, use, tcol in acc:
        sw = rect(s, Inches(x), Inches(4.15), Inches(w), Inches(1.35), col, round_=True, adj=0.06)
        sw.line.color.rgb = LINE; sw.line.width = Pt(0.75)
        textbox(s, Inches(x+0.2), Inches(4.32), Inches(w-0.4), Inches(1.05),
                [{"text": name, "size": 16, "color": tcol, "bold": True, "space_after": 2},
                 {"text": hx, "size": 10, "color": tcol, "space_after": 4},
                 {"text": use, "size": 10.5, "color": tcol}])
        x += w + 0.1
    nb = rect(s, Inches(0.7), Inches(5.75), Inches(12.05), Inches(0.85), GREEN_50, round_=True, adj=0.1)
    textbox(s, Inches(0.95), Inches(5.86), Inches(11.6), Inches(0.7),
            [{"text": "Warm Teal 계열 Deep Green — 자연의 따뜻함과 디지털 신뢰감을 동시에 전달.",
              "size": 12, "color": GREEN_700, "bold": True, "space_after": 3},
             {"text": "Primary-600(#1D9E75)은 버튼·링크·포커스, Primary-800(#065F46)은 헤더·사이드바. Accent는 의미별 포인트로만 절제 사용.",
              "size": 11, "color": SUB}])
    footer(s)

# ============================================================================
# 빌드
# ============================================================================
slide_cover()

PARTS = [
    ("프로젝트 개요", "문제·솔루션·핵심 개념"),
    ("사용자 & 페르소나", "7역할·페르소나·경쟁 차별점"),
    ("브랜드 아이덴티티", "스토리·로고·컬러·슬로건·톤"),
    ("생애주기 매트릭스", "6단계×6분야×42유형·타임라인"),
    ("정보구조 & UX", "IA·화면 96·사용자 플로우"),
    ("디자인 시스템", "컬러·타이포·컴포넌트·접근성"),
    ("데이터 아키텍처", "15테이블·ERD·마이그레이션"),
    ("기술 아키텍처", "스택·API 73·공통규약·에러"),
    ("보안 & 거버넌스", "RLS·권한·PIPA 개인정보"),
    ("워크플로우", "역할별·기능별 흐름"),
    ("품질 & 프로젝트 관리", "테스트·WBS·일정"),
    ("현재 상태 & 로드맵", "진척·계획·비전"),
]
slide_toc(PARTS)

# ===================== PART 1 : 프로젝트 개요 =====================
slide_section(1, "프로젝트 개요", "온길이 풀려는 문제와 해결 방식, 4가지 핵심 개념",
              ["흩어진 생애 기록의 단절 문제", "당사자 중심 통합 + 권한 통제", "핵심 개념 4가지"])

slide_bullets("Problem", "무엇을 해결하는가 — 흩어지고 끊기는 기록", [
    (0, "현실: 기록이 기관마다 분산"),
    (1, "진단·교육·복지·치료 기록이 병원·학교·복지관·치료실에 흩어져 있다"),
    (1, "담당자(교사·치료사·복지사)가 바뀔 때마다 맥락이 끊긴다"),
    (1, "보호자가 평생 같은 설명을 반복하고, 과거 기록을 매번 다시 모은다"),
    (0, "핵심 난제: 민감정보 × 다수 이해관계자"),
    (1, "장애·건강·진단 등 민감정보를 다수 전문가가 분야별로 나눠 다룬다"),
    (1, "누가 무엇을 얼마나 볼 수 있는지 통제 수단이 보호자에게 없다"),
    (1, "접근·열람 이력이 남지 않아 사후 점검이 불가능하다"),
], note="온길은 '당사자 1명 중심'으로 평생 기록을 모으고, 보호자가 접근 권한을 직접 통제한다")

slide_bullets("Solution", "온길이 하는 일 — 당사자 중심 통합 플랫폼", [
    (0, "① 생애전주기 기록 통합"),
    (1, "영유아기부터 노년기까지 6단계, 6개 분야 기록을 하나의 타임라인으로"),
    (0, "② 보호자 주도 권한 통제"),
    (1, "전문가별 분야·수준·기간을 지정해 권한 부여/회수"),
    (1, "모든 접근은 불변 감사 로그(access_logs)로 기록"),
    (0, "③ 당사자 자기표현"),
    (1, "당사자가 직접 아이콘으로 오늘의 기분·식사·활동 기록 (접근성 우선)"),
    (0, "④ 안전한 인수인계"),
    (1, "담당자 교체 시 핵심 기록·특이사항을 구조화해 전달"),
], two_col=True)

slide_bullets("Concepts", "온길을 떠받치는 4가지 핵심 개념", [
    (0, "1. 생애주기 × 이해관계자 × 기록 매트릭스 (docs/01)"),
    (1, "6 생애단계 × 7 역할 × 6 분야로 '누가·언제·무엇을' 기록 — 42개 기록유형"),
    (0, "2. 권한 매트릭스 (docs/04·13, RLS 기반)"),
    (1, "분야 × 수준 × 기간의 3차원 권한. DB 행 수준 보안(RLS)으로 강제"),
    (0, "3. 자기표현 Self-Expression (docs/06 Flow-1)"),
    (1, "당사자가 아이콘으로 직접 기록하는 접근성 우선 플로우 (WCAG AAA)"),
    (0, "4. 인수인계 Handover"),
    (1, "전문가 교체 시 핵심 기록·특이사항을 구조화해 단절 없이 전달"),
])

# ===================== PART 2 : 사용자 & 페르소나 =====================
slide_section(2, "사용자 & 페르소나", "7개 역할, 대표 페르소나, 그리고 경쟁 대안과의 차별점",
              ["7개 역할과 책임", "보호자·당사자·전문가 페르소나", "기존 대안 대비 차별화"])

slide_table("Users", "타겟 사용자 — 7개 역할",
    ["역할", "주요 활동", "주 기록 분야"],
    [
        ["보호자 (Guardian)", "당사자 등록·기록 관리·권한 부여/회수·접근 로그 확인", "의료·복지·법적"],
        ["당사자 (Person)", "자기표현 기록·내 기록 열람 (접근성 모드)", "자기표현(SELF)"],
        ["활동지원사 (Supporter)", "활동지원 일지 작성·인수인계", "일상(DAI)"],
        ["특수교사 (Teacher)", "IEP·학교생활 관찰·전환교육", "교육(EDU)"],
        ["사회복지사 (Social Worker)", "ISP·전환계획·서비스 이용 현황", "복지·전환(WEL·TRA)"],
        ["치료사 (Therapist)", "치료계획서·회기 일지·평가 보고서", "의료(MED)"],
        ["공통 (인증)", "회원가입·로그인·초대 수락·동의", "—"],
    ],
    [3.0, 7.2, 2.4], fontsize=12, row_h=0.6,
    note="보호자는 법정대리인으로 admin 권한 보유(위임 불가). 당사자 중심으로 모든 관계가 연결된다")

slide_personas("페르소나 ① 보호자 · 당사자",
    ("김", GREEN_700, "김민서 · 47", "발달장애(자폐성) 아들(14세)의 어머니 · 주보호자",
     "기관이 바뀔 때마다 처음부터 설명하는 게 너무 지쳐요",
     ["흩어진 기록을 한곳에", "민감정보 공유 통제", "자녀 자립까지 연속 기록"],
     ["병원·학교·복지관 기록 제각각", "담당 바뀌면 맥락 리셋", "누가 보는지 알 수 없는 불안"],
     ["당사자 등록·권한 매트릭스", "접근 로그 확인", "생애 타임라인"]),
    ("이", DOMAINS["전환"][2], "이서준 · 19", "경계선·자폐 · 자립 준비 중인 당사자",
     "내 길을, 내가 기록합니다",
     ["내 하루를 내가 기록", "내 기록을 직접 보기", "성년 후 결정권 행사"],
     ["긴 글쓰기가 부담", "복잡한 화면이 어려움"],
     ["자기표현(아이콘)", "접근성 모드", "권리 관리(P-23)"]))

slide_personas("페르소나 ② 전문가",
    ("박", DOMAINS["복지"][2], "박지훈 · 35", "복지관 사회복지사 · ISP 담당",
     "이전 담당자의 맥락을 알아야 제대로 지원해요",
     ["정확한 과거 맥락 파악", "ISP·전환계획 수립", "부드러운 인수인계"],
     ["이전 담당자 기록 단절", "당사자 이력 파편화"],
     ["ISP 작성·전환계획", "권한 내 타임라인 열람", "인수인계 수신/발신"]),
    ("정", DOMAINS["교육"][2], "정유나 · 41", "특수학교 특수교사 · IEP 담당",
     "학년이 바뀌어도 교육의 연속성을 잇고 싶어요",
     ["IEP 연속성 확보", "가정·치료 맥락 연계", "전환교육 준비"],
     ["학년 바뀌면 정보 리셋", "부모 구두 전달에 의존"],
     ["IEP·관찰 기록 작성", "전환교육 계획", "기간 한정 권한"]))

slide_table("Competition", "경쟁 환경 — 기존엔 어떻게 기록하나",
    ["대안", "방식", "한계"],
    [
        ["종이·수기 파일", "보호자가 진단서·서류를 물리 보관", "분실·검색 불가·공유 어려움·이력 단절"],
        ["개인 클라우드/메모", "드라이브·메모앱에 사진/문서 축적", "분야·기간별 권한 없음·전체 공유 위험"],
        ["기관별 개별 시스템", "병원 EMR·복지관 자체 시스템", "기관 중심·당사자 단위 통합 불가·외부 불가"],
        ["메신저 공유", "카카오톡 등으로 담당자 간 전달", "비구조·휘발·감사 불가·민감정보 노출"],
    ],
    [2.8, 4.6, 5.0], fontsize=11.5, row_h=0.6,
    note="공통 한계: ① 당사자 단위 통합 부재 ② 권한 통제 불가 ③ 접근 이력 없음 ④ 생애주기 연속성 단절")

slide_table("Differentiation", "차별화 매트릭스 — 온길 vs 기존 대안",
    ["핵심 가치", "온길", "종이·수기", "개인 클라우드", "기관 시스템"],
    [
        ["당사자 1인 중심 통합", "✓", "✗", "△", "✗"],
        ["생애전주기(0~노년) 연속", "✓", "✗", "✗", "✗"],
        ["분야·기간 권한 통제(RLS)", "✓", "✗", "△", "✗"],
        ["접근 감사 로그(불변)", "✓", "✗", "✗", "△"],
        ["당사자 자기표현·접근성", "✓", "✗", "✗", "✗"],
        ["구조화된 인수인계", "✓", "✗", "✗", "△"],
        ["다중 이해관계자 협업", "✓", "✗", "△", "△"],
    ],
    [4.2, 1.3, 1.7, 2.1, 2.0], fontsize=11.5, row_h=0.52, accent_first=True,
    note="✓ 완전 지원 · △ 부분/불완전 · ✗ 미지원. 온길의 본질적 차별점은 '당사자 중심 + 권한 통제 + 생애 연속성'의 결합")

slide_bullets("Value", "차별점 요약 — 왜 온길인가", [
    (0, "① 당사자가 중심이다"),
    (1, "기관이 아닌 사람 1명을 축으로 모든 기록이 모인다 — 담당자가 바뀌어도 이야기는 이어진다"),
    (0, "② 보호자가 통제한다"),
    (1, "분야·수준·기간으로 권한을 직접 부여/회수하고, 모든 접근을 감사 로그로 확인한다"),
    (0, "③ 생애 전체를 담는다"),
    (1, "영유아기 첫 기록부터 노년까지 — 단절 없는 하나의 타임라인"),
    (0, "④ 당사자의 목소리를 담는다"),
    (1, "접근성 우선 자기표현으로, 기록의 주체에 당사자 본인을 포함한다"),
], note="브랜드 약속: \"기관이 바뀌어도, 담당자가 달라져도, 온길은 한 사람의 이야기를 잃지 않습니다\"")

# ===================== PART 3 : 브랜드 아이덴티티 =====================
slide_section(3, "브랜드 아이덴티티", "온(溫)·온(全)·길(道) — 스토리부터 로고·컬러·톤까지",
              ["브랜드 스토리와 약속", "로고 3콘셉트·컬러 시스템", "슬로건·서브카피·보이스"])

slide_bullets("Brand Story", "브랜드 스토리 — 이름 두 글자에 담은 세 겹의 의미", [
    (0, "온(溫) · 따뜻함"),
    (1, "사람 냄새 나는 플랫폼 — 차가운 시스템이 아닌, 사람과 사람 사이의 온기"),
    (0, "온(全) · 온전함"),
    (1, "영유아기부터 노년까지 생애 전 주기를 빠짐없이 온전하게 담는다"),
    (0, "길(道) · 여정"),
    (1, "끊기지 않고 이어지는 삶의 길 — 기관이 바뀌어도 기록은 계속된다"),
    (0, "Brand Promise"),
    (1, "\"기관이 바뀌어도, 담당자가 달라져도, 온길은 한 사람의 이야기를 잃지 않습니다.\""),
    (1, "\"영유아기의 첫 기록부터 노년까지 — 온길은 그 모든 길 위에 함께 있습니다.\""),
], note="브랜드 SSOT: docs/BI/ONGIL_Brand_Guide.html (v1.0 · NUBiz AX Initiative)")

slide_logo_concepts()
slide_color_swatches()

slide_table("Slogan & Copy", "슬로건 & 카피 시스템 — 타깃별 메시지",
    ["대상", "서브카피", "의도"],
    [
        ["마스터 슬로건", "내 삶의 모든 길이 여기 있습니다", "온+온+길 세 의미를 담은 한 문장"],
        ["보호자", "한 걸음씩 쌓여온 기록이 자립을 만듭니다", "기록의 가치 → 자녀 자립으로 연결"],
        ["당사자", "내 길을, 내가 기록합니다", "만 18세 결정권 이양·자기결정"],
        ["전문지원인력", "함께 걷는 길, 함께 쓰는 기록", "다중 기록자 협업 가치"],
        ["B2G · 정부", "끊기지 않는 기록이 더 나은 지원을 만듭니다", "기록 단절 문제 해결 어필"],
    ],
    [2.6, 5.6, 4.0], fontsize=11.5, row_h=0.56,
    note="태그라인: '온길과 함께, 길은 이어진다' · 해시태그: #온길_나의기록 #모든길이여기에")

slide_bullets("Sub-brand & Voice", "서브서비스 네이밍 & 보이스 톤", [
    (0, "서브서비스 네이밍 (확장 체계)"),
    (1, "온길 케어 (ONGIL Care) — 전문지원인력 기록: \"따뜻한 돌봄의 기록을 걷습니다\""),
    (1, "온길 스텝 (ONGIL Step) — 당사자 자립 지원: \"한 걸음씩, 자립으로 가는 길\""),
    (1, "온길 브릿지 (ONGIL Bridge) — 기관 간 연계: \"기관이 바뀌어도, 길은 이어집니다\""),
    (1, "온길 보이스 (ONGIL Voice) — 자기표현: \"내 목소리로, 내 길을 씁니다\""),
    (0, "Tone of Voice (4원칙)"),
    (1, "따뜻하되 가볍지 않게 — 진지함과 인간적 온기를 동시에"),
    (1, "쉬운 언어 우선 — \"접근 권한 변경\" → \"기록을 볼 수 있는 사람이 바뀌었어요\""),
    (1, "응원하는 목소리 — \"또 한 걸음 걸었네요\" / 과장 없는 신뢰 — 사실 기반·약속 중심"),
], two_col=True)

# 그래픽 모티프 슬라이드 (다크)
s = prs.slides.add_slide(BLANK)
bg = rect(s, 0, 0, EMU_W, EMU_H, GREEN_900); gradient(bg, GREEN_900, GREEN_700, 60)
rect(s, 0, 0, Inches(0.16), EMU_H, AMBER)
textbox(s, Inches(0.7), Inches(0.55), Inches(11), Inches(0.4),
        [{"text": "BRAND · GRAPHIC MOTIF", "size": 12, "color": GREEN_200, "bold": True}])
textbox(s, Inches(0.7), Inches(0.92), Inches(12), Inches(0.7),
        [{"text": "흐르는 길 — 생애의 마디를 잇는 곡선", "size": 25, "color": WHITE, "bold": True}])
flow_motif(s, 4.3, GREEN_200, GREEN_400, dark=True)
labels = [("영유아", 1.0), ("학령기", 3.4), ("청소년", 5.8), ("청년기", 8.2), ("현재", 10.6)]
for name, lx in labels:
    textbox(s, Inches(lx), Inches(4.9), Inches(1.6), Inches(0.4),
            [{"text": name, "size": 12, "color": GREEN_100, "bold": True}])
textbox(s, Inches(0.7), Inches(5.9), Inches(11.8), Inches(1.0),
        [{"text": "생애주기 마디(점)와 상승 곡선 — 성장과 연속성을 동시에 표현.", "size": 14, "color": GREEN_100, "space_after": 4},
         {"text": "배경 패턴·페이지 디바이더·제안서/프레젠테이션 장식에 활용한다.", "size": 13, "color": GREEN_200}])
footer(s, dark=True)

# ===================== PART 4 : 생애주기 매트릭스 =====================
slide_section(4, "생애주기 매트릭스", "생애 6단계 × 7역할 × 6분야 × 42 기록유형, 그리고 타임라인",
              ["6단계와 6개 기록 분야", "단계별 기록 매트릭스", "통합 생애 타임라인 시각화"])

slide_timeline_visual()

slide_table("Life Stages", "생애주기 6단계 — 단계마다 달라지는 기록의 중심",
    ["단계", "연령", "테마", "기록의 중심 이동"],
    [
        ["영유아기", "0–5세", "진단과 조기 중재", "보호자 + 치료사 (조기 개입)"],
        ["아동기", "6–12세", "특수교육·복지 본격화", "특수교사 IEP·사회복지사 ISP 시작"],
        ["청소년기", "13–18세", "전환 준비·자기결정", "전환계획·직업교육·자기표현 증가"],
        ["성인전환기", "19–24세", "교육→자립 전환", "특수교사 종료 → 사회복지사 중심"],
        ["성인기", "25–39세", "자립과 사회참여", "ISP·자립생활·의사결정 지원"],
        ["중장년/노년기", "40세+", "노화·장애 복합 대응", "만성질환·노인복지 연계·돌봄 전환"],
    ],
    [2.4, 1.6, 3.2, 5.0], fontsize=12, row_h=0.58,
    note="persons.current_life_stage는 생년월일 기준 자동 계산 — infant/child/adolescent/young_adult/adult/senior")

slide_kpis("Domains", "6개 기록 분야 (Domain)", [
    ("A", "의료·건강\nMedical", DOMAINS["의료"][2]),
    ("B", "교육\nEducation", DOMAINS["교육"][2]),
    ("C", "복지\nWelfare", DOMAINS["복지"][2]),
    ("D", "일상·돌봄\nDaily", DOMAINS["일상"][2]),
    ("E", "전환·자립\nTransition", DOMAINS["전환"][2]),
    ("F", "법적·행정\nLegal", DOMAINS["법적"][2]),
], sub=[
    "각 분야는 고유 컬러(배경·텍스트·강조 3값)를 가지며 카드·배지·타임라인 전반에 일관 적용된다.",
    "모든 배경+텍스트 조합은 대비비 7:1 이상(WCAG AAA)을 만족한다.",
    "권한·기록·인수인계는 모두 이 6개 분야(+all) 단위로 통제·분류된다.",
])

slide_table("Matrix 1", "기록 매트릭스 ① 영유아기·아동기 (✅필수 ⚪선택)",
    ["분야", "영유아기 (0–5세)", "주작성", "아동기 (6–12세)", "주작성"],
    [
        ["의료", "초기진단·발달검사·복약·응급정보 ✅", "보호자", "정기검진·복약·치료계획 ✅", "보호자/치료사"],
        ["의료", "조기중재 치료계획·회기일지 ✅", "치료사", "치료 회기일지·반기평가 ✅", "치료사"],
        ["교육", "유아특수 IEP·관찰 ⚪", "특수교사", "IEP 연간·중간점검·관찰 ✅", "특수교사"],
        ["복지", "장애등록·초기 복지연계 ✅", "보호자/복지사", "활동지원계획·ISP 수립·점검 ✅", "사회복지사"],
        ["일상", "일상 돌봄 기록 ✅", "보호자", "활동지원 일지·행동관찰 ⚪", "활동지원사"],
        ["일상", "—", "—", "자기표현 SELF-001 ✅", "당사자"],
        ["법적", "장애인 증명서 ✅", "보호자", "수급 기록 ✅", "보호자"],
    ],
    [1.1, 4.3, 1.7, 3.9, 1.7], fontsize=10.5, row_h=0.5,
    note="아동기의 분기점: IEP 첫 수립(교육)·ISP 연계 시작(복지)·당사자 자기표현 기록 개시")

slide_table("Matrix 2", "기록 매트릭스 ② 청소년기·성인전환기",
    ["분야", "청소년기 (13–18세)", "주작성", "성인전환기 (19–24세)", "주작성"],
    [
        ["의료", "정기검진·복약·치료 종결평가", "보호자/치료사", "정기검진·복약·치료(필요시)", "보호자/치료사"],
        ["교육", "IEP(전환)·전환교육·직업교육 ✅", "특수교사", "졸업/수료 기록 ⚪", "특수교사"],
        ["복지", "활동지원·ISP(전환)·점검 ✅", "사회복지사", "활동지원·성인 ISP·이용현황 ✅", "사회복지사"],
        ["일상", "활동지원·행동관찰·자기표현 ✅", "지원사/당사자", "활동지원·식이/수면·자기표현 ✅", "지원사/당사자"],
        ["전환", "전환계획 시작·직업역량 평가 ✅", "복지사", "전환계획 본격·직업훈련·자립 ✅", "사회복지사"],
        ["법적", "수급 기록", "보호자", "성년후견·의사결정지원 계약 ✅", "보호자"],
    ],
    [1.1, 4.5, 1.6, 4.1, 1.6], fontsize=10.5, row_h=0.54,
    note="성인전환기 핵심: 특수교사 역할 종료 → 사회복지사 중심 / 후견·의사결정 지원 계약 검토 필수")

slide_table("Matrix 3", "기록 매트릭스 ③ 성인기·중장년/노년기",
    ["분야", "성인기 (25–39세)", "주작성", "중장년/노년기 (40세+)", "주작성"],
    [
        ["의료", "정기검진·복약·응급·치료(필요시)", "보호자", "만성질환 추가·복약 증가·노화대응 ✅", "보호자/치료사"],
        ["복지", "활동지원·ISP 연간·점검·이용현황 ✅", "사회복지사", "ISP(노인연계)·노인복지 서비스 ✅", "사회복지사"],
        ["일상", "활동지원·행동/식이/수면·자기표현 ✅", "지원사/당사자", "활동지원 강화·건강관찰·자기표현 ✅", "지원사/당사자"],
        ["전환", "자립생활 계획·경과·직업유지·결정 ✅", "복지사", "돌봄 전환 계획 ✅", "복지사/보호자"],
        ["법적", "후견 서류·수급 기록", "보호자", "후견 서류 관리·노후 돌봄 계획 ✅", "보호자"],
    ],
    [1.1, 4.4, 1.7, 4.4, 1.6], fontsize=10.5, row_h=0.6,
    note="노년기는 '노화 + 장애'의 복합 대응 — 의료·돌봄 비중 증가, 돌봄 주체 전환 계획 등장")

slide_table("Record Types", "기록유형 코드 체계 — 6개군 42종",
    ["군", "코드 범위", "개수", "대표 기록", "주 작성자"],
    [
        ["MED 의료/건강", "MED-001~010", "10종", "초기진단·복약·치료계획·회기일지·평가·만성질환", "보호자·치료사"],
        ["EDU 교육", "EDU-001~009", "9종", "IEP·관찰·중간점검·전환교육·직업교육·졸업", "특수교사"],
        ["WEL 복지서비스", "WEL-001~007", "7종", "장애등록·활동지원계획·ISP·점검·이용현황·노인연계", "사회복지사"],
        ["DAI 일상/돌봄", "DAI-001~005, SELF", "6종", "돌봄·활동지원일지·행동관찰·식이·수면·자기표현", "지원사·당사자"],
        ["TRA 전환/자립", "TRA-001~007", "7종", "전환계획·직업역량·직업훈련·자립계획·의사결정지원", "사회복지사"],
        ["LEG 법적/행정", "LEG-001~005", "5종", "장애증명서·수급·후견·의사결정계약·노후돌봄", "보호자"],
    ],
    [2.4, 2.4, 1.0, 5.4, 1.8], fontsize=10.5, row_h=0.58,
    note="각 기록유형은 records.content(JSONB)에 유형별 스키마로 저장. 자기표현만 self_expressions 정형 테이블")

slide_bullets("Permission", "권한 매트릭스 · 자기표현 · 인수인계", [
    (0, "권한 매트릭스 — 분야 × 수준 × 기간 (3차원)"),
    (1, "분야: 의료/교육/복지/일상/전환/법적(+all) · 수준: read<write<edit<admin"),
    (1, "주보호자만 부여/수정/회수, admin은 위임 불가 (위자드는 read/write/edit만 노출)"),
    (1, "모든 변경은 permission_logs(불변), 모든 접근은 access_logs(불변)에 기록"),
    (0, "자기표현 — 당사자 중심 접근성 우선"),
    (1, "본인만 작성 · 1화면 1질문 · 기분/식사/활동/몸상태를 아이콘으로 매일 기록"),
    (1, "72×72px 일러스트 · 터치 56×56px · 대비 7:1 · 색상+아이콘 병행"),
    (0, "인수인계 — 단절 없는 전달"),
    (1, "분야·기간·요약·특이사항·중요기록(priority_records) → 후임자 확인 서명"),
    (1, "권한 만료 자동 회수와 연동해 '담당자 공백'을 최소화"),
], two_col=True)

# ===================== PART 5 : 정보구조 & UX =====================
slide_section(5, "정보구조 & UX", "정보구조(IA) · 화면 96개 · 6개 사용자 플로우",
              ["역할별 IA와 사이트맵", "웹 67 · 모바일 29 화면", "핵심 사용자 플로우 6종"])

slide_bullets("IA", "정보구조(IA) & 사이트맵", [
    (0, "웹 레이아웃 골격"),
    (1, "좌측 Sidebar(240px / 접힘 64px) + 전역 헤더(64px) + Sub-tab"),
    (1, "Split 패널: 목록 40% / 상세 60% (기록 탐색에 최적화)"),
    (0, "역할별 사이드바 (6종)"),
    (1, "보호자 9메뉴 · 당사자 4메뉴(간소화) · 활동지원사 5메뉴"),
    (1, "전문가 3역할: 기록 + 타임라인 + 설정 공통 패턴"),
    (0, "반응형 브레이크포인트"),
    (1, "Mobile <768px(4열) · Tablet 768–1023px(8열·Sidebar 64px)"),
    (1, "Desktop 1024–1279px(12열·Sidebar 240px) · Wide ≥1280px"),
], two_col=True)

slide_table("Screens", "화면 인벤토리 — 총 96 (웹 67 · 모바일 29)",
    ["역할", "웹", "모바일", "주요 화면"],
    [
        ["인증 공통 (A)", "9", "(통합)", "로그인·회원가입·동의(A-08~10)·약관"],
        ["보호자 (G)", "21", "14", "대시보드·당사자·기록·권한관리·접근로그·동의관리"],
        ["당사자 (P)", "9", "6", "오늘기록·자기표현·기록보기·권리관리(P-23)"],
        ["활동지원사 (S)", "7", "3", "일지·인수인계·알림·설정"],
        ["특수교사 (T)", "9", "(통합 6)", "IEP·관찰·전환교육·타임라인"],
        ["사회복지사 (W)", "7", "(통합)", "ISP·전환계획·인수인계·타임라인"],
        ["치료사 (TH)", "5", "(통합)", "치료계획·회기·평가·타임라인"],
    ],
    [3.0, 1.3, 1.6, 6.0], fontsize=11.5, row_h=0.5,
    note="화면 ID: 역할약자-번호. v1.1에서 동의 화면 5종 추가(웹 62→67·모바일 24→29)")

slide_table("Flows", "주요 사용자 플로우 6종",
    ["#", "플로우", "진입 → 화면", "단계", "핵심"],
    [
        ["F0", "회원가입 동의 수집", "회원가입 → A-08", "1화면", "필수/선택 분리(PIPA §22⑤)"],
        ["F1", "당사자 자기표현 기록", "홈 P-01 → P-02", "4+완료", "기분→식사→활동→몸상태"],
        ["F2", "보호자 당사자 등록", "G-01 → G-03", "6단계", "기본→동의→장애→응급→사진→확인"],
        ["F3", "권한 부여 위자드", "G-30 → G-32", "4단계", "대상자→분야→수준+기간→미리보기"],
        ["F4", "활동지원 일지 작성", "홈 S-01 → S-12", "5단계", "서비스→활동→식사/건강→특이→제출"],
        ["F5", "IEP 작성", "T-11 → T-13", "5–6단계", "기본→현재수준→목표→지원→(전환)→확인"],
        ["F6", "인수인계 생성", "W-31/S-20", "4단계", "기본설정→요약→중요기록→발송"],
    ],
    [0.7, 2.8, 2.5, 1.3, 5.0], fontsize=10.5, row_h=0.48,
    note="모든 작성 플로우는 임시저장(is_draft)을 지원하고, 제출 시 access_logs 기록 + 관련자 알림이 발생한다")

slide_bullets("Flow detail", "플로우 상세 — 자기표현(F1)·등록(F2)·권한(F3)·IEP(F5)·인계(F6)", [
    (0, "F1 · 자기표현 (접근성 모드)"),
    (1, "72×72px 일러스트 · 점 인디케이터(●●○○) · 저장 시 2초 완료 애니메이션"),
    (1, "결과: self_expressions INSERT(당일 1건) → 보호자 알림"),
    (0, "F2 · 당사자 등록 (6단계)"),
    (1, "기본→민감/고유식별 동의→장애→응급→사진→확인. 고유식별번호는 secure_identifiers로 암호화"),
    (0, "F3 · 권한 부여 위자드 (4단계)"),
    (1, "대상자→분야 다중선택→수준+기간→미리보기. read/write/edit만 노출"),
    (0, "F5 · IEP (5–6단계)"),
    (1, "기본→현재수준→연간/단기목표→지원→(청소년기+ 전환계획)→확인. 연간 IEP는 is_milestone"),
    (0, "F6 · 인수인계 (4단계)"),
    (1, "분야/기간/새담당자→요약+특이사항→중요기록 다중선택→발송(미가입 시 초대)"),
], two_col=True)

# ===================== PART 6 : 디자인 시스템 =====================
slide_section(6, "디자인 시스템", "컬러 토큰 · 타이포그래피 · 컴포넌트 17종 · 접근성",
              ["브랜드 + 도메인 컬러 토큰", "Pretendard 타이포·8px 그리드", "WCAG 2.1 / 당사자 AAA"])

slide_table("Domain Color", "6개 도메인 컬러 토큰 (배경 / 텍스트 / 강조)",
    ["분야", "Domain", "배경(bg)", "텍스트", "강조(accent)", "아이콘"],
    [
        ["의료", "medical", "#FEF0F0", "#BF3030", "#E04545", "Stethoscope"],
        ["교육", "education", "#EEF4FD", "#2E5FA8", "#4377C0", "BookOpen"],
        ["복지", "welfare", "#EDFAF3", "#276B4C", "#3EA673", "HeartHandshake"],
        ["일상", "daily", "#FFF5E6", "#B56F10", "#E8991E", "Sun"],
        ["전환", "transition", "#F4EFFB", "#6A43A8", "#8A5DC6", "ArrowRightCircle"],
        ["법적", "legal", "#EEF2F7", "#3E5E7A", "#5A7FA0", "FileText"],
    ],
    [1.4, 2.0, 1.9, 1.7, 1.9, 2.2], fontsize=11.5, row_h=0.5,
    note="bg+text 모든 조합 대비비 ≥7:1 (AAA). 기록 카드·배지·타임라인 시각화에 일관 적용")

slide_bullets("Typography", "타이포그래피 & 그리드", [
    (0, "폰트 — Pretendard (국문) + Inter/DM Sans (영문)"),
    (1, "본문 body-md 16px / 행높이 24px. 웨이트 400/500/600/700"),
    (1, "헤딩: display 40px · H1 28px · H3 20px"),
    (1, "모바일 대체: SF Pro Display(iOS) / Roboto(Android)"),
    (0, "8px 그리드 스페이싱"),
    (1, "space-4(16px 기본) · space-6(24px 섹션) · space-8(32px 카드)"),
    (0, "반응형 그리드"),
    (1, "Mobile 4열 / Tablet 8열 / Desktop 12열"),
    (1, "콘텐츠 최대폭: 본문 896px · 폼 672px · 타임라인 768px"),
    (0, "당사자 접근성 모드 (자동)"),
    (1, "본문 16→20px · 캡션 12→14px · 쉬운 언어"),
], two_col=True)

slide_table("Components", "컴포넌트 카탈로그 — 17종 (+동의 UI 3종)",
    ["구분", "컴포넌트", "핵심 사양"],
    [
        ["Primitives", "Button", "5 variant · 4 size · States(hover/active/focus/disabled/loading)"],
        ["Primitives", "Input Fields", "Text·Textarea·Search·Select·Date·Time·FileUpload"],
        ["Primitives", "Checkbox/Radio/Toggle", "18×18 기본 · CheckboxLg 24×24(접근성) · Toggle 40×24"],
        ["Composite", "Badge / Avatar / Card", "Domain·Status / 5size / Record·Person·Notification·Handover"],
        ["Composite", "Modal / Bottom Sheet", "Dialog elevation-3 / 모바일 compact·full(92%)"],
        ["정보구조", "Timeline / Permission Matrix", "◆이정표·●기록 / 이해관계자×분야 권한셀"],
        ["정보구조", "Sidebar / Bottom Tab", "240px / 모바일 56px + 중앙 FAB(56×56)"],
        ["동의 UI(v1.1)", "ConsentItem / PolicyViewer / 관리목록", "PIPA §22⑤ 준수 · 필수/선택/고지 배지 · 철회"],
    ],
    [2.0, 3.6, 6.8], fontsize=11, row_h=0.54,
    note="Step Indicator(웹 수평바·모바일 점) 포함. 디자인 토큰은 Tailwind config로 코드화")

slide_bullets("Accessibility", "접근성 (WCAG 2.1) — 당사자 모드 AAA", [
    (0, "당사자 접근성 모드 (ui_mode='icon' 시 자동)"),
    (1, "타이포 확대: 본문 16→20px · 버튼 14→16px"),
    (1, "컴포넌트 확대: Button 40→56px · Icon 20→28px · 터치 56×56px"),
    (1, "체크박스 18→24px · 자기표현 아이콘 72×72px"),
    (0, "대비 & 포커스"),
    (1, "일반 4.5:1(AA) / 당사자 7:1(AAA) · 메인텍스트 #000000"),
    (1, "포커스: 일반 2px primary-600 / 당사자 3px #000000"),
    (0, "스크린리더 & 키보드"),
    (1, "icon-only aria-label · 폼 라벨 for/id · ARIA live 상태 통지"),
    (1, "전 인터랙티브 Tab 도달 · Esc 닫기 · 모달 포커스 트랩"),
    (1, "prefers-reduced-motion 시 애니메이션 0.01ms · 색상+아이콘 병행"),
], two_col=True)

# ===================== PART 7 : 데이터 아키텍처 =====================
slide_section(7, "데이터 아키텍처", "15 테이블 · 7 Enum · 42 기록유형 JSONB · 9단계 마이그레이션",
              ["테이블 명세와 보안 테이블", "ERD 관계와 인덱스 20개", "FK 위상정렬 마이그레이션"])

slide_kpis("Data Model", "데이터 모델 한눈에", [
    ("15", "테이블", GREEN_700),
    ("7", "Enum 타입", GREEN_600),
    ("42", "기록유형(JSONB)", GREEN_600),
    ("20", "인덱스", GREEN_700),
    ("9", "마이그레이션 단계", GREEN_800),
], sub=[
    "중심 엔티티는 persons(당사자) — 거의 모든 테이블이 person_id로 연결된다.",
    "보안 특화: secure_identifiers(고유식별 암호화)·consents(동의)·access_logs/permission_logs(불변).",
    "soft-delete(deleted_at)로 가시성 제어, hard-delete는 유예기간 후 service_role 배치로만 수행.",
])

slide_table("Core Tables", "핵심 테이블 ① — 주체·관계·권한",
    ["테이블", "역할", "주요 컬럼 / 특징"],
    [
        ["persons", "당사자 기본정보 (중심)", "name·birth_date·disability_types[]·emergency_info(JSONB)·current_life_stage(자동)"],
        ["users", "이해관계자 계정", "role(6종 enum)·organization·is_active. 비활성화로 관리"],
        ["guardian_persons", "보호자 ↔ 당사자 (N:M)", "is_primary(주보호자)·relationship. 부분유니크(deleted_at)"],
        ["person_accounts", "당사자 계정 (1:1, 선택)", "accessibility_settings(JSONB)·ui_mode(icon/mixed)"],
        ["permissions", "권한 매트릭스 (3차원)", "domain×access_level×기간. UNIQUE(person,user,domain)"],
        ["permission_logs", "권한 변경 이력 (불변)", "INSERT-only. action(granted/revoked/modified/expired)·old/new"],
    ],
    [2.4, 3.5, 6.5], fontsize=11, row_h=0.58,
    note="permissions.granted_by로 '누가 권한을 줬는지'까지 추적. permission_logs는 UPDATE/DELETE 정책 미생성 → 불변")

slide_table("Core Tables", "핵심 테이블 ② — 기록·자기표현·파일",
    ["테이블", "역할", "주요 컬럼 / 특징"],
    [
        ["records", "전 분야 통합 기록", "domain·record_type·content(JSONB)·summary·is_milestone·is_pinned·is_draft·tags[]"],
        ["self_expressions", "당사자 자기표현 (정형)", "emotion·meal_status·activities[]·body_condition·voice_memo. 일 1건"],
        ["record_files", "첨부 파일 메타", "record_id XOR self_expression_id·is_sensitive·storage_path. presigned URL"],
        ["life_milestones", "생애 이정표", "category(11종)·milestone_date. 타임라인 마커"],
        ["handovers", "인수인계", "from/to_user·period·summary·key_notes[]·priority_records[]·is_confirmed"],
    ],
    [2.4, 3.4, 6.6], fontsize=11, row_h=0.64,
    note="records.content의 고유식별번호(WEL-001·LEG-001)는 평문 저장 금지 — secure_identifier_id 참조 + 마스킹값만 잔류")

slide_table("Security Tables", "보안·거버넌스 전용 테이블 (PIPA 대응)",
    ["테이블", "목적", "핵심 설계"],
    [
        ["secure_identifiers", "고유식별정보 분리 (§24)", "encrypted_value(BYTEA)+value_masked. 복호화는 service_role 한정+로깅"],
        ["consents", "동의 이력 (§22~24)", "consent_type(6종)·is_required·granted·on_behalf·policy_version. 철회=신규행"],
        ["access_logs", "접근 감사 로그 (불변)", "action(view/create/edit/delete/download/share)·ip·user_agent. INSERT-only"],
        ["notifications", "이벤트 알림", "type(5종)·is_read. 트리거 자동 생성(기록·권한·인계·이정표)"],
    ],
    [2.8, 3.6, 6.1], fontsize=11, row_h=0.74,
    note="고유식별정보 분리: records.content에서 번호를 제거하고 암호화 테이블로 격리 → 평문 노출면을 원천 차단")

slide_table("Enums", "Enum 타입 7종 (마이그레이션 Step 0)",
    ["Enum", "값", "사용처"],
    [
        ["user_role", "guardian · person · supporter · teacher · social_worker · therapist", "users.role"],
        ["domain_type", "medical · education · welfare · daily · transition · legal · all", "permissions·records"],
        ["access_level", "read · write · edit · admin", "permissions (admin=주보호자 전용)"],
        ["life_stage", "infant · child · adolescent · young_adult · adult · senior", "current_life_stage(자동)"],
        ["milestone_category", "diagnosis·school_entry·graduation·employment … (11종)", "life_milestones"],
        ["secure_identifier_type", "disability_registration_number · disability_certificate_number", "secure_identifiers (§24)"],
        ["consent_type", "terms·privacy_required·sensitive_info·unique_identifier·third_party·marketing", "consents (§22~24)"],
    ],
    [2.6, 6.6, 3.2], fontsize=10.5, row_h=0.54)

slide_bullets("ERD & Index", "ERD 관계 핵심 + 인덱스 전략 20개", [
    (0, "중심 엔티티: persons (당사자) 방사형"),
    (1, "1:N → records · self_expressions · milestones · secure_identifiers"),
    (1, "1:N → consents · handovers · access_logs · notifications · permissions"),
    (0, "N:M 관계 (사람–사람)"),
    (1, "guardian_persons(보호자 다대다) · person_accounts(계정 1:1 선택)"),
    (1, "records/self_expr → record_files(XOR) · permissions → permission_logs"),
    (0, "인덱스 20개"),
    (1, "조회 12 (records 5·permissions 3·self_expr·access_logs 2·notifications)"),
    (1, "고유식별·동의 3 (부분 인덱스) · soft-delete 부분 5"),
    (1, "부분 유니크로 파기 후 재등록 허용 · CONCURRENTLY 무중단 인덱싱"),
], two_col=True)

slide_table("Migration", "마이그레이션 순서 — FK 위상정렬 9단계",
    ["Step", "단계", "객체", "내용"],
    [
        ["0", "Enum 타입", "7 enum", "테이블 생성 전 필수 (모든 컬럼이 참조)"],
        ["1", "루트 테이블", "2 테이블", "users(auth 참조)·persons(독립) — 모든 테이블의 부모"],
        ["2", "1차 연결/기록", "8 테이블", "guardian_persons·person_accounts·permissions·records·self_expr·milestones·handovers·consents"],
        ["3", "로그/파일/식별", "3 테이블", "permission_logs(불변)·record_files·secure_identifiers(암호화)"],
        ["4", "알림", "1 테이블", "notifications (records/self_expr 참조)"],
        ["5", "접근 로그", "1 테이블", "access_logs (최대 의존 — 마지막)"],
        ["6", "인덱스", "20 인덱스", "조회·고유식별·soft-delete 부분 인덱스"],
        ["7", "트리거/함수", "7+ 함수", "생애주기 계산·권한 이력·알림 생성·로깅·파기·복호화"],
        ["8", "RLS 정책", "7 정책군", "모든 스키마 완성 후 행 수준 보안 활성화"],
    ],
    [0.8, 2.3, 1.6, 7.5], fontsize=10.5, row_h=0.5,
    note="원칙: 부모 먼저·자식 마지막. 롤백은 정확한 역순. 불변 로그는 service_role만 파기")

# ===================== PART 8 : 기술 아키텍처 =====================
slide_section(8, "기술 아키텍처", "기술 스택 · 시스템 구조 · API 73 · 공통규약 · 에러처리",
              ["확정 기술 스택과 근거", "Supabase RLS 기반 구조", "API·공통규약·에러전략"])

slide_table("Tech Stack", "기술 스택 — 계층별 확정 기술",
    ["계층", "기술", "선정 근거"],
    [
        ["웹 프론트엔드", "Next.js(App Router)·TypeScript·Tailwind·Pretendard", "SSR·라우팅·디자인시스템 코드화"],
        ["모바일", "React Native(Expo)·EAS Build", "iOS/Android 통합 빌드·코드 공유"],
        ["백엔드·DB", "Supabase PostgreSQL·RLS·Prisma·Edge Functions", "RLS·트리거·pgTAP 깊은 제어 → 직접 제어"],
        ["상태·폼", "TanStack Query · React Hook Form + Zod", "서버상태 캐싱 / 위자드 검증·스키마 공유"],
        ["인증·스토리지", "Supabase Auth(이메일+OAuth) · Storage+Presigned", "RLS 연동·민감파일 시간제한 접근"],
        ["알림", "FCM(푸시) · Resend(이메일, React Email)", "개발자 친화 DX"],
        ["인프라·운영", "pnpm 모노레포 · Vercel · GitHub Actions · Sentry", "web/mobile/shared 공유·CI·에러추적"],
    ],
    [2.4, 5.0, 4.4], fontsize=10.5, row_h=0.55,
    note="2026-06-14 미결 4건 확정: BaaS=Supabase 직접 · 서버상태=TanStack Query · 폼=RHF+Zod · 이메일=Resend")

slide_bullets("Architecture", "시스템 아키텍처 — RLS 우선 설계", [
    (0, "핵심 원칙: 보안을 DB 레벨에서 강제"),
    (1, "클라(web/mobile) → Next.js/Edge Function → Supabase RLS → DB"),
    (1, "권한 검증을 API 코드가 아닌 PostgreSQL RLS에서 수행 → 우회 불가"),
    (0, "RLS 접근 주체 판별 함수 (3종)"),
    (1, "is_guardian(): guardian_persons 매핑으로 보호자 확인"),
    (1, "is_self(): person_accounts로 당사자 본인 확인"),
    (1, "has_permission(domain, min_level): 분야·수준·유효기간 검증"),
    (0, "모노레포 & 환경 분리"),
    (1, "pnpm workspaces: shared(타입)·api-client(쿼리훅)·validation(Zod) 공유"),
    (1, ".env.{dev,stg,prod} 3환경 분리 · 비밀키는 환경변수만(커밋 금지)"),
], two_col=True)

slide_table("API", "API 인덱스 — 73 엔드포인트 / 13 리소스 그룹",
    ["그룹", "수", "그룹", "수"],
    [
        ["인증 Auth", "11", "동의 Consents", "5"],
        ["사용자 Users", "7", "고유식별 Secure-Id", "2"],
        ["당사자 Persons", "8", "기록 Records", "14"],
        ["매핑 Guardian/Account", "10", "자기표현 Self-Expr", "8"],
        ["권한 Permissions", "6", "파일 Files", "5"],
        ["타임라인·이정표", "8", "인수인계 Handover", "7"],
        ["알림 Notification", "10", "접근로그 Audit", "2"],
    ],
    [3.4, 1.0, 3.4, 1.0], fontsize=11.5, row_h=0.46,
    note="총 73개 HTTP 엔드포인트(DB 트리거·scheduled fn 등 비-HTTP 제외). Phase 2~11에 매핑")

slide_bullets("Conventions & Errors", "공통 API 규약 & 에러 처리", [
    (0, "응답 봉투 & 페이지네이션"),
    (1, "성공 { data, meta } / 에러 { error: { code, message, status, request_id, fields } }"),
    (1, "Cursor(기본·타임라인/기록/알림) + Offset(소규모). limit 20·최대 100"),
    (0, "에러 코드 (DOMAIN.REASON + HTTP)"),
    (1, "401 UNAUTHORIZED · 403 NOT_PRIMARY_GUARDIAN · 404(비소유 은닉) · 409 · 422 · 429"),
    (1, "Supabase 신호 매핑: UNIQUE(23505)→409 · FK(23503)→422 · RLS 0행→404/403"),
    (0, "재시도·동시성·PII"),
    (1, "부수효과 POST는 Idempotency-Key(24h) · Rate limit + Retry-After"),
    (1, "updated_at 낙관적 잠금(If-Unmodified-Since) · message는 일반 문구"),
    (1, "응급정보·진단·등록번호는 에러 응답·로그에 평문 적재 금지(Sentry PII 마스킹)"),
], two_col=True)

# ===================== PART 9 : 보안 & 거버넌스 =====================
slide_section(9, "보안 & 거버넌스", "RLS 행 수준 보안 · 권한 위자드 · PIPA 개인정보 거버넌스",
              ["RLS 원리와 정책 매트릭스", "권한 부여 위자드 3단계", "PIPA 동의·보관·파기·권리"])

slide_bullets("RLS", "RLS 핵심 원리 — 행 수준 보안 3계층", [
    (0, "1계층 · 접근 주체 판별 (PostgreSQL 함수)"),
    (1, "is_guardian() · is_self() · has_permission(domain, min_level)"),
    (0, "2계층 · 접근 주체 3가지"),
    (1, "보호자(주보호자 is_primary) / 당사자 본인 / 권한자(전문가)"),
    (0, "3계층 · 2축 권한"),
    (1, "ACCESS_LEVEL: read < write < edit < admin"),
    (1, "DOMAIN: 6개 분야 + all"),
    (0, "불변성 강제"),
    (1, "access_logs·permission_logs: UPDATE/DELETE 정책 미생성 → 자동 거부"),
    (1, "모든 SELECT 정책에 deleted_at IS NULL 게이트 결합"),
], two_col=True)

slide_table("RLS Matrix", "RLS 정책 매트릭스 (확정 ✅ / 불변 ❌ / 미정 🟡)",
    ["테이블", "SEL", "INS", "UPD", "DEL", "핵심 규칙"],
    [
        ["records", "✅", "✅", "✅", "✅", "보호자/본인/권한자(domain+기간). write↑ 작성, 보호자만 삭제"],
        ["self_expressions", "✅", "✅", "✅", "🟡", "본인만 INSERT/UPDATE(당일). 삭제는 soft-delete"],
        ["permissions", "✅", "✅", "✅", "✅", "주보호자만 부여/수정/회수"],
        ["access_logs", "✅", "✅", "❌", "❌", "INSERT-only — 불변 강제"],
        ["permission_logs", "✅", "✅", "❌", "❌", "INSERT-only — 불변 강제"],
        ["secure_identifiers", "✅", "✅", "✅", "✅", "마스킹값만 SELECT, 원문 복호화 별도 통제"],
        ["consents", "✅", "✅", "✅", "🟡", "주체·대리인·주보호자. 철회=granted=false 신규행"],
    ],
    [3.0, 0.7, 0.7, 0.7, 0.7, 6.0], fontsize=10.5, row_h=0.5, accent_first=True,
    note="persons·users·guardian_persons 등 6개 보조 테이블의 쓰기 정책은 구현 단계 확정 대상(TBD)")

slide_table("Wizard", "권한 부여 위자드 — read/write/edit 3단계 (admin 위임 불가)",
    ["단계", "권한", "가능한 작업", "제약", "대상"],
    [
        ["Step 1", "read", "조회·타임라인·자기표현 열람", "작성·수정 불가", "열람/모니터링 전문가"],
        ["Step 2", "write", "Step1 + 새 기록 작성", "기존 기록 수정 불가", "신입 전문가·협력기관"],
        ["Step 3", "edit", "Step2 + 기존 기록 수정", "admin 미포함", "경력·담당 전문가"],
        ["(미노출)", "admin", "모든 권한자 관리·접근통제 설정", "위임 불가·양도 불가", "주보호자 전용"],
    ],
    [1.3, 1.2, 4.3, 2.6, 2.6], fontsize=11, row_h=0.6,
    note="기간 CHECK: valid_from ≤ valid_until. 만료 7일 전 알림·만료 시 scheduled fn으로 is_active=false 자동 회수")

slide_bullets("Privacy", "개인정보·데이터 거버넌스 (PIPA 준거)", [
    (0, "수집 인벤토리 — 민감도 3단계"),
    (1, "일반 / 민감정보(장애·건강·자기표현) / 고유식별정보(등록번호·증명서번호)"),
    (0, "안전성 확보조치"),
    (1, "RLS(접근통제)·고유식별 암호화 분리·불변 감사 로그·presigned URL"),
    (0, "정보주체 권리 (§35~37)"),
    (1, "열람·정정/삭제·처리정지·동의철회·개인정보 이동(전송)"),
    (1, "미성년·피후견 당사자는 법정대리인이 대리 행사"),
    (0, "처리방침 14항목 · 처리위탁 고지"),
    (1, "Supabase·Resend·Vercel·FCM·Sentry — 국외이전 고지·동의 필요"),
], two_col=True)

slide_table("Consent", "동의 체계 — 필수/선택 분리 (PIPA §22⑤ 일괄동의 금지)",
    ["동의 항목", "구분", "근거", "비고"],
    [
        ["서비스 이용약관", "필수", "—", "분리 체크박스"],
        ["개인정보 수집·이용(필수)", "필수", "§15", "이름·생년월일 등 기본"],
        ["민감정보 (장애·건강)", "별도 필수", "§23", "동의 없는 처리 금지"],
        ["고유식별정보 (등록·증명번호)", "별도 필수", "§24", "암호화 의무"],
        ["제3자 제공/처리위탁 고지", "고지·동의", "§26·§28-8", "국외이전 포함"],
        ["마케팅·부가서비스 알림", "선택", "—", "동의자 한정"],
    ],
    [3.6, 1.6, 1.4, 3.4], fontsize=11, row_h=0.5,
    note="대리동의(on_behalf)·성년 도달 시 본인 동의 재취득·policy_version 저장으로 재동의 대상 판별")

slide_table("Retention", "보관기간 & 파기 정책 (권고값 — 법무 확정 대상)",
    ["데이터군", "권고 보유기간", "파기 방식"],
    [
        ["계정·프로필", "탈퇴 후 즉시~5일", "soft-delete → hard-delete"],
        ["접속기록 (access_logs)", "1년 (민감 처리 시 2년)", "service_role 배치"],
        ["권한이력 (permission_logs)", "1~2년", "service_role 배치"],
        ["동의이력 (consents)", "5년 (계약 종료 후)", "soft-delete (append 지향)"],
        ["고유식별정보 (secure_identifiers)", "목적 종료 시 즉시 파기", "hard-delete"],
        ["생애기록 (records/self_expr)", "보유목적 존속 기간", "soft-delete → hard-delete"],
    ],
    [3.8, 4.0, 4.0], fontsize=11, row_h=0.5,
    note="2계층 파기: 사용자 경로는 불변(변조 방지), 시스템 배치(service_role)만 법정 보유기간 경과분 파기")

slide_bullets("Encryption", "고유식별정보 암호화 — 마스킹(표시) vs 암호화(저장)", [
    (0, "분리 저장 구조 (secure_identifiers)"),
    (1, "encrypted_value (BYTEA, 암호화 원문) — 평문 저장 금지"),
    (1, "value_masked (\"123-45-****\") — 표시 전용"),
    (1, "encryption_ref — Vault/KMS 키 식별자 (키 회전 대응)"),
    (0, "기록에서의 참조"),
    (1, "records.content에는 secure_identifier_id 참조 + 마스킹값만 잔류"),
    (1, "타임라인·카드 등 일반 화면은 항상 마스킹값만 노출"),
    (0, "복호화 통제"),
    (1, "권한자·보호자 한정 + service_role/Edge Function에서만 복호화"),
    (1, "복호화 1건마다 access_logs 기록 (사후 추적)"),
], note="암호화 도구: 1차 Supabase Vault → 2차 pgcrypto+KMS 봉투암호화 (확정 대상)", two_col=True)

# ===================== PART 10 : 워크플로우 =====================
slide_section(10, "워크플로우", "역할별 · 기능별 핵심 흐름과 DB 작업",
              ["보호자·당사자 핵심 흐름", "전문가 4역할 기록·인계", "온보딩·권한·인계·알림"])

slide_bullets("Role flow", "역할별 워크플로우 ① 보호자 · 당사자", [
    (0, "보호자 (Guardian) — 플랫폼 관리 주체"),
    (1, "당사자 등록(9스텝): 가입·동의 → 기본정보 → 대리/민감/고유식별 동의 → 응급정보"),
    (1, "권한 부여: 대상 선택 → 분야 → 수준 → 기간 → permissions UPSERT + log"),
    (1, "권한 회수: 직접(is_active=false) 또는 자동 만료(scheduler, expired)"),
    (1, "접근 로그 확인: 기간·이해관계자·액션 필터 → 의심 시 회수/메모"),
    (0, "당사자 (Person) — 자기표현 + 열람"),
    (1, "최초: 초대 코드 → PIN/생체 → 동의 주체 판정 → 접근성 설정 → 튜토리얼"),
    (1, "자기표현(매일): 기분→식사→활동→몸상태→저장(self_expressions)"),
    (1, "기록 열람: 분야 색상 카드 → 요약(쉬운 언어) → access_logs(view) 자동"),
], two_col=True)

slide_bullets("Role flow", "역할별 워크플로우 ② 전문가 4역할", [
    (0, "활동지원사 (Supporter) — 일상"),
    (1, "활동지원 일지(DAI-002): 서비스 → 활동내역 → 식사/건강 → 특이/사고 → 인계 → 제출"),
    (1, "실서비스 시간 자동 계산 · 임시저장(is_draft)"),
    (0, "특수교사 (Teacher) — 교육"),
    (1, "IEP(EDU-001): 회의정보 → 현재수준 → 연간/단기목표 → 지원 → (전환계획)"),
    (1, "IEP 중간점검(EDU-003): 목표별 진행률·달성상태·근거"),
    (0, "사회복지사 (Social Worker) — 복지·전환"),
    (1, "ISP(WEL-004): 현황 → 강점 → 필요영역 → 희망 → 영역별 계획 → 연계"),
    (0, "치료사 (Therapist) — 의료"),
    (1, "치료계획서(MED-005) → 회기 일지(MED-006): 활동·반응수준·목표진행"),
], two_col=True)

slide_bullets("Feature flow", "기능 워크플로우 ① 온보딩·동의·권한", [
    (0, "회원가입 / 초대 수락"),
    (1, "역할 분기: 보호자(당사자 등록) / 전문가(초대 코드) / 당사자(보호자 승인)"),
    (1, "초대 토큰 24시간 → 수락 시 계정 생성·연결 → permissions INSERT"),
    (0, "동의 워크플로우 (PIPA)"),
    (1, "필수(약관·개인정보) / 선택(마케팅) / 별도(민감·고유식별) 분리"),
    (1, "동의 주체: 성인 본인 / 14세 미만·피후견(대리) / 14세↑ 미성년(확인)"),
    (1, "consents 유형별 분리 INSERT + policy_version"),
    (0, "권한 부여/회수"),
    (1, "permissions UPSERT → permission_logs → 대상자 알림"),
    (1, "회수 즉시 RLS로 접근 차단 (DB 레벨)"),
], two_col=True)

slide_bullets("Feature flow", "기능 워크플로우 ② 기록·인계·알림·전환기", [
    (0, "기록 작성 공통"),
    (1, "RLS 권한 검증 → 템플릿(JSONB)/자유형식 → 파일첨부 → 생애주기 자동계산"),
    (1, "임시저장/제출 → records INSERT + access_logs(create) + 관련자 알림"),
    (0, "인수인계 (Handover)"),
    (1, "생성: 분야·기간·새담당자 → 요약·중요기록 → handovers INSERT → 후임자 알림"),
    (1, "수신: 문서 열람 → 확인 서명(is_confirmed=true) → 양측 알림"),
    (0, "알림 (Notification)"),
    (1, "트리거: 새 기록·권한변경·인계·이정표 → notifications → Realtime/FCM"),
    (0, "성인 전환기"),
    (1, "19세 도래: 특수교사 종료 → 후견 여부 확인 → 미개시 시 본인 동의 재취득"),
], two_col=True)

# ===================== PART 11 : 품질 & 프로젝트 관리 =====================
slide_section(11, "품질 & 프로젝트 관리", "테스트 전략 · WBS 402작업 · 일정 · 팀 배정",
              ["테스트 피라미드와 CI 게이트", "WBS 20 Phase 로드맵", "담당자 배정·GitHub 자산"])

slide_bullets("Test", "테스트 전략 — 피라미드 & 커버리지", [
    (0, "테스트 피라미드"),
    (1, "단위 60~70% (Vitest/Jest) — RHF+Zod 검증·분기 로직"),
    (1, "통합 20~30% (Supertest·pgTAP) — API↔DB, RLS 이중 검증"),
    (1, "E2E 5~10% (Playwright·Detox) — 5개 핵심 플로우"),
    (0, "커버리지 목표 (CI 게이트 강제)"),
    (1, "전역 핵심 ≥70% · 인증·권한 ≥90%"),
    (1, "RLS 확정 정책 100% · CRUD ≥80% · 응급/민감파일 ≥90%"),
    (0, "테스트 내재화 순서"),
    (1, "Phase 0에 인프라(Vitest·Playwright·pgTAP)+CI 먼저 → 구현과 동시"),
    (1, "Phase 11.5 백엔드 통합 체크포인트 [게이트] 통과 후 프론트 진입"),
], two_col=True)

slide_table("CI Gate", "E2E 핵심 시나리오 & CI 게이트",
    ["E2E 시나리오", "검증", "CI 단계", "차단"],
    [
        ["E1 가입→등록→권한부여", "역할분기·매핑·UPSERT", "1. Lint·Type", "🔴"],
        ["E2 기록작성→권한자조회", "RLS write·access_logs", "2. 단위(커버리지 70%)", "🔴"],
        ["E3 자기표현→보호자알림", "본인 INSERT·당일수정", "3. DB/RLS pgTAP", "🔴"],
        ["E4 인계생성→후임확인", "4스텝·is_confirmed", "4. API 통합 Supertest", "🔴"],
        ["E5 권한회수→즉시차단", "RLS 즉시차단·자동회수", "5. E2E(야간/릴리스)", "🟠"],
        ["—", "—", "6. 스테이징 마이그레이션 회귀", "🔴"],
        ["—", "—", "7. 모바일 빌드(Detox·EAS)", "🔴"],
    ],
    [4.0, 3.4, 3.4, 0.9], fontsize=10.5, row_h=0.5, accent_first=True,
    note="단위·통합·DB는 PR마다 차단(🔴), E2E는 야간 회귀(🟠). 배포 전 마이그레이션·모바일 빌드 게이트")

slide_kpis("WBS", "프로젝트 규모 (WBS v1.1)", [
    ("402", "작업", GREEN_700),
    ("665.5", "person-day", GREEN_600),
    ("20", "Phase", GREEN_600),
    ("7", "팀 인원", GREEN_700),
    ("16", "주 (추정)", GREEN_800),
], sub=[
    "20개 Phase + 백엔드 통합 체크포인트(Phase 11.5). MVP(P0)는 전체의 약 96%.",
    "흐름: 셋업 → DB/RLS → 인증 → 권한 → 기록 도메인(병렬) → 디자인시스템 → UI/모바일(병렬) → 보안 → QA → 배포.",
    "W7부터 프론트(Phase 12)와 백엔드(Phase 5)가 병렬 진행되어 일정을 단축한다.",
])

slide_table("Roadmap", "20개 Phase 로드맵 (작업 수 · 공수 · 주담당)",
    ["Phase", "이름", "작업", "공수", "주담당"],
    [
        ["0", "프로젝트 셋업 + CI 기초", "14", "14d", "PL"],
        ["1", "DB 스키마 + RLS", "23", "17d", "PL"],
        ["2", "인증 (Auth)", "13", "18.5d", "Dev-A"],
        ["3", "사용자·당사자·매핑", "25", "25.5d", "Dev-A"],
        ["4", "권한 관리", "18", "25d", "Dev-A"],
        ["5", "기록 (Records)", "57", "98d", "Dev-B"],
        ["6·7", "자기표현 · 파일첨부", "17", "20d", "Dev-B"],
        ["8·9·10", "타임라인 · 인계 · 알림", "40", "45.5d", "Dev-A"],
        ["11·11.5", "접근로그 · 통합 체크포인트", "13", "22d", "PL·PM"],
        ["12", "디자인 시스템", "21", "22d", "Dev-C"],
        ["13·14", "웹 UI 보호자·당사자", "39", "78d", "Dev-C"],
        ["15", "웹 UI 전문가 4역할", "41", "100d", "Dev-D"],
        ["16", "모바일 앱 (RN)", "33", "83.5d", "Dev-E"],
        ["17·18·19", "보안·접근성 · QA · 배포", "48", "96.5d", "PL·PM"],
    ],
    [1.4, 4.4, 1.1, 1.1, 1.4], fontsize=10.5, row_h=0.42,
    note="원자료: docs/08-wbs-v1.1.md (정본 SSOT). 총 402작업 / 665.5 person-day")

slide_table("Team", "담당자 배정 — 7인 부하 분산",
    ["담당", "담당 영역", "Phase", "작업", "공수"],
    [
        ["PM", "QA·테스트 + 통합 체크포인트", "11.5, 18", "20", "56d"],
        ["PL", "셋업·CI·DB·감사·보안·배포", "0,1,11,17,19", "78", "93.5d"],
        ["Dev-A", "백엔드(인증·사용자·권한·타임라인·인계·알림)", "2,3,4,8,9,10", "96", "114.5d"],
        ["Dev-B", "백엔드(기록·자기표현·파일·암호화)", "5,6,7", "74", "118d"],
        ["Dev-C", "웹 UI(디자인시스템·보호자·당사자)", "12,13,14", "60", "100d"],
        ["Dev-D", "웹 UI(전문가 4역할)", "15", "41", "100d"],
        ["Dev-E", "모바일 (React Native)", "16", "33", "83.5d"],
    ],
    [1.2, 5.4, 2.0, 1.0, 1.0], fontsize=11, row_h=0.55,
    note="GitHub 등록 자산: 이슈 58 · 마일스톤 21 · 라벨 25 · Projects 1 (gh CLI 임포트 스크립트 제공)")

# ===================== PART 12 : 현재 상태 & 로드맵 =====================
slide_section(12, "현재 상태 & 로드맵", "어디까지 왔고, 어디로 가는가",
              ["설계 산출물 현황", "구현 로드맵", "온길의 비전"])

slide_kpis("Status", "현재 상태 — 설계 완료 / 구현 착수 전", [
    ("18", "설계 문서", GREEN_700),
    ("96", "와이어프레임 SVG", GREEN_600),
    ("15", "데이터 테이블", GREEN_600),
    ("402", "WBS 작업", GREEN_700),
], sub=[
    "산출물: 설계 문서 18종(docs/01~18) + structure.md, 브랜드 가이드(BI), 와이어프레임 96개.",
    "데이터·API·RLS·개인정보 거버넌스·테스트 전략·에러 규약까지 구현 직전 단계까지 정합화 완료.",
    "다음 단계: Phase 0(프로젝트 셋업 + CI 인프라)부터 구현 착수.",
])

slide_bullets("Roadmap", "개발 로드맵 — 구현 흐름", [
    (0, "기반 구축 (W1–W4)"),
    (1, "Phase 0 셋업·CI 인프라 → Phase 1 DB 스키마 + RLS 정책"),
    (0, "핵심 도메인 (W4–W13)"),
    (1, "인증 → 권한 → 기록/자기표현/파일/타임라인/인계/알림/접근로그 (병렬)"),
    (1, "Phase 11.5 백엔드 통합 체크포인트 [게이트]"),
    (0, "UI & 모바일 (W4–W15)"),
    (1, "디자인 시스템 → 웹 UI(보호자·당사자·전문가) → 모바일 앱(RN)"),
    (0, "마무리 (W13–W16)"),
    (1, "SEO·보안·접근성 → QA·E2E → CI/CD·배포·운영"),
], note="MVP(P0) 우선 → P1(OAuth·전환기 처리 등) → P2(다국어 등) 순으로 확장", two_col=True)

# 비전
s = prs.slides.add_slide(BLANK)
bg = rect(s, 0, 0, EMU_W, EMU_H, GREEN_800); gradient(bg, GREEN_900, GREEN_700, 60)
rect(s, 0, 0, EMU_W, Inches(0.16), AMBER)
flow_motif(s, 6.5, GREEN_200, GREEN_600, dark=True)
textbox(s, Inches(0.9), Inches(1.4), Inches(11.5), Inches(0.5),
        [{"text": "VISION", "size": 14, "color": GREEN_200, "bold": True}])
textbox(s, Inches(0.85), Inches(1.9), Inches(11.6), Inches(2.0),
        [{"text": "흩어진 기록을 잇고,", "size": 40, "color": WHITE, "bold": True, "space_after": 6},
         {"text": "당사자의 삶을 온전히 담는다", "size": 40, "color": WHITE, "bold": True}])
textbox(s, Inches(0.9), Inches(4.15), Inches(11.5), Inches(1.2),
        [{"text": "기록의 단절을 끝내고, 보호자가 신뢰 속에서 권한을 통제하며,",
          "size": 16, "color": GREEN_100, "space_after": 4},
         {"text": "당사자가 스스로를 표현하는 — 생애전주기 기록 플랫폼.",
          "size": 16, "color": GREEN_100}])
rect(s, Inches(0.92), Inches(5.55), Inches(0.5), Pt(4), AMBER)
textbox(s, Inches(0.9), Inches(5.75), Inches(11.5), Inches(0.8),
        [{"text": "온길  ·  내 삶의 모든 길이 여기 있습니다", "size": 22, "color": AMBER, "bold": True}])
footer(s, dark=True)

# 부록
slide_table("Appendix", "설계 문서 인덱스 (근거 자료)",
    ["문서", "내용", "문서", "내용"],
    [
        ["01 record-matrix", "생애주기 매트릭스", "10 tech-stack", "기술 스택 결정"],
        ["02 data-spec", "테이블·JSONB·Enum", "11 screen-inventory", "화면 인벤토리 96"],
        ["03 erd", "ERD·관계", "12 api-index", "API 73 엔드포인트"],
        ["04 workflows-user", "역할별 워크플로우", "13 rls-policy", "RLS 정책 매트릭스"],
        ["05 workflows-feature", "기능별 워크플로우", "14 accessibility", "접근성 체크리스트"],
        ["06 information-arch", "IA·사이트맵·플로우", "15 migration-order", "마이그레이션 순서"],
        ["07 design-system", "컬러·타이포·컴포넌트", "16 privacy", "개인정보 거버넌스"],
        ["08 wbs-v1.1", "WBS 402작업(정본)", "17 test-strategy", "테스트 전략"],
        ["09 wbs-github", "GitHub 등록 가이드", "18 error-handling", "에러·공통 API 규약"],
    ],
    [2.8, 3.2, 2.8, 3.0], fontsize=10.5, row_h=0.44,
    note="브랜드 SSOT: docs/BI/ONGIL_Brand_Guide.html · 폴더구조: docs/structure.md")

import os
out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "ONGIL_presentation.pptx")
prs.save(out)
print(f"OK slides={len(prs.slides._sldIdLst)} -> {out}")
