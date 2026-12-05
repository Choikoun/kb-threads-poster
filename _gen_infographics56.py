from PIL import Image, ImageDraw
from card_generator import load_font, hex_to_rgb
import os
OUT = 'blog_images/2026-12-05_연말정산월세'
P = '연말정산월세'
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

cover(f'01_{P}_대표이미지.png', "연말정산", "월세 세액공제", "월세 1,000만 원까지 · 15% / 17%", "조세특례제한법 제95조의2 · 2026.12.05 확인")

def req(fn):
    im, d = canvas(900)
    d.text((60, 55), "월세 세액공제 기본 요건", font=big, fill=c(NAVY))
    d.text((60, 120), "조세특례제한법 제95조의2 제1항 · 모두 충족", font=body, fill=c(GRAY))
    box(d, 190, 140, NAVY, "무주택 세대의 세대주", "과세기간 종료일 현재 · 세대원 포함 판단", "무주택")
    box(d, 360, 140, GOLD, "총급여 8,000만 원 이하", "종합소득금액 7,000만 원 이하", "8천만")
    box(d, 530, 140, GREEN, "계약서 주소 = 주민등록 주소", "국민주택규모 또는 기준시가 4억 원 이하", "같은 주소", s=28)
    im.save(f'{OUT}/{fn}')
req(f'02_{P}_요건.png')
req(f't01_{P}_요건.png')

im, d = canvas(900)
d.text((60, 55), "월세 600만 원 공제액 (필자 가정)", font=big, fill=c(NAVY))
d.text((60, 120), "월 50만 원 × 12개월 · 지방소득세 제외", font=body, fill=c(GRAY))
box(d, 190, 140, GREEN, "총급여 5,500만 원 이하 (17%)", "종합소득금액 4,500만 원 이하", "102만 원")
box(d, 360, 140, NAVY, "그 밖 총급여 8,000만 원 이하 (15%)", "600만 원 × 15%", "90만 원")
box(d, 530, 140, GOLD, "월세 한도 연 1,000만 원", "최대 17% 170만 원 · 15% 150만 원", "한도")
im.save(f'{OUT}/03_{P}_계산.png')

im, d = canvas(900)
d.text((60, 55), "연말정산 전에 확인할 것", font=big, fill=c(NAVY))
d.text((60, 120), "12월 31일 기준으로 점검", font=body, fill=c(GRAY))
box(d, 190, 110, NAVY, "1", "우리 세대에 주택 소유자가 없는지", None)
box(d, 330, 110, GOLD, "2", "총급여 8,000만 원 · 5,500만 원 이하인지", None)
box(d, 470, 110, GREEN, "3", "계약서와 등본 주소가 같은지", None)
box(d, 610, 110, RED, "4", "월세 이체 내역과 계약서 맞춰 두기", None)
im.save(f'{OUT}/04_{P}_체크.png')

core(f'05_{P}_핵심정리.png', [("1", "무주택 세대주 · 총급여 8,000만 원 이하", NAVY), ("2", "월세 연 1,000만 원까지 15% 또는 17%", GOLD), ("3", "계약서 주소와 주민등록 주소가 같아야 함", GREEN)])

im, d = canvas(900)
d.text((60, 55), "예시: 총급여 5,000만 원 (가상)", font=big, fill=c(NAVY))
d.text((60, 120), "실제 고객 사례가 아닙니다", font=body, fill=c(GRAY))
box(d, 190, 150, GREEN, "월세 월 50만 원 × 12 = 600만 원", "600만 원 × 17% (필자 계산)", "102만 원")
box(d, 370, 150, RED, "같은 세대에 주택 소유자가 있다면", "무주택 요건 확인 필요", "확인")
d.text((90, 590), "증빙 서류 목록은 확인하지 못함", font=sub, fill=c(NAVY))
d.text((90, 650), "실제 환급액은 홈택스 · 세무 전문가 확인", font=small, fill=c(GRAY))
im.save(f'{OUT}/t02_{P}_상담.png')

core(f't03_{P}_핵심.png', [("1", "무주택 세대주 · 총급여 8,000만 원 이하", NAVY), ("2", "월세 연 1,000만 원까지 15% 또는 17%", GOLD), ("3", "계약서 주소와 주민등록 주소가 같아야 함", GREEN)])
print('ok')
