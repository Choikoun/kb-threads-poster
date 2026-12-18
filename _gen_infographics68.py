from PIL import Image, ImageDraw
from card_generator import load_font, hex_to_rgb
import os
OUT = 'blog_images/2026-12-18_퇴직금지급기한'
P = '퇴직금지급기한'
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

cover(f'01_{P}_대표이미지.png', "퇴직금 지급기한", "14일 · 지연이자 · 시효", "퇴직한 날부터 14일, 늦으면 연 20% 지연이자", "근로자퇴직급여 보장법 제9조 · 근로기준법 제36조 · 제37조 · 2026.12.18 확인")

def due(fn):
    im, d = canvas(900)
    d.text((60, 55), "퇴직금 지급 기한", font=big, fill=c(NAVY))
    d.text((60, 120), "근로자퇴직급여 보장법 제9조", font=body, fill=c(GRAY))
    box(d, 190, 100, NAVY, "기한", "지급사유가 발생한 날부터 14일 이내", "14일")
    box(d, 330, 100, GOLD, "연장", "특별한 사정이 있으면 당사자 합의로만", "합의")
    box(d, 470, 100, RED, "지연이자", "14일이 되는 날의 다음 날부터 연 20%", "연 20%")
    box(d, 610, 100, GRAY, "시효", "받을 권리는 3년간 행사하지 않으면 소멸", "3년")
    im.save(f'{OUT}/{fn}')
due(f't01_{P}_기한.png')

im, d = canvas(900)
d.text((60, 55), "지연이자 계산 예시", font=big, fill=c(NAVY))
d.text((60, 120), "필자 가정 · 시행령 제17조", font=body, fill=c(GRAY))
box(d, 190, 110, NAVY, "1", "퇴직금 3,000만 원 · 14일 기한 후 30일 지연", None)
box(d, 330, 110, GOLD, "2", "3,000만 원 x 연 20% = 연 600만 원", None)
box(d, 470, 110, GREEN, "3", "600만 원 / 365 x 30일 = 약 49만 원", "약 49만")
box(d, 610, 110, GRAY, "4", "적용제외 사유가 있으면 달라질 수 있음 (시행령 제18조)", None)
im.save(f'{OUT}/02_{P}_지연이자.png')

im, d = canvas(900)
d.text((60, 55), "근로자와 사업주", font=big, fill=c(NAVY))
d.text((60, 120), "입장별로 확인할 것", font=body, fill=c(GRAY))
box(d, 190, 150, NAVY, "근로자", "연장 합의 여부 · 지연이자 · 시효 3년", "확인")
box(d, 370, 150, RED, "사업주", "제36조 위반은 5년 이하 징역 또는 5천만 원 이하 벌금 (제107조)", "벌칙")
d.text((90, 590), "자금 사정으로 늦어지면 먼저 합의", font=sub, fill=c(NAVY))
d.text((90, 650), "적용제외 여부는 노무사 · 고용노동부 확인", font=small, fill=c(GRAY))
im.save(f'{OUT}/03_{P}_두입장.png')

core(f'04_{P}_한눈에.png', [("1", "퇴직한 날부터 14일, 연장은 합의로만", NAVY), ("2", "늦으면 14일 다음 날부터 연 20% 지연이자", RED), ("3", "퇴직금을 받을 권리는 3년 시효", GOLD)])
core(f't03_{P}_정리.png', [("1", "퇴직한 날부터 14일, 연장은 합의로만", NAVY), ("2", "늦으면 연 20% 지연이자", RED), ("3", "받을 권리는 3년 시효", GOLD)])

im, d = canvas(900)
d.text((60, 55), "예시 (가상 · 필자 해석)", font=big, fill=c(NAVY))
d.text((60, 120), "실제 고객 사례가 아닙니다", font=body, fill=c(GRAY))
box(d, 190, 150, GOLD, "퇴사 20일째 미입금", "연장 합의가 없었다면 기한은 14일", "이자 가능")
box(d, 370, 150, GREEN, "사업주 자금 부족", "합의하면 기일 연장 가능, 방식은 확인 필요", "합의")
d.text((90, 590), "노무사 · 고용노동부 상담", font=sub, fill=c(NAVY))
d.text((90, 650), "합의 방식과 한도는 확인하지 못함", font=small, fill=c(GRAY))
im.save(f'{OUT}/t02_{P}_상담.png')
print('ok')
