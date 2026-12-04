from PIL import Image, ImageDraw
from card_generator import load_font, hex_to_rgb
import os
OUT = 'blog_images/2026-12-04_연말정산의료비'
P = '연말정산의료비'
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

cover(f'01_{P}_대표이미지.png', "연말정산", "의료비 세액공제", "총급여 3% 초과 · 15%", "소득세법 제59조의4 · 2026.12.04 확인")

def calc(fn):
    im, d = canvas(900)
    d.text((60, 55), "의료비 공제 대상 금액", font=big, fill=c(NAVY))
    d.text((60, 120), "소득세법 제59조의4 제2항", font=body, fill=c(GRAY))
    box(d, 190, 140, NAVY, "일반 가족 (제1호)", "총급여 3% 초과분 · 연 700만 원 한도", "700만 원")
    box(d, 360, 140, GREEN, "본인·65세 이상·6세 이하·장애인 (제2호)", "700만 원 한도 문구 없음", "한도 없음", s=26)
    box(d, 530, 140, GOLD, "공제율", "미숙아 20% · 난임시술 30%", "15%")
    im.save(f'{OUT}/{fn}')
calc(f'02_{P}_계산.png')
calc(f't01_{P}_계산.png')

im, d = canvas(900)
d.text((60, 55), "예시: 총급여 5,000만 원 (필자 가정)", font=big, fill=c(NAVY))
d.text((60, 120), "본인 의료비 400만 원 · 지방소득세 제외", font=body, fill=c(GRAY))
box(d, 190, 140, GRAY, "총급여의 3%", "5,000만 원 × 3%", "150만 원")
box(d, 360, 140, NAVY, "공제 대상 금액", "400만 원 − 150만 원", "250만 원")
box(d, 530, 140, GREEN, "공제 세액", "250만 원 × 15%", "37.5만 원")
im.save(f'{OUT}/03_{P}_예시.png')

im, d = canvas(900)
d.text((60, 55), "연말정산 전에 확인할 것", font=big, fill=c(NAVY))
d.text((60, 120), "시행령 제118조의5", font=body, fill=c(GRAY))
box(d, 190, 110, NAVY, "1", "실손보험금으로 받은 금액은 제외", None)
box(d, 330, 110, GOLD, "2", "총급여 3%가 얼마인지 계산", None)
box(d, 470, 110, GREEN, "3", "본인·65세 이상·6세 이하·장애인 구분", None)
box(d, 610, 110, RED, "4", "안경 1명당 연 50만 원 · 산후조리원 200만 원", None, s=26)
im.save(f'{OUT}/04_{P}_체크.png')

core(f'05_{P}_핵심정리.png', [("1", "일반 가족은 총급여 3% 초과분 · 연 700만 원", NAVY), ("2", "본인 등 의료비는 700만 원 한도 문구 없음", GOLD), ("3", "실손보험금으로 받은 금액은 제외", GREEN)])

im, d = canvas(900)
d.text((60, 55), "예시: 실손보험금을 받았다면 (가상)", font=big, fill=c(NAVY))
d.text((60, 120), "총급여 5,000만 원 · 본인 의료비", font=body, fill=c(GRAY))
box(d, 190, 150, GOLD, "병원비 400만 원, 실손 100만 원 수령", "직접 부담 300만 원으로 계산", "300만 원")
box(d, 370, 150, GREEN, "(300만 원 − 150만 원) × 15%", "필자 계산 · 지방소득세 제외", "22.5만 원")
d.text((90, 590), "간병인 사용료 공제 여부는 확인하지 못함", font=sub, fill=c(NAVY))
d.text((90, 650), "실제 환급액은 홈택스 · 세무 전문가 확인", font=small, fill=c(GRAY))
im.save(f'{OUT}/t02_{P}_상담.png')

core(f't03_{P}_핵심.png', [("1", "일반 가족은 총급여 3% 초과분 · 연 700만 원", NAVY), ("2", "본인 등 의료비는 700만 원 한도 문구 없음", GOLD), ("3", "실손보험금으로 받은 금액은 제외", GREEN)])
print('ok')
