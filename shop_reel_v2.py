"""쇼핑 릴스 화면 v2(2026-12-30): 배경 영상 + 큰 상품 사진 + 숫자 막대. shop_make.py 가 만든 릴스 모듈에서 호출한다.
장면 kind: photo(head, pids, labels) · split(head, L, R) · big(head, note, lines 또는 bars) · cta
배경 영상은 <폴더>/broll.mp4(Pexels, shop_make.py 가 내려받음). 없으면 남색 배경."""
import glob, math, os, subprocess
from PIL import Image, ImageDraw
from shop_anim import load_font, ease, pop, c

W, H, FPS = 1080, 1920, 30
NAVY, CARD, YEL, INK, SUB = (16, 24, 43), (255, 255, 255), (255, 210, 70), (27, 42, 74), (205, 212, 228)
COL = [(30, 160, 100), (52, 110, 200)]   # 상품 1·2 색(어느 쪽이 나쁘다는 뜻이 없게 빨강은 쓰지 않음)
RED = (235, 72, 60)                       # 위험 수치 막대 전용


def font(s):
    return load_font('extrabold', s)


def text(d, xy, t, size, fill=CARD, maxw=1000, stroke=0):
    while size > 30 and d.textlength(t, font=font(size)) > maxw:
        size -= 2
    d.text(xy, t, font=font(size), fill=fill, anchor='mm', stroke_width=stroke, stroke_fill=(0, 0, 0))


def card(im, src, box, zoom=1.0):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    r = min(w / src.width, h / src.height) * zoom
    p = src.resize((max(1, int(src.width * r)), max(1, int(src.height * r))), Image.BILINEAR)
    box_im = Image.new('RGB', (w, h), CARD)
    box_im.paste(p, ((w - p.width) // 2, (h - p.height) // 2))
    m = Image.new('L', (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], 36, fill=255)
    im.paste(box_im, (x0, y0), m)


def tag(d, x, y, t, col, size=56):
    w = d.textlength(t, font=font(size)) + 56
    d.rounded_rectangle([x, y, x + w, y + size + 34], 24, fill=col)
    d.text((x + w / 2, y + (size + 34) / 2), t, font=font(size), fill=INK if col == YEL else CARD, anchor='mm')


def make(folder, scenes):
    first = next(s for s in scenes if s['kind'] == 'photo')
    pids, labels = first['pids'], first['labels']
    photos = [Image.open(f'{folder}/raw_{p}.jpg').convert('RGB') for p in pids]
    split_label = [s.rsplit(' ', 1) if ' ' in s else [s, ''] for s in labels]
    cache = {}

    def broll(work, t):
        if 'frames' not in cache:
            src, out = f'{folder}/broll.mp4', os.path.join(work, 'broll')
            cache['frames'] = []
            if os.path.exists(src):
                os.makedirs(out, exist_ok=True)
                subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-vf',
                                f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS}',
                                os.path.join(out, '%04d.jpg')], check=True)
                cache['frames'] = sorted(glob.glob(os.path.join(out, '*.jpg')))
        fr = cache['frames']
        if not fr:
            return Image.new('RGB', (W, H), NAVY)
        k = int(t * FPS) % max(1, 2 * len(fr) - 2)   # 앞뒤로 반복해 끊김 없이
        return Image.open(fr[k if k < len(fr) else 2 * len(fr) - 2 - k]).convert('RGB')

    def dimmed(work, t, a):
        return Image.blend(broll(work, t), Image.new('RGB', (W, H), NAVY), a)

    def render(sc, i, p, t, t01, work):
        kind = sc['kind']
        n = len(photos)
        if kind == 'photo':
            intro = t < 1.6
            im = dimmed(work, t, 0.2 if intro else 0.82)
            d = ImageDraw.Draw(im)
            d.rounded_rectangle([30, 90, W - 30, 220], 40, fill=NAVY)
            text(d, (W / 2, 155), sc['head'], 80, YEL, 960)
            for k, src in enumerate(photos[:2]):
                lab, price = split_label[k]
                if intro:   # 배경 장면이 보이도록 사진은 아래에 나란히
                    x = 300 if n == 1 else 50 + k * 500
                    card(im, src, (x, 760, x + 480, 1180), 1.0 + 0.05 * t)
                    d = ImageDraw.Draw(im)
                    tag(d, x + 16, 1140, price or lab, COL[k], 52)
                else:
                    y = 260 + k * 490
                    card(im, src, (60, y, 1020, y + (900 if n == 1 else 460)), 1.0 + 0.03 * (t - 1.6))
                    d = ImageDraw.Draw(im)
                    tag(d, 80, y + 20, lab, INK, 46)
                    tag(d, 640, y + (790 if n == 1 else 350), price, COL[k], 60)
        elif kind == 'split':
            k = 1 if (t01 >= 0.5 and n > 1) else 0
            side = sc['R'] if k else sc['L']
            lt = max(0.0, t01 - 0.5 * k) * 2
            im = dimmed(work, t, 0.82)
            d = ImageDraw.Draw(im)
            text(d, (W / 2, 150), sc['head'], 84, YEL)
            card(im, photos[k], (60, 250, 1020, 1030), 1.0 + 0.08 * lt)
            d = ImageDraw.Draw(im)
            tag(d, 80, 270, f"{side['name']} {side['price']}", INK, 48)
            e = pop(min(1, (lt - 0.12) / 0.2)) if lt > 0.12 else 0
            if e > 0.05:
                d.rounded_rectangle([540 - 460 * e, 1060, 540 + 460 * e, 1220], 40, fill=COL[k])
                if e > 0.9:
                    text(d, (540, 1140), side['sub'], 70, CARD, 860)
        elif kind == 'big':
            im = dimmed(work, t, 0.82)
            d = ImageDraw.Draw(im)
            text(d, (W / 2, 150), sc['head'], 80, YEL)
            if sc.get('bars'):   # [[이름, 값, 단위, 위험(0/1)], ...]
                text(d, (W / 2, 250), sc.get('note', ''), 36, SUB)
                top = max(b[1] for b in sc['bars'])
                xs = [300, 780] if len(sc['bars']) == 2 else [200, 540, 880]
                for k, (lab, val, unit, bad) in enumerate(sc['bars'][:3]):
                    x, q = xs[k], ease(max(0, min(1, (t - 0.1 - 0.6 * k) / 1.2)))
                    hh = int(640 * val / top * q)
                    d.rounded_rectangle([x - 130, 470, x + 130, 1110], 30, fill=(35, 46, 74))
                    if hh > 40:
                        d.rounded_rectangle([x - 130, 1110 - hh, x + 130, 1110], 30, fill=RED if bad else COL[0])
                    text(d, (x, 1110 - hh - 70), f'{int(val * q):,}{unit}', 104, CARD, 300, stroke=3)
                    text(d, (x, 1170), lab, 56, CARD, 300)
            else:
                for k, src in enumerate(photos[:2]):
                    x = 305 if n == 1 else 60 + k * 490
                    card(im, src, (x, 250, x + 470, 720), 1.0 + 0.05 * t01)
                d = ImageDraw.Draw(im)
                for k, line in enumerate(sc.get('lines', [])[:3]):
                    e = ease(t / 0.4 - k * 0.8)
                    if e > 0:
                        x, y = int((1 - e) * 1000), 780 + k * 160
                        d.rounded_rectangle([60 + x, y, 1020 + x, y + 130], 34, fill=CARD)
                        text(d, (540 + x, y + 65), line, 60, INK, 900)
        else:   # cta
            im = dimmed(work, t, 0.82)
            d = ImageDraw.Draw(im)
            text(d, (540, 200), sc['title'], 80, YEL)
            for k, src in enumerate(photos[:2]):
                x = 305 if n == 1 else 60 + k * 490
                card(im, src, (x, 330, x + 470, 800), 1.0 + 0.05 * t01)
            d = ImageDraw.Draw(im)
            for k in range(min(2, n)):
                tag(d, 390 if n == 1 else 120 + k * 500, 720, split_label[k][1] or split_label[k][0], COL[k], 54)
            bob = int(14 * math.sin(t * 6))
            d.rounded_rectangle([90, 900 + bob, 990, 1090 + bob], 95, fill=YEL)
            text(d, (540, 995 + bob), sc['head'], 72, INK, 840)
            text(d, (540, 1180), sc.get('note', ''), 36, SUB)
        d = ImageDraw.Draw(im)
        d.text((W // 2, 1450), '광고 · 가격 정보 정리용 · 제휴 수수료를 받을 수 있음', font=load_font('bold', 32), fill=SUB, anchor='mm', stroke_width=3, stroke_fill=NAVY)
        return im

    return render
