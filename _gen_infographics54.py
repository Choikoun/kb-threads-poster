from PIL import Image, ImageDraw
from card_generator import load_font, hex_to_rgb
import os
OUT = 'blog_images/2026-12-03_종부세물납'
P = '종부세물납'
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

cover(f'01_{P}_대표이미지.png', "종부세 물납", "2016년 폐지", "분납 · 납부유예", "종합부동산세법 제19조 · 2026.12.03 확인")

def abo(fn):
    im, d = canvas(900)
    d.text((60, 55), "종부세 물납 조문", font=big, fill=c(NAVY))
    d.text((60, 120), "종합부동산세법 제19조", font=body, fill=c(GRAY))
    box(d, 190, 140, RED, "제19조 삭제 <2016. 3. 2.>", "물납을 정하던 조문", "삭제")
    box(d, 360, 140, GOLD, "부칙 제2조 경과조치", "시행 전 납세의무 성립분은 종전 규정", "경과")
    box(d, 530, 140, GRAY, "재산세 물납은 지방세법", "이 글에서 확인하지 못함", "별도")
    im.save(f'{OUT}/{fn}')
abo(f'02_{P}_폐지.png')
abo(f't01_{P}_폐지.png')

im, d = canvas(900)
d.text((60, 55), "물납 대신 남은 방법", font=big, fill=c(NAVY))
d.text((60, 120), "납부기간 12월 1일~15일 · 제16조", font=body, fill=c(GRAY))
box(d, 190, 150, GREEN, "분납 (제20조)", "세액 250만 원 초과 · 6개월 이내", "분납")
box(d, 370, 150, NAVY, "납부유예 (제20조의2)", "1세대 1주택 · 담보 제공 · 만료 3일 전 신청", "유예")
d.text((90, 590), "납부유예는 양도·상속 때 이자상당액과 함께 징수", font=sub, fill=c(NAVY))
d.text((90, 650), "이자상당가산액 계산은 확인하지 못함", font=small, fill=c(GRAY))
im.save(f'{OUT}/03_{P}_대안.png')

im, d = canvas(900)
d.text((60, 55), "납부유예 요건 (모두 충족)", font=big, fill=c(NAVY))
d.text((60, 120), "종합부동산세법 제20조의2 제1항", font=body, fill=c(GRAY))
box(d, 190, 110, NAVY, "1", "과세기준일 현재 1세대 1주택자", None)
box(d, 330, 110, GOLD, "2", "만 60세 이상 또는 5년 이상 보유", None)
box(d, 470, 110, GREEN, "3", "총급여 7천만 원 이하 또는 종합소득 6천만 원 이하", None, s=26)
box(d, 610, 110, RED, "4", "주택분 종부세액 100만 원 초과", None)
im.save(f'{OUT}/04_{P}_체크.png')

core(f'05_{P}_핵심정리.png', [("1", "물납 조문 2016년 3월 2일 삭제", RED), ("2", "250만 원 초과 시 6개월 분납", GOLD), ("3", "1주택자는 요건 충족 시 납부유예", GREEN)])

im, d = canvas(900)
d.text((60, 55), "예시: 고지서 400만 원 (가상)", font=big, fill=c(NAVY))
d.text((60, 120), "실제 고객 사례가 아닙니다", font=body, fill=c(GRAY))
box(d, 190, 150, GOLD, "250만 원 초과 → 분납 검토", "금액은 시행령에 따라 세무서 확인", "분납")
box(d, 370, 150, NAVY, "1주택 · 60세 이상 · 소득 기준", "납부유예 요건 대조", "유예")
d.text((90, 590), "물납은 선택할 조문이 없음", font=sub, fill=c(NAVY))
d.text((90, 650), "유예는 담보 제공 · 만료 3일 전까지 신청", font=small, fill=c(GRAY))
im.save(f'{OUT}/t02_{P}_상담.png')

core(f't03_{P}_핵심.png', [("1", "물납 조문 2016년 3월 2일 삭제", RED), ("2", "250만 원 초과 시 6개월 분납", GOLD), ("3", "1주택자는 요건 충족 시 납부유예", GREEN)])
print('ok')
