from PIL import Image, ImageDraw
from card_generator import load_font, hex_to_rgb
import os
OUT = 'blog_images/2026-12-16_상속순위'
P = '상속순위'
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

cover(f'01_{P}_대표이미지.png', "상속순위", "배우자 · 상속분", "자녀 1순위 · 배우자는 1·2순위와 공동", "민법 제1000조 · 제1003조 · 제1009조 · 2026.12.16 확인")

def tbl(fn):
    im, d = canvas(900)
    d.text((60, 55), "상속순위", font=big, fill=c(NAVY))
    d.text((60, 120), "민법 제1000조 · 제1003조", font=body, fill=c(GRAY))
    box(d, 190, 100, NAVY, "1순위", "피상속인의 직계비속 (자녀 · 손자녀, 태아 포함)", "배우자와 공동")
    box(d, 330, 100, GOLD, "2순위", "피상속인의 직계존속 (부모 · 조부모)", "배우자와 공동")
    box(d, 470, 100, GREEN, "3순위", "피상속인의 형제자매", None)
    box(d, 610, 100, GRAY, "4순위", "피상속인의 4촌 이내 방계혈족", None)
    im.save(f'{OUT}/{fn}')
tbl(f'02_{P}_순위표.png')
tbl(f't01_{P}_순위표.png')

im, d = canvas(900)
d.text((60, 55), "누가 얼마씩 받나요", font=big, fill=c(NAVY))
d.text((60, 120), "민법 제1009조 (필자 가정 예시)", font=body, fill=c(GRAY))
box(d, 190, 150, NAVY, "배우자 + 자녀 2명", "배우자 1.5 : 자녀 각 1 = 3/7 : 2/7 : 2/7", "3/7 · 2/7")
box(d, 370, 150, GOLD, "배우자 + 부모 2명", "배우자 1.5 : 부모 각 1 (같은 비율)", "3/7 · 2/7")
d.text((90, 590), "같은 순위는 균분 · 배우자는 5할 가산", font=sub, fill=c(NAVY))
d.text((90, 650), "자녀도 부모도 없으면 배우자 단독", font=small, fill=c(GRAY))
im.save(f'{OUT}/03_{P}_상속분.png')

im, d = canvas(900)
d.text((60, 55), "확인할 순서", font=big, fill=c(NAVY))
d.text((60, 120), "가족관계증명서부터", font=body, fill=c(GRAY))
box(d, 190, 110, NAVY, "1", "가족관계증명서로 직계비속 · 직계존속 · 배우자 확인", None)
box(d, 330, 110, GOLD, "2", "가장 앞선 순위 상속인 확정", None)
box(d, 470, 110, GREEN, "3", "배우자 포함 상속분 비율 계산", None)
box(d, 610, 110, RED, "4", "포기 · 상속권 상실 여부 확인 → 분할 · 신고", None)
im.save(f'{OUT}/04_{P}_확인순서.png')

core(f'05_{P}_핵심정리.png', [("1", "직계비속 · 직계존속 · 형제자매 · 4촌 이내 방계", NAVY), ("2", "배우자는 1·2순위와 공동 · 상속분 5할 가산", GOLD), ("3", "부양의무 중대 위반은 법원이 상속권 상실 선고", RED)])

im, d = canvas(900)
d.text((60, 55), "예시 (가상 · 필자 해석)", font=big, fill=c(NAVY))
d.text((60, 120), "실제 고객 사례가 아닙니다", font=body, fill=c(GRAY))
box(d, 190, 150, GOLD, "자녀 없고 시부모 계시면", "배우자와 부모가 공동 · 형제자매는 상속인 아님", "배우자 1.5 : 부모 각 1")
box(d, 370, 150, GREEN, "부양의무를 중대하게 위반", "법원이 상속권 상실을 선고할 수 있음", "제1004조의2")
d.text((90, 590), "판단은 법원이 함", font=sub, fill=c(NAVY))
d.text((90, 650), "구체 사안은 변호사 · 법률구조공단", font=small, fill=c(GRAY))
im.save(f'{OUT}/t02_{P}_상담.png')

core(f't03_{P}_핵심.png', [("1", "직계비속 · 직계존속 · 형제자매 · 4촌 이내 방계", NAVY), ("2", "배우자는 1·2순위와 공동 · 5할 가산", GOLD), ("3", "상속권 상실 선고 제도 (제1004조의2)", RED)])
print('ok')
