from PIL import Image, ImageDraw
from card_generator import load_font, hex_to_rgb
import os
OUT = 'blog_images/2026-12-27_장기요양등급'
P = '장기요양등급'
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

cover(f'01_{P}_대표이미지.png', "장기요양등급", "점수와 신청 순서", "간병보험은 약관의 등급 확인", "노인장기요양보험법 · 2026.12.27 확인")
def rows(fn, title, sub_, rs, foot):
    im, d = canvas(900)
    d.text((60, 55), title, font=big, fill=c(NAVY))
    d.text((60, 120), sub_, font=body, fill=c(GRAY))
    step = 570 // len(rs)
    for i,(a,b_,r,col) in enumerate(rs):
        box(d, 180+i*step, step-20, col, a, b_, r)
    d.text((90, 780), foot, font=sub, fill=c(NAVY))
    im.save(f'{OUT}/{fn}')
for fn in (f'02_{P}_점수.png', f't01_{P}_점수.png'):
    rows(fn, "판정 점수", "시행령 제7조", [("1등급",None,"95점 이상",RED),("2등급",None,"75~95점 미만",RED),("3등급",None,"60~75점 미만",GOLD),("4등급",None,"51~60점 미만",GOLD),("5등급(치매)",None,"45~51점 미만",GREEN),("인지지원(치매)",None,"45점 미만",GREEN)], "병명만으로 정해지지 않습니다")
for fn in (f'03_{P}_절차.png', f't03_{P}_절차.png'):
    rows(fn, "신청 순서", "국민건강보험공단", [("1. 신청","신청서와 의사소견서",None,NAVY),("2. 조사","공단 직원의 심신상태 조사",None,NAVY),("3. 판정","신청일부터 30일 이내 원칙",None,GOLD),("이의","안 날부터 90일 안에 심사청구",None,RED)], "가족·친족 대리 신청 가능")
rows(f'04_{P}_보험.png', "보험 약관 확인", "상품마다 다릅니다 · 필자 해석", [("지급 등급","1~2등급만인지, 5등급까지인지",None,RED),("인지지원등급","포함 여부",None,GOLD),("대기·감액 기간","언제부터 얼마인지",None,GOLD),("지정대리청구인","지정돼 있는지",None,GREEN)], "증권과 약관을 직접 확인")
core(f'05_{P}_핵심정리.png', [("1", "등급은 점수로 판정, 1등급 95점 이상", NAVY), ("2", "30일 이내 판정, 이의는 90일 안에", GOLD), ("3", "보험마다 지급하는 등급이 다름", RED)])
rows(f't02_{P}_상담.png', "예시 (가상 · 필자 해석)", "실제 고객 사례가 아닙니다", [("먼저","약관의 지급 등급",None,GOLD),("다음","지정대리청구인",None,GREEN),("이의가 있으면","90일 안에 심사청구",None,NAVY)], "특정 상품 권유가 아닙니다")
print('ok')
