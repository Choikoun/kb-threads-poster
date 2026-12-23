from PIL import Image, ImageDraw
from card_generator import load_font, hex_to_rgb
import os
OUT = 'blog_images/2026-12-23_한정승인'
P = '한정승인'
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

cover(f'01_{P}_대표이미지.png', "한정승인", "재산 한도에서만 빚을 갚는 제도", "안 날부터 3개월 안에 재산목록을 붙여 신고", "민법 제1019조 · 제1028조 · 제1030조 · 2026.12.23 확인")

def three(fn):
    im, d = canvas(900)
    d.text((60, 55), "세 가지 선택", font=big, fill=c(NAVY))
    d.text((60, 120), "민법 제1025조 · 제1028조 · 제1042조", font=body, fill=c(GRAY))
    box(d, 190, 150, RED, "단순승인", "제한 없이 권리와 의무를 모두 승계", None)
    box(d, 370, 150, GOLD, "한정승인", "상속재산 한도에서만 채무 변제", None)
    box(d, 550, 150, GREEN, "상속포기", "상속개시 때로 소급해 효력", None)
    d.text((90, 760), "기간 안에 안 하면 단순승인으로 봄", font=sub, fill=c(NAVY))
    im.save(f'{OUT}/{fn}')
three(f'02_{P}_세가지선택.png')
three(f't01_{P}_세가지선택.png')

im, d = canvas(900)
d.text((60, 55), "신고 뒤 진행 순서", font=big, fill=c(NAVY))
d.text((60, 120), "민법 제1030조~제1036조", font=body, fill=c(GRAY))
box(d, 190, 90, NAVY, "1 법원에 신고", "상속재산 목록 첨부", None)
box(d, 310, 90, GOLD, "2 5일 안에 공고", "신고 기간 2개월 이상", None)
box(d, 430, 90, GREEN, "3 기간 중 변제 거절", "기간 만료 전에는 가능", None)
box(d, 550, 90, RED, "4 채권액 비율로 변제", "우선권 있는 채권자 제외", None)
box(d, 670, 90, GRAY, "5 유증은 마지막", "상속채권자에게 모두 갚은 뒤", None)
im.save(f'{OUT}/03_{P}_절차.png')

def trap(fn):
    im, d = canvas(900)
    d.text((60, 55), "단순승인으로 보는 경우", font=big, fill=c(NAVY))
    d.text((60, 120), "민법 제1026조", font=body, fill=c(GRAY))
    box(d, 190, 150, RED, "상속재산 처분행위", "신고 전에 재산을 처분한 때", "제1호")
    box(d, 370, 150, GOLD, "기간 안에 안 한 때", "한정승인이나 포기를 하지 않음", "제2호")
    box(d, 550, 150, GRAY, "은닉 부정소비 누락", "신고 후 재산목록에 고의로 빠뜨림", "제3호")
    d.text((90, 760), "먼저 재산과 채무부터 조사", font=sub, fill=c(NAVY))
    im.save(f'{OUT}/{fn}')
trap(f'04_{P}_함정.png')
trap(f't03_{P}_함정.png')

core(f'05_{P}_한눈에.png', [("1", "상속받은 재산 한도에서만 빚을 갚는 승인", NAVY), ("2", "안 날부터 3개월 안에 재산목록 첨부 신고", GOLD), ("3", "재산을 처분하거나 숨기면 단순승인으로 봄", RED)])

im, d = canvas(900)
d.text((60, 55), "예시 (가상 · 필자 해석)", font=big, fill=c(NAVY))
d.text((60, 120), "실제 고객 사례가 아닙니다", font=body, fill=c(GRAY))
box(d, 190, 150, GOLD, "재산 3억 · 빚 5억", "3억 한도에서 채권액 비율로 변제", "3억")
box(d, 370, 150, GREEN, "A 1.8억 · B 1.2억", "남은 2억은 따로 갚지 않음", "2억")
d.text((90, 590), "실제 배당은 우선권과 경매 결과에 따라", font=sub, fill=c(NAVY))
d.text((90, 650), "법원 · 법무사 확인", font=small, fill=c(GRAY))
im.save(f'{OUT}/t02_{P}_상담.png')
print('ok')
