from PIL import Image, ImageDraw
from card_generator import load_font, hex_to_rgb
import os
OUT = 'blog_images/2026-12-25_국민연금2027'
P = '국민연금2027'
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

cover(f'01_{P}_대표이미지.png', "국민연금 2027", "보험료율 10%로 인상", "12월 추납은 9.5%로 계산", "국민연금법 본문·부칙 · 2026.12.25 확인")
def pay(fn):
    im, d = canvas(900)
    d.text((60, 55), "월 보험료 변화", font=big, fill=c(NAVY))
    d.text((60, 120), "기준소득월액 300만원 가정 · 필자 계산", font=body, fill=c(GRAY))
    box(d, 190, 150, NAVY, "직장가입자 본인", "142,500원에서 150,000원", "+7,500")
    box(d, 370, 150, GOLD, "지역가입자", "285,000원에서 300,000원", "+15,000")
    box(d, 550, 150, GREEN, "보험료율", "9.5%에서 10%", "2027")
    d.text((90, 760), "상한·하한과 신고 소득에 따라 달라짐", font=sub, fill=c(NAVY))
    im.save(f'{OUT}/{fn}')
pay(f'02_{P}_보험료.png'); pay(f't01_{P}_보험료.png')
def years(fn):
    im, d = canvas(900)
    d.text((60, 55), "연도별 보험료율", font=big, fill=c(NAVY))
    d.text((60, 120), "국민연금법 부칙 (법률 제20903호)", font=body, fill=c(GRAY))
    for i,(y,r) in enumerate([("2026","9.5%"),("2027","10%"),("2028","10.5%"),("2029","11%"),("2030","11.5%"),("2031","12%"),("2032","12.5%"),("2033~","13%")]):
        box(d, 180 + i*85, 70, GOLD if y=="2027" else NAVY, y, None, r)
    im.save(f'{OUT}/{fn}')
years(f'03_{P}_연도별.png'); years(f't03_{P}_연도별.png')
im, d = canvas(900)
d.text((60, 55), "추납, 언제 내느냐", font=big, fill=c(NAVY))
d.text((60, 120), "300만원 · 12개월 가정 · 필자 계산", font=body, fill=c(GRAY))
box(d, 190, 150, GREEN, "2026년 12월 신청·납부", "9.5% 적용", "342만원")
box(d, 370, 150, RED, "10%를 적용하면", "납부 기한이 해를 넘기는 경우 등", "360만원")
box(d, 550, 150, GRAY, "차이", "임의가입자는 다를 수 있음", "18만원")
d.text((90, 760), "대상 여부는 국민연금공단 1355", font=sub, fill=c(NAVY))
im.save(f'{OUT}/04_{P}_추납.png')
core(f'05_{P}_핵심정리.png', [("1", "2027년 보험료율 10%, 직장 본인 5%", NAVY), ("2", "12월 신청·같은 달 납부 추납은 9.5%", GOLD), ("3", "2027년 연금액 인상률은 아직 미정", RED)])
im, d = canvas(900)
d.text((60, 55), "예시 (가상 · 필자 해석)", font=big, fill=c(NAVY))
d.text((60, 120), "실제 고객 사례가 아닙니다", font=body, fill=c(GRAY))
box(d, 190, 150, GOLD, "못 낸 기간이 있다면", "추납 대상인지 공단에서 확인", None)
box(d, 370, 150, GREEN, "낼지 말지", "예상 연금액과 현금 여유를 함께", None)
d.text((90, 590), "12월 안에 신청과 납부", font=sub, fill=c(NAVY))
im.save(f'{OUT}/t02_{P}_상담.png')
print('ok')
