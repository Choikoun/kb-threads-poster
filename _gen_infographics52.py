from PIL import Image, ImageDraw
from card_generator import load_font, hex_to_rgb
import os
OUT = 'blog_images/2026-12-01_증여세10년합산'
P = '증여세10년합산'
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

cover(f'01_{P}_대표이미지.png', "증여세 10년 합산", "같은 사람 · 10년 이내", "1천만 원 이상이면 합산", "상속세 및 증여세법 제47조 · 2026.12.01 확인")
cover('t01_증여세10년합산_합산기준.png', "증여세 합산", "부모에게 여러 번", "10년 안이면 합쳐집니다", "상속세 및 증여세법 제47조 · 2026.12.01 확인")

im, d = canvas(900)
d.text((60, 55), "합산 기준 (제47조 제2항)", font=big, fill=c(NAVY))
d.text((60, 120), "증여일 전 10년 이내 동일인", font=body, fill=c(GRAY))
box(d, 190, 140, NAVY, "합산 대상", "동일인에게 받은 증여가 합계 1천만 원 이상", "10년")
box(d, 360, 140, GOLD, "동일인의 범위", "증여자가 직계존속이면 그 배우자 포함", "배우자")
box(d, 530, 140, GRAY, "합산 제외", "합산배제증여재산 (일부 증여 의제 등)", "제외")
im.save(f'{OUT}/02_{P}_합산기준.png')

im, d = canvas(900)
d.text((60, 55), "이미 낸 증여세는 공제", font=big, fill=c(NAVY))
d.text((60, 120), "제58조 납부세액공제", font=body, fill=c(GRAY))
box(d, 190, 140, GREEN, "공제 대상", "합산한 증여에 대해 납부했거나 납부할 증여세액", "공제")
box(d, 360, 140, NAVY, "공제 한도", "산출세액 x 가산분 과세표준 비율", "한도")
box(d, 530, 140, RED, "공제 제외", "국세 부과제척기간이 지난 경우", "제외")
im.save(f'{OUT}/03_{P}_납부세액공제.png')

im, d = canvas(900)
d.text((60, 55), "연말 증여 체크", font=big, fill=c(NAVY))
d.text((60, 120), "12월 증여는 다음 해 3월 31일까지 신고 (필자 계산)", font=body, fill=c(GRAY))
box(d, 190, 120, NAVY, "1", "최근 10년 같은 사람 증여 모두 확인", None)
box(d, 340, 120, GOLD, "2", "이미 쓴 공제 한도 확인", None)
box(d, 490, 120, GREEN, "3", "상속 가능성과 10년 · 5년 합산 확인", None)
box(d, 640, 120, RED, "4", "신고 기한 안에 신고 (3% 세액공제)", None)
im.save(f'{OUT}/04_{P}_연말체크.png')

core(f'05_{P}_핵심정리.png', [("1", "10년 이내 동일인 증여 1천만 원 이상 합산", NAVY), ("2", "공제 한도 10년 단위 · 이미 낸 세액 공제", GOLD), ("3", "12월 증여는 다음 해 3월 31일까지 신고", GREEN)])

im, d = canvas(900)
d.text((60, 55), "예시: 부모에게 5천만 원씩 (필자 가정)", font=big, fill=c(NAVY))
d.text((60, 120), "성년 자녀 · 직계존속 공제 5천만 원", font=body, fill=c(GRAY))
box(d, 190, 150, GREEN, "올해 12월 아버지에게 5천만 원", "공제 5천만 원 사용 -> 과세표준 0원", "0원")
box(d, 370, 150, RED, "내년 어머니에게 5천만 원", "같은 사람 취급 -> 공제 남지 않음", "합산")
d.text((90, 590), "합산 과세가액 1억 원 · 세액은 세율표 미확인", font=sub, fill=c(NAVY))
d.text((90, 650), "내 증여세는 세무서 확인", font=small, fill=c(GRAY))
im.save(f'{OUT}/t02_{P}_상담.png')

core(f't03_{P}_핵심.png', [("1", "10년 이내 같은 사람 증여는 합산", NAVY), ("2", "직계존속은 배우자까지 같은 사람", GOLD), ("3", "12월 증여는 3월 31일까지 신고", GREEN)])
print('ok')
