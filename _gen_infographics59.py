from PIL import Image, ImageDraw
from card_generator import load_font, hex_to_rgb
import os
OUT = 'blog_images/2026-12-09_달러연금비과세'
P = '달러연금비과세'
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

cover(f'01_{P}_대표이미지.png', "달러연금", "환차익 vs 보험차익", "비과세는 따로 따진다", "소득세법 제16조 · 2026.12.09 확인")

def two(fn):
    im, d = canvas(900)
    d.text((60, 55), "세금은 두 갈래로 나눠 봅니다", font=big, fill=c(NAVY))
    d.text((60, 120), "달러연금에서 헷갈리기 쉬운 부분", font=body, fill=c(GRAY))
    box(d, 190, 150, GOLD, "달러 환율 효과", "달러 가치가 오르내리며 생기는 차이", "환율")
    box(d, 380, 150, NAVY, "보험차익", "받은 금액 - 낸 보험료 = 이자소득 여부", "과세 판단")
    d.text((90, 600), "달러라서 세금이 없다가 아니라", font=sub, fill=c(NAVY))
    d.text((90, 660), "내 계약이 비과세 요건을 갖췄는지 확인", font=sub, fill=c(NAVY))
    d.text((90, 740), "환율 효과의 과세 여부는 확인하지 못함", font=small, fill=c(GRAY))
    im.save(f'{OUT}/{fn}')
two(f'02_{P}_두갈래.png')
two(f't01_{P}_두갈래.png')

im, d = canvas(900)
d.text((60, 55), "저축성보험 비과세 요건", font=big, fill=c(NAVY))
d.text((60, 120), "소득세법 제16조 · 시행령 제25조 제3항", font=body, fill=c(GRAY))
box(d, 190, 140, GREEN, "일시납 · 1명당 보험료 합계", "2017.4.1 이후 체결 계약", "1억 원 이하")
box(d, 360, 140, GOLD, "최초 납입일부터 유지 기간", "만기 또는 중도해지일까지", "10년 이상")
box(d, 530, 140, RED, "10년 전 확정기간 연금 분할 수령", "비과세에서 제외", "제외")
d.text((90, 740), "월 적립식은 5년 이상 납입 · 월 150만 원 이하 등", font=small, fill=c(GRAY))
im.save(f'{OUT}/03_{P}_요건.png')

im, d = canvas(900)
d.text((60, 55), "예시 (가상 · 필자 가정)", font=big, fill=c(NAVY))
d.text((60, 120), "실제 고객 사례가 아닙니다", font=body, fill=c(GRAY))
box(d, 190, 140, NAVY, "일시납 연금보험", "8천만 원", "A")
box(d, 350, 140, NAVY, "다른 저축성보험", "5천만 원", "B")
box(d, 510, 140, RED, "계약자 1명당 합계", "1억 3천만 원 · 1억 원 초과", "한도 초과")
d.text((90, 710), "환율이 어떻게 움직였는지와 별개로 한도가 먼저 적용", font=small, fill=c(GRAY))
im.save(f'{OUT}/04_{P}_예시.png')

im, d = canvas(900)
d.text((60, 55), "가입 전에 확인할 것", font=big, fill=c(NAVY))
d.text((60, 120), "계약자 점검", font=body, fill=c(GRAY))
box(d, 190, 110, NAVY, "1", "저축성보험 납입보험료 합계 1억 원 이하?", None)
box(d, 330, 110, GOLD, "2", "10년 안에 확정기간 연금으로 나눠 받는지", None)
box(d, 470, 110, GREEN, "3", "종신형이면 55세 이후 연금 · 중도해지 제한", None)
box(d, 610, 110, RED, "4", "환율이 내리면 원화 환산액이 줄 수 있음", None)
im.save(f'{OUT}/05_{P}_체크.png')

core(f'06_{P}_핵심정리.png', [("1", "환차익과 보험차익은 따로 판단", NAVY), ("2", "일시납 비과세: 1억 원 이하 · 10년 이상", GREEN), ("3", "10년 전 확정기간 연금 수령은 제외", GOLD)])

im, d = canvas(900)
d.text((60, 55), "예시 (가상 · 필자 가정)", font=big, fill=c(NAVY))
d.text((60, 120), "실제 고객 사례가 아닙니다", font=body, fill=c(GRAY))
box(d, 190, 150, NAVY, "일시납 8천만 원 + 다른 보험 5천만 원", "계약자 1명당 합계 1억 3천만 원", "초과")
box(d, 370, 150, GREEN, "합계 1억 원 이하 · 10년 이상 유지", "비과세 요건 중 일부 충족", "충족")
d.text((90, 590), "환율 하락 시 원화 환산액은 줄 수 있음", font=sub, fill=c(NAVY))
d.text((90, 650), "과세 여부는 보험사 · 세무 전문가 확인", font=small, fill=c(GRAY))
im.save(f'{OUT}/t02_{P}_상담.png')

core(f't03_{P}_핵심.png', [("1", "환차익과 보험차익은 따로 판단", NAVY), ("2", "일시납 비과세: 1억 원 이하 · 10년 이상", GREEN), ("3", "10년 전 확정기간 연금 수령은 제외", GOLD)])
print('ok')
