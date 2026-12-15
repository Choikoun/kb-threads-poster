from PIL import Image, ImageDraw
from card_generator import load_font, hex_to_rgb
import os
OUT = 'blog_images/2026-12-15_상속포기'
P = '상속포기'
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

cover(f'01_{P}_대표이미지.png', "상속포기", "3개월 · 사망보험금", "안 날부터 3개월 안에 가정법원 신고", "민법 제1019조 · 제1041조 · 2026.12.15 확인")

im, d = canvas(900)
d.text((60, 55), "상속포기 기한과 방법", font=big, fill=c(NAVY))
d.text((60, 120), "민법 제1019조 · 제1026조 · 제1041조", font=body, fill=c(GRAY))
box(d, 190, 120, NAVY, "기한", "상속개시 있음을 안 날부터 3개월 (법원이 연장 가능)", "3개월")
box(d, 330, 120, GOLD, "방법", "기간 안에 가정법원에 포기 신고", "신고")
box(d, 470, 120, RED, "놓치면", "한정승인이나 포기를 안 하면 단순승인으로 봄", "단순승인")
box(d, 610, 120, GREEN, "예외", "채무 초과를 몰랐다면 안 날부터 3개월 안에 한정승인", None)
im.save(f'{OUT}/02_{P}_기한.png')

def ins(fn):
    im, d = canvas(900)
    d.text((60, 55), "상속포기와 사망보험금", font=big, fill=c(NAVY))
    d.text((60, 120), "상법 제733조 · 판례 취지로 소개 (원문 미확인)", font=body, fill=c(GRAY))
    box(d, 190, 120, GREEN, "수익자가 상속인으로 지정", "고유재산으로 보는 것이 판례 취지", "고유재산으로 봄")
    box(d, 330, 120, GOLD, "먼저 확인", "보험증권의 수익자 지정 방식", None)
    box(d, 470, 120, RED, "다르게 볼 수 있음", "진단비 · 실손의료비 · 해약환급금", "상속재산")
    box(d, 610, 120, GRAY, "심판 전 수령", "해석이 엇갈림 · 전문가 확인", None)
    im.save(f'{OUT}/{fn}')
ins(f'03_{P}_사망보험금.png')
ins(f't01_{P}_사망보험금.png')

im, d = canvas(900)
d.text((60, 55), "확인할 순서", font=big, fill=c(NAVY))
d.text((60, 120), "상속개시를 안 날부터 3개월", font=body, fill=c(GRAY))
box(d, 190, 110, NAVY, "1", "상속개시를 안 날 기록 · 3개월 기한 달력에 적기", None)
box(d, 330, 110, GOLD, "2", "상속재산과 채무 조사", None)
box(d, 470, 110, GREEN, "3", "포기 또는 한정승인 선택 → 가정법원 신고", None)
box(d, 610, 110, RED, "4", "보험증권 수익자와 보험금 종류 확인", None)
im.save(f'{OUT}/04_{P}_순서.png')

core(f'05_{P}_핵심정리.png', [("1", "안 날부터 3개월 안에 가정법원에 신고", NAVY), ("2", "넘기면 단순승인 · 채무 초과 몰랐다면 한정승인", GOLD), ("3", "수익자가 상속인인 사망보험금은 따로 봄", GREEN)])

im, d = canvas(900)
d.text((60, 55), "예시 (가상 · 필자 해석)", font=big, fill=c(NAVY))
d.text((60, 120), "실제 고객 사례가 아닙니다", font=body, fill=c(GRAY))
box(d, 190, 150, GOLD, "아버지 채무 1억 · 사망보험금 5천만", "자녀가 수익자로 지정됨", "고유재산")
box(d, 370, 150, GREEN, "진단비 · 해약환급금", "상속재산으로 볼 수 있다는 설명", "따로 확인")
d.text((90, 590), "증권의 수익자 지정을 먼저 확인", font=sub, fill=c(NAVY))
d.text((90, 650), "구체 사안은 변호사 · 법률구조공단", font=small, fill=c(GRAY))
im.save(f'{OUT}/t02_{P}_상담.png')

core(f't03_{P}_핵심.png', [("1", "안 날부터 3개월 안에 가정법원 신고", NAVY), ("2", "넘기면 단순승인 · 한정승인 길 확인", GOLD), ("3", "수익자가 상속인인 사망보험금은 따로 봄", GREEN)])
print('ok')
