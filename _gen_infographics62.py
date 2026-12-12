from PIL import Image, ImageDraw
from card_generator import load_font, hex_to_rgb
import os
OUT = 'blog_images/2026-12-12_실손보험청구서류'
P = '실손보험청구서류'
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

cover(f'01_{P}_대표이미지.png', "실손보험", "청구서류", "실손24 연계 병원이면 서류 없이 청구", "금융위원회 2026.10.02 · 상법 제662조 · 12.12 확인")

def flow(fn):
    im, d = canvas(900)
    d.text((60, 55), "실손24 청구 흐름", font=big, fill=c(NAVY))
    d.text((60, 120), "병원에서 서류를 발급받지 않아도 됩니다", font=body, fill=c(GRAY))
    box(d, 190, 110, NAVY, "1", "로그인 · 본인인증 → 보험계약 선택", None)
    box(d, 330, 110, GOLD, "2", "병원 선택 → 진료일자 · 내역 선택", None)
    box(d, 470, 110, GREEN, "3", "청구서 작성 → 내용 확인 · 전송", None)
    box(d, 610, 110, GRAY, "주의", "병원이 실손24에 연계돼 있어야 함 (연계율 47%)", None)
    im.save(f'{OUT}/{fn}')
flow(f'02_{P}_실손24.png')
flow(f't01_{P}_실손24.png')

im, d = canvas(900)
d.text((60, 55), "연계 전 병원은 종이 서류", font=big, fill=c(NAVY))
d.text((60, 120), "보험사 · 약관마다 다릅니다", font=body, fill=c(GRAY))
box(d, 190, 120, NAVY, "기본", "보험사 양식 청구서 · 진료비 영수증", None)
box(d, 330, 120, GOLD, "비급여 확인", "진료비 세부내역서", None)
box(d, 470, 120, GREEN, "입원 · 수술", "진단서 · 입퇴원확인서 등 추가 가능", None)
box(d, 610, 120, GRAY, "구간별 서류", "보험사 약관 확인 필요", None)
im.save(f'{OUT}/03_{P}_종이서류.png')

im, d = canvas(900)
d.text((60, 55), "청구 기한은 3년", font=big, fill=c(NAVY))
d.text((60, 120), "상법 제657조 · 제658조 · 제662조", font=body, fill=c(GRAY))
box(d, 190, 150, RED, "제662조", "보험금청구권은 3년간 행사하지 않으면 소멸", "3년")
box(d, 370, 150, NAVY, "제657조", "보험사고를 안 때에는 지체없이 통지", "지체없이")
box(d, 550, 150, GREEN, "제658조", "통지 후 정해진 날부터 10일 내 지급 (약정기간 우선)", "10일")
im.save(f'{OUT}/04_{P}_청구기한.png')

core(f'05_{P}_핵심정리.png', [("1", "연계 병원이면 실손24로 서류 없이 청구", NAVY), ("2", "연계 전이면 종이 서류 · 구간별은 보험사 확인", GOLD), ("3", "보험금청구권은 3년 후 소멸", RED)])

im, d = canvas(900)
d.text((60, 55), "예시 (가상 · 필자 가정)", font=big, fill=c(NAVY))
d.text((60, 120), "실제 고객 사례가 아닙니다", font=body, fill=c(GRAY))
box(d, 190, 150, GOLD, "작년 영수증을 안 냈다면", "3년이 안 지났다면 청구 가능", "3년")
box(d, 370, 150, GREEN, "참여 병원 확인", "앱에서 병원 선택 · 네이버 지도 배너", "확인")
d.text((90, 590), "기산점은 상황에 따라 달라질 수 있음", font=sub, fill=c(NAVY))
d.text((90, 650), "내 계약 서류는 보험사에 확인", font=small, fill=c(GRAY))
im.save(f'{OUT}/t02_{P}_상담.png')

core(f't03_{P}_핵심.png', [("1", "연계 병원이면 실손24로 서류 없이 청구", NAVY), ("2", "연계 전이면 종이 서류로 청구", GOLD), ("3", "보험금청구권은 3년 후 소멸", RED)])
print('ok')
