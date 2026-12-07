from PIL import Image, ImageDraw
from card_generator import load_font, hex_to_rgb
import os
OUT = 'blog_images/2026-12-07_연말정산부양가족'
P = '연말정산부양가족'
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

cover(f'01_{P}_대표이미지.png', "연말정산", "부양가족 공제", "1명당 150만 원 소득공제", "소득세법 제50조 · 2026.12.07 확인")

def target(fn):
    im, d = canvas(900)
    d.text((60, 55), "부양가족 나이 요건", font=big, fill=c(NAVY))
    d.text((60, 120), "소득세법 제50조 제1항 제3호 · 소득금액 100만 원 이하", font=body, fill=c(GRAY))
    box(d, 190, 120, NAVY, "직계존속 (부모·조부모)", "재혼 배우자도 혼인 중이면 포함", "60세 이상")
    box(d, 330, 120, GOLD, "직계비속 · 입양자 (자녀)", "장애인은 나이 제한 없음", "20세 이하")
    box(d, 470, 120, GREEN, "형제자매", "20세 이하 또는 60세 이상", "20세 · 60세")
    box(d, 610, 120, GRAY, "수급자 · 위탁아동", "시행령 제106조 제8·9항", "별도 요건")
    im.save(f'{OUT}/{fn}')
target(f'02_{P}_대상.png')
target(f't01_{P}_대상.png')

im, d = canvas(900)
d.text((60, 55), "같은 가족을 두 사람이 올리면", font=big, fill=c(NAVY))
d.text((60, 120), "시행령 제106조 제2항", font=body, fill=c(GRAY))
box(d, 190, 140, NAVY, "1  배우자", "공제대상배우자로 한다", "배우자 우선")
box(d, 360, 140, GOLD, "2  직전 과세기간 공제받은 사람", "그 사람의 부양가족으로 한다", "전년도")
box(d, 530, 140, GREEN, "3  공제받은 사실 없으면", "종합소득금액이 가장 많은 사람", "소득 많은 쪽")
im.save(f'{OUT}/03_{P}_중복.png')

im, d = canvas(900)
d.text((60, 55), "연말정산 전에 확인할 것", font=big, fill=c(NAVY))
d.text((60, 120), "가족별로 점검", font=body, fill=c(GRAY))
box(d, 190, 110, NAVY, "1", "가족별 올해 나이 확인", None)
box(d, 330, 110, GOLD, "2", "가족별 올해 소득 (총급여 500만 원 이하?)", None)
box(d, 470, 110, GREEN, "3", "형제 · 배우자가 같은 가족을 올렸는지", None)
box(d, 610, 110, RED, "4", "장애인 · 수급자 증명서류 준비", None)
im.save(f'{OUT}/04_{P}_체크.png')

core(f'05_{P}_핵심정리.png', [("1", "기본공제는 1명당 연 150만 원 소득공제", NAVY), ("2", "부모 60세 · 자녀 20세 이하 · 소득 100만 원 이하", GOLD), ("3", "같은 가족은 직전에 공제받은 사람이 우선", GREEN)])

im, d = canvas(900)
d.text((60, 55), "예시 (가상 · 필자 가정)", font=big, fill=c(NAVY))
d.text((60, 120), "실제 고객 사례가 아닙니다", font=body, fill=c(GRAY))
box(d, 190, 150, GREEN, "만 62세 어머니, 소득 없음", "소득 요건 충족 · 생계 · 중복 확인", "대상")
box(d, 370, 150, GOLD, "20세 이하 자녀, 총급여 450만 원", "근로소득만 · 500만 원 이하", "포함")
d.text((90, 590), "총급여 600만 원이면 500만 원 기준 초과", font=sub, fill=c(NAVY))
d.text((90, 650), "줄어드는 세액은 세율에 따라 다름 · 확인하지 못함", font=small, fill=c(GRAY))
im.save(f'{OUT}/t02_{P}_상담.png')

core(f't03_{P}_핵심.png', [("1", "기본공제는 1명당 연 150만 원 소득공제", NAVY), ("2", "부모 60세 · 자녀 20세 이하 · 소득 100만 원 이하", GOLD), ("3", "같은 가족은 직전에 공제받은 사람이 우선", GREEN)])
print('ok')
