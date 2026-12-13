from PIL import Image, ImageDraw
from card_generator import load_font, hex_to_rgb
import os
OUT = 'blog_images/2026-12-13_배우자상속공제'
P = '배우자상속공제'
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

cover(f'01_{P}_대표이미지.png', "배우자", "상속공제", "최소 5억 · 최대 30억 · 2차 상속도 같이", "상속세 및 증여세법 제19조 · 2026.12.13 확인")

def lim(fn):
    im, d = canvas(900)
    d.text((60, 55), "배우자상속공제 한도", font=big, fill=c(NAVY))
    d.text((60, 120), "상속세 및 증여세법 제19조", font=body, fill=c(GRAY))
    box(d, 190, 120, GREEN, "최소", "실제 상속이 없거나 5억 미만이어도 공제", "5억")
    box(d, 330, 120, NAVY, "한도", "법정 계산식 금액과 30억 중 작은 금액", "30억")
    box(d, 470, 120, GOLD, "면세점", "일괄공제 5억 + 배우자공제 최소 5억", "10억")
    box(d, 610, 120, GRAY, "참고", "금융재산공제 · 동거주택공제는 별도", None)
    im.save(f'{OUT}/{fn}')
lim(f'02_{P}_한도.png')
lim(f't01_{P}_한도.png')

im, d = canvas(900)
d.text((60, 55), "분할 기한을 지켜야 합니다", font=big, fill=c(NAVY))
d.text((60, 120), "제19조 제2항 · 제3항 · 제67조", font=body, fill=c(GRAY))
box(d, 190, 120, NAVY, "1", "상속개시일이 속한 달 말일부터 6개월: 신고기한", None)
box(d, 330, 120, GOLD, "2", "신고기한 다음 날부터 9개월: 배우자 몫 분할 · 신고", None)
box(d, 470, 120, GREEN, "3", "부득이한 사유 시 6개월 추가 (제3항)", None)
box(d, 610, 120, RED, "주의", "기한 놓치면 5억 초과분 공제 어려움", None)
im.save(f'{OUT}/03_{P}_분할기한.png')

im, d = canvas(900)
d.text((60, 55), "2차 상속도 같이 봅니다", font=big, fill=c(NAVY))
d.text((60, 120), "필자 가정 · 계산은 재산에 따라 다름", font=body, fill=c(GRAY))
box(d, 190, 150, GREEN, "1차에서 배우자가 많이 받으면", "배우자공제를 더 써서 1차 세금은 줄 수 있음", "1차 ↓")
box(d, 370, 150, RED, "2차에서는", "배우자공제가 없고 일괄공제 5억이 출발점", "2차 ↑")
d.text((90, 590), "두 차례를 합쳐 계산해야 유리한지 알 수 있음", font=sub, fill=c(NAVY))
d.text((90, 650), "세무 전문가 확인 필요", font=small, fill=c(GRAY))
im.save(f'{OUT}/04_{P}_2차상속.png')

core(f'05_{P}_핵심정리.png', [("1", "최소 5억 · 최대 30억 공제", NAVY), ("2", "5억 넘기려면 9개월 안 분할 · 신고", GOLD), ("3", "1차와 2차 상속을 합쳐서 계산", RED)])

im, d = canvas(900)
d.text((60, 55), "예시 (가상 · 필자 해석)", font=big, fill=c(NAVY))
d.text((60, 120), "실제 고객 사례가 아닙니다", font=body, fill=c(GRAY))
box(d, 190, 150, GREEN, "어머니 몫이 크면", "1차 세금 줄 수 있고 2차 때 합쳐져 커질 수 있음", "1차 ↓ 2차 ↑")
box(d, 370, 150, GOLD, "어머니 몫이 작으면", "1차 공제 덜 쓰고 2차 부담은 줄 수 있음", "1차 ↑ 2차 ↓")
d.text((90, 590), "재산 총액 · 상속인 수에 따라 달라짐", font=sub, fill=c(NAVY))
d.text((90, 650), "두 차례를 합쳐 계산", font=small, fill=c(GRAY))
im.save(f'{OUT}/t02_{P}_상담.png')

core(f't03_{P}_핵심.png', [("1", "최소 5억 · 최대 30억 공제", NAVY), ("2", "5억 넘기려면 9개월 안 분할", GOLD), ("3", "1차와 2차를 합쳐 계산", RED)])
print('ok')
