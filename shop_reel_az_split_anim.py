#!/usr/bin/env python3
"""다이소 아이젠 릴스 분할비교형(2027-01-01): shop_make.py 가 spec.json 으로 생성.
SHOP_VOICE / SHOP_OUT / SHOP_PREVIEW"""
import os, sys
sys.stdout.reconfigure(encoding='utf-8')
os.environ.setdefault('SHOP_TEMPO', '1.5')   # 장면 3초 안팎(참고 영상 컷 속도)
import shop_anim as A
from shop_anim import *

IMG = 'blog_images/shop_2027-01-01_다이소아이젠'
OUT = os.environ.get('SHOP_OUT') or f'{IMG}/reel_az_split.mp4'
BG = '01_아이젠_대표이미지.jpg'
SCENES = [
    {'kind': 'photo', 'head': '3,000원 vs 9,900원', 'pids': [9161317197], 'labels': ['사이즈형 10핀 9,900원'], 'say': '다이소 아이젠, 3,000원이면 충분할까요? 신발부터 보세요.'},
    {'kind': 'big', 'title': '가격과 핀 수', 'head': '6,900원 차이', 'note': '다이소몰·쿠팡 2027-01-01 조회', 'bars': [['다이소 5핀', 3000, '원', 0], ['10핀', 9900, '원', 0]], 'say': '다이소는 앞코에 핀이 다섯 개이고 이백삼십에서 이백팔십까지예요. 십 핀 제품은 사이즈를 골라요.'},
    {'kind': 'big', 'title': '고르는 기준', 'head': '내 경우는 어느 쪽?', 'note': '', 'lines': ['280 넘으면 → 사이즈형', '앞뒤 핀 → 10핀', '등산용 → 다이소는 아님'], 'say': '다이소 포장에는 등산용으로 쓰지 말라고 적혀 있고, 아이 신발에서 벗겨졌다는 후기도 있었어요.'},
    {'kind': 'cta', 'title': '전체 비교는 블로그에', 'head': '프로필 링크 → 블로그', 'note': '직접 써본 후기 아님 · 쿠팡 파트너스 수수료', 'say': '전체 비교는 프로필 링크의 블로그에 있어요. 그 전에,'},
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


import shop_reel_v2
render = shop_reel_v2.make(IMG, SCENES)


if __name__ == '__main__':
    A.run(SCENES, render, OUT, preview=bool(os.environ.get('SHOP_PREVIEW')))
