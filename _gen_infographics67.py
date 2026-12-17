from PIL import Image, ImageDraw
from card_generator import load_font, hex_to_rgb
import os
OUT = 'blog_images/2026-12-17_유류분'
P = '유류분'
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

cover(f'01_{P}_대표이미지.png', "유류분", "비율 · 계산 · 청구 기한", "자녀 · 배우자 1/2, 부모 1/3, 청구는 안 날부터 1년", "민법 제1112조 · 제1115조 · 제1117조 · 2026.12.17 확인")

def ratio(fn):
    im, d = canvas(900)
    d.text((60, 55), "유류분 비율", font=big, fill=c(NAVY))
    d.text((60, 120), "민법 제1112조", font=body, fill=c(GRAY))
    box(d, 190, 100, NAVY, "직계비속 (자녀 등)", "법정상속분의 2분의 1", "1/2")
    box(d, 330, 100, GOLD, "배우자", "법정상속분의 2분의 1", "1/2")
    box(d, 470, 100, GREEN, "직계존속 (부모 등)", "법정상속분의 3분의 1", "1/3")
    box(d, 610, 100, GRAY, "형제자매", "2024.9.20 삭제 (유류분 없음)", None)
    im.save(f'{OUT}/{fn}')
ratio(f'02_{P}_비율.png')
ratio(f't01_{P}_비율.png')

im, d = canvas(900)
d.text((60, 55), "계산 예시", font=big, fill=c(NAVY))
d.text((60, 120), "필자 가정 · 자녀 2명", font=body, fill=c(GRAY))
box(d, 190, 110, NAVY, "1", "상속개시 재산 6억 + 1년 안 증여 4억 = 10억", None)
box(d, 330, 110, GOLD, "2", "둘째의 유류분 = 1/2 x 1/2 = 1/4", None)
box(d, 470, 110, GREEN, "3", "10억 x 1/4 = 2억 5천만 원", "2.5억")
box(d, 610, 110, GRAY, "4", "실제는 기여분 · 채무 · 이미 받은 몫에 따라 다름", None)
im.save(f'{OUT}/03_{P}_계산예시.png')

im, d = canvas(900)
d.text((60, 55), "청구 기한", font=big, fill=c(NAVY))
d.text((60, 120), "민법 제1117조", font=body, fill=c(GRAY))
box(d, 190, 150, RED, "안 날부터 1년", "상속 개시와 증여 · 유증 사실을 안 때", "1년")
box(d, 370, 150, GOLD, "상속개시 후 10년", "알지 못해도 10년이 지나면 소멸", "10년")
d.text((90, 590), "부족분은 가액으로 청구", font=sub, fill=c(NAVY))
d.text((90, 650), "청구한 날부터 이자 (제1115조, 2026.3.17 개정)", font=small, fill=c(GRAY))
im.save(f'{OUT}/04_{P}_청구기한.png')
import shutil; shutil.copy(f'{OUT}/04_{P}_청구기한.png', f'{OUT}/t03_{P}_기한.png')

core(f'05_{P}_한눈에.png', [("1", "자녀 · 배우자 1/2, 부모 1/3, 형제자매 없음", NAVY), ("2", "부족분은 가액으로 청구하고 이자가 붙음", GOLD), ("3", "안 날부터 1년, 상속개시 후 10년", RED)])

im, d = canvas(900)
d.text((60, 55), "예시 (가상 · 필자 해석)", font=big, fill=c(NAVY))
d.text((60, 120), "실제 고객 사례가 아닙니다", font=body, fill=c(GRAY))
box(d, 190, 150, GOLD, "유언으로 한 자녀에게만 몰아줌", "다른 자녀는 법정상속분의 1/2이 유류분", "부족분 청구")
box(d, 370, 150, GREEN, "형제자매는 유류분 없음", "2024년 삭제", "삭제")
d.text((90, 590), "기한이 가까우면 서둘러 상담", font=sub, fill=c(NAVY))
d.text((90, 650), "변호사 · 법률구조공단", font=small, fill=c(GRAY))
im.save(f'{OUT}/t02_{P}_상담.png')
print('ok')
