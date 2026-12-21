from PIL import Image, ImageDraw
from card_generator import load_font, hex_to_rgb
import os
OUT = 'blog_images/2026-12-21_퇴직금세금'
P = '퇴직금세금'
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

cover(f'01_{P}_대표이미지.png', "퇴직금 세금", "계산 순서 · 사례 · 과세이연", "근속 20년에 1억 원이면 소득세 112만 원", "소득세법 제48조 · 제55조 · 제146조 · 국세청 안내 · 2026.12.21 확인")

def steps(fn):
    im, d = canvas(900)
    d.text((60, 55), "퇴직소득세 계산 순서", font=big, fill=c(NAVY))
    d.text((60, 120), "소득세법 제48조 · 제55조", font=body, fill=c(GRAY))
    box(d, 190, 90, NAVY, "1 퇴직소득금액", "퇴직급여 - 비과세 소득", None)
    box(d, 310, 90, GOLD, "2 근속연수공제", "근속이 길수록 공제 큼", None)
    box(d, 430, 90, GREEN, "3 환산급여", "(소득금액 - 공제) / 근속연수 x 12", None)
    box(d, 550, 90, RED, "4 과세표준", "환산급여 - 환산급여공제", None)
    box(d, 670, 90, GRAY, "5 산출세액", "과세표준 x 세율 / 12 x 근속연수", None)
    im.save(f'{OUT}/{fn}')
steps(f'02_{P}_계산순서.png')
steps(f't01_{P}_계산순서.png')

im, d = canvas(900)
d.text((60, 55), "세 경우 비교", font=big, fill=c(NAVY))
d.text((60, 120), "필자 가정 · 지방소득세 제외", font=body, fill=c(GRAY))
box(d, 190, 110, NAVY, "근속 10년 · 퇴직금 5,000만 원", "과세표준 1,360만 원", "약 68만")
box(d, 330, 110, GOLD, "근속 20년 · 퇴직금 1억 원", "국세청 사례와 같음", "112만")
box(d, 470, 110, RED, "근속 20년 · 퇴직금 3억 원", "과세표준 6,910만 원", "약 1,804만")
d.text((90, 640), "퇴직금 3배 일 때 세금은 약 16배", font=sub, fill=c(NAVY))
im.save(f'{OUT}/03_{P}_세경우.png')

def defer(fn):
    im, d = canvas(900)
    d.text((60, 55), "세금을 미루는 방법", font=big, fill=c(NAVY))
    d.text((60, 120), "소득세법 제146조 제2항", font=body, fill=c(GRAY))
    box(d, 190, 150, GREEN, "연금계좌로 지급", "퇴직일 현재 연금계좌에 있거나 지급되는 경우", "이연")
    box(d, 370, 150, GOLD, "받은 날부터 60일 이내 입금", "연금외수령 전까지 원천징수하지 않음", "60일")
    d.text((90, 590), "이미 원천징수됐다면 환급 신청 가능", font=sub, fill=c(NAVY))
    d.text((90, 650), "절차는 회사 담당자 · 세무사 확인", font=small, fill=c(GRAY))
    im.save(f'{OUT}/{fn}')
defer(f'04_{P}_과세이연.png')
defer(f't03_{P}_과세이연.png')

core(f'05_{P}_한눈에.png', [("1", "근속연수공제와 환산급여공제를 거쳐 계산", NAVY), ("2", "근속 20년 1억 원이면 소득세 112만 원", GOLD), ("3", "연금계좌로 받으면 연금외수령 전까지 원천징수 안 함", GREEN)])

im, d = canvas(900)
d.text((60, 55), "예시 (가상 · 필자 해석)", font=big, fill=c(NAVY))
d.text((60, 120), "실제 고객 사례가 아닙니다", font=body, fill=c(GRAY))
box(d, 190, 150, GOLD, "20년 근무 · 퇴직금 1억 원", "국세청 계산 사례 기준 산출세액", "112만")
box(d, 370, 150, GREEN, "세금을 미루고 싶다면", "연금계좌(IRP)로 받거나 60일 안에 입금", "IRP")
d.text((90, 590), "실제 세액은 홈택스 모의계산", font=sub, fill=c(NAVY))
d.text((90, 650), "세무사 확인", font=small, fill=c(GRAY))
im.save(f'{OUT}/t02_{P}_상담.png')
print('ok')
