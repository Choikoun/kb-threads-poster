from PIL import Image, ImageDraw
from card_generator import load_font, hex_to_rgb
import os
OUT = 'blog_images/2026-12-14_상속세신고기한'
P = '상속세신고기한'
os.makedirs(OUT, exist_ok=True)
BG = "#F7F5F0"; NAVY = "#1B2A4A"; GOLD = "#B8925A"; GRAY = "#6B7280"; RED = "#B5473A"; GREEN = "#2F7D5D"
W = 1200; c = hex_to_rgb
def canvas(h):
    im = Image.new('RGB', (W, h), c(BG)); return im, ImageDraw.Draw(im)
sub = load_font('bold', 32); body = load_font('regular', 28); small = load_font('regular', 24); big = load_font('extrabold', 40)
def box(d, y, h, col, t1, t2=None, r=None, s=30):
    d.rectangle([90, y, W - 90, y + h], fill=c("#FFFFFF"), outline=c(col), width=4)
    if t2:
        d.text((130, y + h * 0.33), t1, font=load_font('extrabold', s), fill=c(col), anchor='lm')
        d.text((130, y + h * 0.7), t2, font=body, fill=c(NAVY), anchor='lm')
    else:
        d.text((130, y + h // 2), t1, font=load_font('extrabold', s), fill=c(col), anchor='lm')
    if r: d.text((W - 130, y + h // 2), r, font=load_font('extrabold', 38), fill=c(col), anchor='rm')
def cover(fn, l1, l2, l3, foot):
    im, d = canvas(900)
    d.rectangle([0, 0, W, 14], fill=c(GOLD))
    d.text((70, 200), l1, font=load_font('extrabold', 90), fill=c(NAVY))
    d.text((70, 380), l2, font=load_font('extrabold', 66), fill=c(NAVY))
    d.text((70, 490), l3, font=load_font('extrabold', 80), fill=c(GOLD))
    d.text((70, 700), foot, font=sub, fill=c(GRAY))
    im.save(f'{OUT}/{fn}')
def core(fn, items):
    im, d = canvas(800)
    d.text((60, 55), "핵심 정리", font=big, fill=c(NAVY))
    for i, (k, v, col) in enumerate(items):
        d.rectangle([90, 160 + i * 190, W - 90, 160 + i * 190 + 150], fill=c("#FFFFFF"), outline=c(col), width=4)
        d.text((130, 160 + i * 190 + 75), k, font=load_font('extrabold', 44), fill=c(col), anchor='lm')
        d.text((220, 160 + i * 190 + 75), v, font=load_font('bold', 27), fill=c(NAVY), anchor='lm')
    im.save(f'{OUT}/{fn}')

cover(f'01_{P}_대표이미지.png', "상속세", "신고기한", "말일부터 6개월 · 놓치면 가산세 20%", "상속세 및 증여세법 제67조 · 2026.12.14 확인")

im, d = canvas(900)
d.text((60, 55), "신고기한은 언제까지", font=big, fill=c(NAVY))
d.text((60, 120), "상속세 및 증여세법 제67조", font=body, fill=c(GRAY))
box(d, 190, 120, NAVY, "원칙", "상속개시일이 속한 달의 말일부터 6개월", "6개월")
box(d, 330, 120, GOLD, "외국 주소", "피상속인 또는 상속인이 외국에 주소를 둔 경우", "9개월")
box(d, 470, 120, GREEN, "상속인 미확정", "확정된 날부터 30일 안에 상속관계 제출", "30일")
box(d, 610, 120, GRAY, "예시(필자)", "2026년 12월 사망 → 2027년 6월 30일", None)
im.save(f'{OUT}/02_{P}_기한.png')

def pen(fn):
    im, d = canvas(900)
    d.text((60, 55), "신고 여부에 따른 차이", font=big, fill=c(NAVY))
    d.text((60, 120), "상증법 제21조 · 제69조 · 국세기본법 제47조의2", font=body, fill=c(GRAY))
    box(d, 190, 120, GREEN, "기한 안에 신고", "산출세액에서 일정 금액을 뺀 금액의 3% 공제", "3%")
    box(d, 330, 120, RED, "신고하지 않으면", "무신고가산세 (부정행위는 40%)", "20%")
    box(d, 470, 120, GOLD, "공제도 달라짐", "신고가 없으면 일괄공제 5억 원만 적용", "5억")
    box(d, 610, 120, GRAY, "납부기한 경과", "납부지연가산세 별도 부과", None)
    im.save(f'{OUT}/{fn}')
pen(f'03_{P}_가산세.png')
pen(f't01_{P}_가산세.png')

im, d = canvas(900)
d.text((60, 55), "기한이 지났다면", font=big, fill=c(NAVY))
d.text((60, 120), "국세기본법 제48조 가산세 감면", font=body, fill=c(GRAY))
box(d, 190, 120, GREEN, "기한 후 신고 (무신고가산세)", "1개월 이내 50% · 3개월 이내 30% · 6개월 이내 20% 감면", None)
box(d, 330, 120, NAVY, "수정신고 (과소신고가산세)", "1개월 이내 90% · 3개월 이내 75% · 6개월 이내 50% 감면", None)
box(d, 470, 120, GRAY, "단서", "과세 결정을 미리 알고 한 경우는 제외", None)
im.save(f'{OUT}/04_{P}_감면.png')

core(f'05_{P}_핵심정리.png', [("1", "신고기한: 말일부터 6개월 (외국 주소 9개월)", NAVY), ("2", "신고하면 3% 공제 · 안 하면 가산세 20%", GOLD), ("3", "기한 후 신고로 가산세 일부 감면", GREEN)])

im, d = canvas(900)
d.text((60, 55), "예시 (가상 · 필자 해석)", font=big, fill=c(NAVY))
d.text((60, 120), "실제 고객 사례가 아닙니다", font=body, fill=c(GRAY))
box(d, 190, 150, GOLD, "기한이 지났다면", "기한 후 신고로 무신고가산세 일부 감면", "기한 후 신고")
box(d, 370, 150, GREEN, "세액이 모자랐다면", "수정신고로 과소신고가산세 감면", "수정신고")
d.text((90, 590), "세금 부담은 연부연납도 검토", font=sub, fill=c(NAVY))
d.text((90, 650), "실제 신고는 세무 전문가 확인", font=small, fill=c(GRAY))
im.save(f'{OUT}/t02_{P}_상담.png')

core(f't03_{P}_핵심.png', [("1", "말일부터 6개월 (외국 주소 9개월)", NAVY), ("2", "신고 3% 공제 · 미신고 가산세 20%", GOLD), ("3", "기한 후 신고로 일부 감면", GREEN)])
print('ok')
