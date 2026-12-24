from PIL import Image, ImageDraw
from card_generator import load_font, hex_to_rgb
import os
OUT = 'blog_images/2026-12-24_고향사랑기부제'
P = '고향사랑'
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

cover(f'01_{P}_대표이미지.png', "고향사랑기부제", "낼 세금이 없으면 환급도 없습니다", "12월 31일 전 결정세액 확인", "조세특례제한법 제58조 · 2026.12.24 확인")
def amounts(fn):
    im, d = canvas(900)
    d.text((60, 55), "기부액별 줄어드는 세금", font=big, fill=c(NAVY))
    d.text((60, 120), "2026년 기부 · 지방소득세 포함 · 필자 계산", font=body, fill=c(GRAY))
    box(d, 190, 150, GREEN, "10만원 기부", "전액 공제", "100,000원")
    box(d, 370, 150, GOLD, "20만원 기부", "10만원 초과분 44%", "144,000원")
    box(d, 550, 150, NAVY, "30만원 기부", "20만원 초과분 16.5%", "160,500원")
    d.text((90, 760), "답례품은 기부금의 30% 이내에서 별도", font=sub, fill=c(NAVY))
    im.save(f'{OUT}/{fn}')
amounts(f'02_{P}_환급액.png'); amounts(f't01_{P}_환급액.png')
im, d = canvas(900)
d.text((60, 55), "결정세액부터 확인", font=big, fill=c(NAVY))
d.text((60, 120), "10만원 기부 예시 · 필자 가정", font=body, fill=c(GRAY))
box(d, 190, 150, GREEN, "소득세 90,909원 이상", "10만원 전액", "10만원")
box(d, 370, 150, GOLD, "소득세 5만원", "지방소득세 포함해 일부만", "5.5만원")
box(d, 550, 150, RED, "소득세 0원", "돌려받을 것이 없음", "0원")
d.text((90, 760), "못 받은 금액은 이월되지 않음", font=sub, fill=c(NAVY))
im.save(f'{OUT}/03_{P}_결정세액.png')
def change(fn):
    im, d = canvas(900)
    d.text((60, 55), "2027년 1월 1일부터", font=big, fill=c(NAVY))
    d.text((60, 120), "소득세 기준 · 10만원 초과~20만원 / 20만원 초과", font=body, fill=c(GRAY))
    box(d, 190, 150, NAVY, "1·2권역 등", "지금과 같음", "40% / 15%")
    box(d, 370, 150, GOLD, "3권역 등", "중간 구간 상향", "50% / 15%")
    box(d, 550, 150, GREEN, "4권역 등", "두 구간 상향", "50% / 25%")
    d.text((90, 760), "지역별 권역 구분은 미확인", font=sub, fill=c(NAVY))
    im.save(f'{OUT}/{fn}')
change(f'04_{P}_2027.png'); change(f't03_{P}_2027.png')
core(f'05_{P}_핵심정리.png', [("1", "10만원까지 전액, 20만원까지 44%", NAVY), ("2", "낼 세금이 없으면 환급 없고 이월도 안 됨", GOLD), ("3", "올해 분은 12월 31일까지 기부", RED)])
im, d = canvas(900)
d.text((60, 55), "예시 (가상 · 필자 해석)", font=big, fill=c(NAVY))
d.text((60, 120), "실제 고객 사례가 아닙니다", font=body, fill=c(GRAY))
box(d, 190, 150, GOLD, "휴직으로 세금이 거의 없다면", "올해 예상 세액부터 확인", None)
box(d, 370, 150, GREEN, "부부라면", "각자 본인 이름, 본인 세금 안에서", None)
d.text((90, 590), "홈택스 연말정산 미리보기 활용", font=sub, fill=c(NAVY))
im.save(f'{OUT}/t02_{P}_상담.png')
print('ok')
