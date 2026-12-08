# Kiểu dòng dùng chung cho video danh sách (listvid). make(style, C) -> (prepare, draw_row)
# C: dict màu: text, num, badge (list), badge_fg, accent
import re
from lib import F
def _split(s):
    """'Tuần 3 → việc' -> ('T3','việc'); 'Thứ 2 → ...' -> ('T2', ...); 'Chủ nhật → ...' -> ('CN', ...)"""
    if '→' in s:
        a, b = [x.strip() for x in s.split('→', 1)]
        m = re.match(r'(Tuần|Thứ)\s*(\d+)', a)
        if m: return (('T' if m.group(1) == 'Tuần' else 'T') + m.group(2), b)
        if a.lower().startswith('chủ nhật'): return ('CN', b)
        return (None, s)
    return (None, s)
def _wrap(t, f, w):
    out, cur = [], ''
    toks = [x + (' ·' if i < len(t.split(' · ')) - 1 else '') for i, x in enumerate(t.split(' · '))] if ' · ' in t else t.split(' ')
    for wd in toks:
        tt = (cur + ' ' + wd).strip()
        if f.getlength(tt) <= w or not cur: cur = tt
        else: out.append(cur); cur = wd
    out.append(cur); return out
def make(style, C, weight='Bold', wrap=False):
    def prepare(items, clip, pw):
        texts = [_split(s)[1] for _, s in items]
        hi = 46 if clip else 54
        for sz in range(hi, 25, -1):
            f = F(weight, sz)
            if wrap and max(len(_wrap(t, f, pw - 250)) for t in texts) <= 2: return f
            if max(f.getlength(t) for t in texts) <= pw - 250: return f
        return F(weight, 26)
    def draw_row(R, dr, it, j, rowh, clip, c, f):
        n, s = it; lab, txt = _split(s); lab = lab or str(n); cy = rowh / 2
        bc = C['badge'][j % len(C['badge'])]; fl = F('Black', 30 if len(lab) <= 2 else 26)
        if style == 'circle':
            dr.ellipse([40, cy - 32, 104, cy + 32], fill=bc + (255,))
        elif style == 'box':
            dr.rectangle([38, cy - 32, 106, cy + 32], fill=bc + (255,))
        elif style == 'note':
            dr.rectangle([44, cy - 30, 112, cy + 36], fill=C['text'] + (255,)); dr.rectangle([36, cy - 38, 104, cy + 28], fill=bc + (255,))
        elif style == 'stamp':
            x0, y0, x1, y1 = 38, cy - 32, 108, cy + 32
            dr.rectangle([x0, y0, x1, y1], fill=bc + (255,))
            for xx in range(x0, x1 + 1, 9):
                dr.ellipse([xx - 3, y0 - 3, xx + 3, y0 + 3], fill=(0, 0, 0, 0)); dr.ellipse([xx - 3, y1 - 3, xx + 3, y1 + 3], fill=(0, 0, 0, 0))
            dr.rectangle([x0 + 6, y0 + 6, x1 - 6, y1 - 6], outline=C['accent'] + (255,), width=2)
        elif style == 'calendar':
            dr.rounded_rectangle([34, cy - 34, 112, cy + 36], 10, fill=(255, 255, 255, 255), outline=bc + (255,), width=3)
            dr.rectangle([34, cy - 34, 112, cy - 16], fill=bc + (255,))
            for xx in (54, 92): dr.ellipse([xx - 5, cy - 42, xx + 5, cy - 30], fill=C['text'] + (255,))
        elif style == 'swatch':
            dr.rounded_rectangle([30, 10, 112, rowh - 14], 12, fill=bc + (255,))
        elif style == 'lens':
            dr.ellipse([40, cy - 30, 100, cy + 30], outline=bc + (255,), width=7); dr.line([(94, cy + 24), (114, cy + 44)], fill=bc + (255,), width=9)
        tc = C.get('badge_fg', C['text'])
        if style == 'calendar': dr.text((73, cy + 10), lab, font=fl, fill=bc, anchor='mm')
        elif style == 'swatch': dr.text((71, rowh / 2 - 2), lab, font=fl, fill=tc, anchor='mm')
        elif style == 'lens': dr.text((70, cy), lab, font=F('Black', 24), fill=C['text'], anchor='mm')
        elif style == 'note': dr.text((70, cy - 5), lab, font=fl, fill=tc, anchor='mm')
        else: dr.text(((40 + 104) / 2 + (1 if style == 'box' else 0), cy), lab, font=fl, fill=tc, anchor='mm')
        lines = _wrap(txt, f, R.width - 210) if wrap else [txt]
        lh = f.size * 1.15; y0 = cy - lh * (len(lines) - 1) / 2
        for k, ln in enumerate(lines): dr.text((140, y0 + k * lh + f.size * 0.36), ln, font=f, fill=C['text'], anchor='ls')
    return prepare, draw_row
