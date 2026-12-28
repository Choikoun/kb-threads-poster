#!/usr/bin/env python3
"""충전식 손난로 릴스 분할비교형(2026-12-28): shop_make.py 가 spec.json 으로 생성.
SHOP_VOICE / SHOP_OUT / SHOP_PREVIEW"""
import os, sys
sys.stdout.reconfigure(encoding='utf-8')
os.environ.setdefault('SHOP_TEMPO', '1.5')   # 장면 3초 안팎(참고 영상 컷 속도)
import shop_anim as A
from shop_anim import *

IMG = 'blog_images/shop_2026-12-28_충전식손난로'
OUT = os.environ.get('SHOP_OUT') or f'{IMG}/reel_hw_split.mp4'
BG = '01_손난로_대표이미지.jpg'
SCENES = [
    {'kind': 'photo', 'head': '손난로 9천원 vs 2만4천원', 'pids': [9284687817, 9121607800], 'labels': ['스피디 8,990원', '카프 24,400원'], 'say': '충전식 손난로, 구천 원과 이만사천 원.'},
    {'kind': 'split', 'title': '충전식 손난로', 'head': '용량 5200 vs 10000', 'note': '쿠팡 · 2026-12-28 조회', 'L': {'name': '스피디', 'price': '8,990원', 'sub': '130g', 'win': True}, 'R': {'name': '카프', 'price': '24,400원', 'sub': '176g · 잔량 표시', 'bad': False}, 'say': '용량은 거의 두 배, 무게는 사십육 그램 더 나가요.'},
    {'kind': 'big', 'title': '5200mAh 안내 시간', 'head': '7시간은 1단계 기준', 'note': '구매자가 적은 안내 시간', 'lines': ['1단계 약 7시간', '2단계 약 5시간', '3단계 약 4시간'], 'say': '작은 쪽 일곱 시간은 가장 낮은 온도 기준이에요. 제일 뜨겁게 켜면 네 시간쯤이에요.'},
    {'kind': 'cta', 'title': '전체 비교는 블로그에', 'head': '프로필 링크 → 블로그', 'note': '직접 써본 후기 아님 · 쿠팡 파트너스 수수료', 'say': '전체 비교는 프로필 링크의 블로그에 있어요. 그래서 차이가 뭐였냐면,'},
]
_bg = {}


def big_bg():
    if 'b' not in _bg:
        _bg['b'] = A.cover(f'{IMG}/{BG}', 0.62)
    return _bg['b']


def side(im, box, d, e):
    """분할 카드 한 쪽. d: name/price/sub/win/bad/small. e: 등장 진행도"""
    x0, y0, x1, y1 = box
    s = max(0.01, pop(e))
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    w, h = int((x1 - x0) * s), int((y1 - y0) * s)
    dr = ImageDraw.Draw(im)
    win = d.get('win')
    dr.rounded_rectangle([cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2], radius=34, fill=c('#FFFFFF'),
                         outline=c(GREEN) if win else None, width=10 if win else 0)
    if s < 0.9:
        return
    dr.text((cx, y0 + 70), d['name'], font=load_font('bold', 38 if len(d['name']) > 6 else 46), fill=c('#1B2A4A'), anchor='mm')
    size = 58 if d.get('small') else (70 if len(d['price']) <= 7 else 62)
    dr.text((cx, cy - 10), d['price'], font=load_font('extrabold', size), fill=c(GREEN) if win else c('#1B2A4A'), anchor='mm')
    dr.text((cx, cy + 90), d['sub'], font=load_font('bold', 36), fill=c(RED) if d.get('bad') else c('#5B6577'), anchor='mm')
    if win:
        dr.rounded_rectangle([cx - 90, y1 - 120, cx + 90, y1 - 50], radius=30, fill=c(GREEN))
        dr.text((cx, y1 - 85), '더 낮음', font=load_font('extrabold', 36), fill=c('#FFFFFF'), anchor='mm')


def render(sc, i, p, t, t01, work):
    im = A.bg_frame(big_bg(), t01, 1 if i % 2 == 0 else -1)
    pp = 1.0 if i == 0 else p   # 첫 장면은 처음부터 완전히 보이게(첫 화면에 가격)
    A.banner(im, sc['title'], sc['head'], sc.get('note', ''), GOLD if sc['kind'] != 'cta' else RED, pp)
    k = sc['kind']
    if k == 'split':
        e = 1.0 if i == 0 else max(0.0, (t - 0.05) / 0.45)
        side(im, [50, 610, 525, 1180], sc['L'], e)
        side(im, [555, 610, 1030, 1180], sc['R'], e if i == 0 else max(0.0, (t - 0.2) / 0.45))
    elif k == 'big':
        A.panel(im, [90, 700, A.W - 90, 1100], alpha=225, a=min(1.0, ease(p * 1.5)))
        d = ImageDraw.Draw(im)
        for n, line in enumerate(sc.get('lines', ['배송비를 더한 총액', '용량·지름·원산지', '쿠폰 기한'])):
            ee = ease(p * 1.6 - n * 0.35)
            if ee > 0:
                d.text((A.W // 2, 800 + n * 120), line, font=load_font('extrabold', 58), fill=tuple(int(v * ee + 25 * (1 - ee)) for v in c('#FFFFFF')), anchor='mm')
    else:
        A.bookmark(im, max(0.0, (t - 0.2) / 0.8), t)
    ImageDraw.Draw(im).text((A.W // 2, 1450), '광고 · 가격 정보 정리용 · 제휴 수수료를 받을 수 있음', font=load_font('bold', 32), fill=(230, 233, 242), anchor='mm')
    return im


_render_card = render
_ph = {}


def render(sc, i, p, t, t01, work):
    if sc['kind'] != 'photo':
        return _render_card(sc, i, p, t, t01, work)
    n = len(sc['pids'])
    k = min(n - 1, int(t01 * n))
    pid, local = sc['pids'][k], t01 * n - k
    if pid not in _ph:
        _ph[pid] = Image.open(f'{IMG}/raw_{pid}.jpg').convert('RGB').resize((1080, 1080), Image.LANCZOS)
    side_ = int(1080 / (1.0 + 0.14 * local))
    off = (1080 - side_) // 2
    im = Image.new('RGB', (A.W, A.H), c('#10182B'))
    im.paste(_ph[pid].resize((1080, 1080), Image.BILINEAR, box=(off, off, off + side_, off + side_)), (0, 200))
    d = ImageDraw.Draw(im)
    d.text((A.W // 2, 105), sc['head'], font=load_font('extrabold', 68 if len(sc['head']) <= 14 else 56), fill=c('#FFD27A'), anchor='mm')
    d.rounded_rectangle([40, 230, A.W - 40, 330], radius=24, fill=c('#1B2A4A'))
    d.text((A.W // 2, 280), (f'{k + 1}/{n}  ' if n > 1 else '') + sc['labels'][k], font=load_font('extrabold', 50), fill=c('#FFFFFF'), anchor='mm')
    d.text((A.W // 2, 1450), '광고 · 가격 정보 정리용 · 제휴 수수료를 받을 수 있음', font=load_font('bold', 32), fill=(230, 233, 242), anchor='mm')
    return im


if __name__ == '__main__':
    A.run(SCENES, render, OUT, preview=bool(os.environ.get('SHOP_PREVIEW')))
