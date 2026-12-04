#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news poster (1024x1024 PNG).

One-page Chinese newspaper poster: masthead, lead story, 3x3 grid of the
other nine stories, and a "by the numbers" strip at the foot.
Deterministic: fixed story list, fixed fonts, no network, no randomness.
Run: python3 render.py  -> writes news-image.png next to this file.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 247, 238)
INK = (22, 22, 22)
GREY = (96, 94, 88)
RED = (172, 30, 30)
RULE = (22, 22, 22)
FAINT = (204, 200, 190)

SANS = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
SANS_B = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
SERIF_B = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"
LATIN_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

# (tag, headline, deck)
STORIES = [
    ("头条 · 全球", "中美俄峰会后发表“和平宣言”",
     "三方峰会落幕，联合宣言承诺以对话化解分歧、推动和平。"),
    ("国际", "国际法院裁定缅甸对罗兴亚人实施种族灭绝",
     "海牙法院认定缅甸军方行为构成种族灭绝。"),
    ("气候", "COP31 气候谈判破裂",
     "各方分歧难弥，气候大会无果而终。"),
    ("欧洲", "俄军连续三天空袭乌克兰，基辅商场遇袭 4 人死亡",
     "基辅一商场被击中，4 人死亡。"),
    ("亚洲", "印尼洪灾 811 死、623 失踪",
     "区域合计死亡超 1400 人，搜救仍在继续。"),
    ("气候", "超强厄尔尼诺将持续到 2027 年",
     "世界气象组织警告，极端天气风险将升高。"),
    ("欧洲", "挪威撤换诺贝尔和平奖委员会主席",
     "特朗普称该奖项“高度政治化”。"),
    ("科技", "黄仁勋国会作证承认英伟达 AI 芯片被走私到中国",
     "英伟达 CEO 在美国国会作证时承认走私一事。"),
    ("美洲", "墨西哥抓获大毒枭“El Chapo Isidro”",
     "警方抓获绰号“矮子伊西德罗”的大毒枭。"),
    ("中国", "央行开展 8000 亿元买断式逆回购",
     "中国特化集团获批组建，央企增至 101 家。"),
]

NUMBERS = ("811 人死亡 · 623 人失踪 · 区域合计超 1400 人 · "
           "8000 亿元逆回购 · 央企 101 家 · 厄尔尼诺持续至 2027 年")


def load(path, size):
    # index 2 of the Noto CJK collections is the Simplified Chinese face.
    return ImageFont.truetype(path, size, index=2)


def load_latin(path, size):
    return ImageFont.truetype(path, size)


def _tokens(text):
    """Split into wrap units: one CJK char each, ASCII words kept whole."""
    toks, buf = [], ""
    for ch in text:
        if ch == " ":
            if buf:
                toks.append(buf)
                buf = ""
            toks.append(" ")
        elif ord(ch) < 128 and (ch.isalnum() or ch in "-'"):
            buf += ch
        else:
            if buf:
                toks.append(buf)
                buf = ""
            toks.append(ch)
    if buf:
        toks.append(buf)
    return toks


# Punctuation that must not start a line (Chinese typesetting rule).
NO_LEAD = set("。，、；：！？」』）】”’")


def wrap_chars(draw, text, fnt, max_w):
    """Greedy wrap by token width; never splits a Latin word, and never
    leaves closing punctuation at the start of a line."""
    lines, cur = [], ""
    for tok in _tokens(text):
        if tok == " " and not cur:
            continue
        trial = cur + tok
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur.rstrip())
            cur = tok.lstrip()
    if cur:
        lines.append(cur.rstrip())
    # Pull a character back when a line starts with closing punctuation.
    for i in range(1, len(lines)):
        while lines[i] and lines[i][0] in NO_LEAD and lines[i - 1]:
            lines[i] = lines[i - 1][-1] + lines[i]
            lines[i - 1] = lines[i - 1][:-1]
    return [ln for ln in lines if ln]


def draw():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 42

    # ---- Masthead ----
    f_name = load(SERIF_B, 64)
    d.text((mx, 26), "世界一日", font=f_name, fill=INK)
    f_eng = load_latin(LATIN_B, 17)
    d.text((mx, 104), "THE WORLD IN ONE PAGE", font=f_eng, fill=RED)
    f_date = load(SANS, 18)
    date_cn = "2026年12月4日 星期五"
    dw = d.textlength(date_cn, font=f_date)
    d.text((W - mx - dw, 44), date_cn, font=f_date, fill=INK)
    f_date_en = load_latin(LATIN_B, 14)
    date_en = "FRIDAY, 4 DECEMBER 2026"
    dew = d.textlength(date_en, font=f_date_en)
    d.text((W - mx - dew, 72), date_en, font=f_date_en, fill=GREY)
    d.line([(mx, 146), (W - mx, 146)], fill=RULE, width=3)
    d.line([(mx, 152), (W - mx, 152)], fill=RULE, width=1)

    # ---- Lead story ----
    tag, head, deck = STORIES[0]
    y = 170
    f_tag = load(SANS_B, 15)
    d.text((mx, y), tag, font=f_tag, fill=RED)
    f_lead = load(SANS_B, 36)
    y += 28
    for ln in wrap_chars(d, head, f_lead, W - 2 * mx):
        d.text((mx, y), ln, font=f_lead, fill=INK)
        y += 44
    f_deck = load(SANS, 18)
    for ln in wrap_chars(d, deck, f_deck, W - 2 * mx):
        d.text((mx, y), ln, font=f_deck, fill=GREY)
        y += 26
    y += 14
    d.line([(mx, y), (W - mx, y)], fill=FAINT, width=1)

    # ---- Grid: stories 2..10 (3 x 3) ----
    cols, rows = 3, 3
    gap = 26
    cell_w = (W - 2 * mx - (cols - 1) * gap) // cols
    grid_top = y + 20
    grid_bottom = 906
    cell_h = (grid_bottom - grid_top) // rows
    f_ctag = load(SANS_B, 13)
    f_chead = load(SANS_B, 19)
    f_cdeck = load(SANS, 14)
    pos = 1
    for r in range(rows):
        for c in range(cols):
            x0 = mx + c * (cell_w + gap)
            y0 = grid_top + r * cell_h
            tag, head, deck = STORIES[pos]
            pos += 1
            cy = y0
            d.text((x0, cy), tag, font=f_ctag, fill=RED)
            cy += 22
            for ln in wrap_chars(d, head, f_chead, cell_w)[:3]:
                d.text((x0, cy), ln, font=f_chead, fill=INK)
                cy += 24
            cy += 5
            for ln in wrap_chars(d, deck, f_cdeck, cell_w)[:2]:
                d.text((x0, cy), ln, font=f_cdeck, fill=GREY)
                cy += 19
            if c < cols - 1:
                d.line([(x0 + cell_w + gap // 2, y0 + 4),
                        (x0 + cell_w + gap // 2, y0 + cell_h - 16)],
                       fill=FAINT, width=1)
        if r < rows - 1:
            dy = grid_top + (r + 1) * cell_h - 9
            d.line([(mx, dy), (W - mx, dy)], fill=FAINT, width=1)

    # ---- By the numbers ----
    y = 920
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=2)
    f_num = load(SANS_B, 15)
    d.text((mx, y + 12), NUMBERS, font=f_num, fill=INK)
    f_foot = load(SANS, 13)
    d.text((mx, y + 40),
           "十条新闻，一页纸 —— 2026年12月4日。",
           font=f_foot, fill=GREY)

    img.save("news-image.png", optimize=True)
    print("wrote news-image.png", img.size)


if __name__ == "__main__":
    draw()
