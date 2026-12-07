from PIL import Image, ImageDraw
from card_generator import load_font, hex_to_rgb
import os
OUT = 'blog_images/2026-12-08_고용보험가입조건'
P = '고용보험가입조건'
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

cover(f'01_{P}_대표이미지.png', "고용보험", "가입 조건", "주 15시간 · 3개월 · 일용", "고용보험법 제10조 · 2026.12.08 확인")

def cur(fn):
    im, d = canvas(900)
    d.text((60, 55), "현행 적용 제외와 예외", font=big, fill=c(NAVY))
    d.text((60, 120), "고용보험법 제10조 · 시행령 제3조", font=body, fill=c(GRAY))
    box(d, 190, 120, RED, "1주 15시간 또는 1개월 60시간 미만", "원칙적으로 적용 제외", "제외")
    box(d, 330, 120, GREEN, "같은 사업장 3개월 이상 계속 근로", "시간이 짧아도 대상", "대상")
    box(d, 470, 120, GREEN, "일용근로자", "시간과 관계없이 대상", "대상")
    box(d, 610, 120, GRAY, "공무원 · 사학연금 적용자", "별정직 · 임기제는 본인 의사로 가입", "제외")
    im.save(f'{OUT}/{fn}')
cur(f'02_{P}_현행.png')
cur(f't01_{P}_현행.png')

im, d = canvas(900)
d.text((60, 55), "2027년 1월 1일부터", font=big, fill=c(NAVY))
d.text((60, 120), "2026.3.17 공포 개정 · 제10조", font=body, fill=c(GRAY))
box(d, 190, 140, NAVY, "기준 변경", "소정근로시간 대신 보수가 소득기준 미만인지", "소득기준")
box(d, 360, 140, GREEN, "가입 후 보수가 줄어든 경우", "이직하지 않았다면 제외 대상에서 뺌", "유지")
box(d, 530, 140, GOLD, "일용 · 3개월 이상 · 합산 신청", "소득기준 이상이면 적용", "적용")
d.text((90, 740), "소득기준 금액은 확인하지 못함", font=small, fill=c(GRAY))
im.save(f'{OUT}/03_{P}_개정.png')

im, d = canvas(900)
d.text((60, 55), "가입 전에 확인할 것", font=big, fill=c(NAVY))
d.text((60, 120), "근로자 점검", font=body, fill=c(GRAY))
box(d, 190, 110, NAVY, "1", "근로계약서의 주당 소정근로시간", None)
box(d, 330, 110, GOLD, "2", "같은 사업장 근무가 3개월을 넘는지", None)
box(d, 470, 110, GREEN, "3", "사업주 신고: 다음 달 15일까지", None)
box(d, 610, 110, RED, "4", "2027년 소득기준 확정 뒤 재확인", None)
im.save(f'{OUT}/04_{P}_체크.png')

core(f'05_{P}_핵심정리.png', [("1", "현행: 주 15시간 · 월 60시간 미만은 제외", NAVY), ("2", "3개월 이상 계속 · 일용근로자는 대상", GREEN), ("3", "2027.1.1부터 보수 소득기준 방식", GOLD)])

im, d = canvas(900)
d.text((60, 55), "예시 (가상 · 필자 가정)", font=big, fill=c(NAVY))
d.text((60, 120), "실제 고객 사례가 아닙니다", font=body, fill=c(GRAY))
box(d, 190, 150, RED, "주 12시간 아르바이트", "현행 1주 15시간 미만 · 원칙 제외", "제외")
box(d, 370, 150, GREEN, "같은 곳에서 3개월 이상 근무", "시행령 제3조 제2항 · 대상", "대상")
d.text((90, 590), "일용근로자는 근로시간이 짧아도 대상", font=sub, fill=c(NAVY))
d.text((90, 650), "내 가입 여부는 근로복지공단 · 고용센터 확인", font=small, fill=c(GRAY))
im.save(f'{OUT}/t02_{P}_상담.png')

core(f't03_{P}_핵심.png', [("1", "현행: 주 15시간 · 월 60시간 미만은 제외", NAVY), ("2", "3개월 이상 계속 · 일용근로자는 대상", GREEN), ("3", "2027.1.1부터 보수 소득기준 방식", GOLD)])
print('ok')
