from PIL import Image, ImageDraw
from card_generator import load_font, hex_to_rgb
import os
OUT = 'blog_images/2026-12-10_달러연금생활자금'
P = '달러연금생활자금'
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

cover(f'01_{P}_대표이미지.png', "달러연금보험", "생활자금 받을까 쌓을까", "연금강화 보너스 · 해지 조건", "상품요약서 2026.7.15 · 2026.12.10 확인")

def st(fn):
    im, d = canvas(900)
    d.text((60, 55), "상품 형 구분", font=big, fill=c(NAVY))
    d.text((60, 120), "사업방법서 기준 · 각 형은 기본형 / 연금강화형", font=body, fill=c(GRAY))
    box(d, 190, 110, NAVY, "1형  생활자금형", "10년 이율확정 · 만 120개월까지 매월", "10년")
    box(d, 320, 110, GOLD, "2형  거치형", "10년 이율확정 · 생활자금 없음", "10년")
    box(d, 450, 110, NAVY, "3형  생활자금형", "20년 이율확정 · 만 240개월까지 매월", "20년")
    box(d, 580, 110, GOLD, "4형  거치형", "20년 이율확정 · 생활자금 없음", "20년")
    d.text((90, 740), "생활자금은 받지 않고 적립이율로 쌓아둘 수 있음", font=small, fill=c(GRAY))
    im.save(f'{OUT}/{fn}')
st(f'02_{P}_구조.png')
st(f't01_{P}_구조.png')

im, d = canvas(900)
d.text((60, 55), "연금강화보너스 (연금강화형만)", font=big, fill=c(NAVY))
d.text((60, 120), "일시납 보험료 x 비율 · 발생일에 유효한 계약만", font=body, fill=c(GRAY))
box(d, 190, 140, GREEN, "10년 이율확정형 · 이율확정 종료 시점", "일시납 보험료의 15%", "15%")
box(d, 360, 140, GOLD, "10년형 · 연금개시 시점", "보험기간 15년 미만 2% · 15년 이상 5%", "2~5%")
box(d, 530, 140, NAVY, "20년 이율확정형", "이율확정 종료 25% · 연금개시 10%", "25%")
d.text((90, 740), "보너스 발생일 전에 해지하면 받지 못함", font=small, fill=c(GRAY))
im.save(f'{OUT}/03_{P}_보너스.png')

im, d = canvas(900)
d.text((60, 55), "이율확정기간 중 해지하면", font=big, fill=c(NAVY))
d.text((60, 120), "시장가격조정률(MVA) 적용", font=body, fill=c(GRAY))
box(d, 190, 140, RED, "해약환급금 = 적립액 x (1 - MVA)", "가입 시점 · 해지 시점 공시이율 차이로 계산", "MVA")
box(d, 360, 140, GOLD, "최고한도", "10년형 20% · 20년형 30%", "20% · 30%")
box(d, 530, 140, GREEN, "생활자금형의 이미 발생한 생활자금", "MVA 적용하지 않음", "제외")
d.text((90, 740), "공시이율 최저보증 이율확정기간 1.0% · 이후 0.5%", font=small, fill=c(GRAY))
im.save(f'{OUT}/04_{P}_해지.png')

im, d = canvas(900)
d.text((60, 55), "가입 전에 확인할 것", font=big, fill=c(NAVY))
d.text((60, 120), "계약자 점검", font=body, fill=c(GRAY))
box(d, 190, 110, NAVY, "1", "생활자금을 받을지 쌓아둘지 먼저 정하기", None)
box(d, 330, 110, GOLD, "2", "보너스 발생일 전 해지 불이익 확인", None)
box(d, 470, 110, GREEN, "3", "저축성보험 납입 합계 1억 원 이하 · 10년 유지", None)
box(d, 610, 110, RED, "4", "달러 상품 · 환율 하락 시 원화 환산액 감소", None)
im.save(f'{OUT}/05_{P}_체크.png')

core(f'06_{P}_핵심정리.png', [("1", "생활자금은 받아도 · 쌓아도 됨", NAVY), ("2", "연금강화 보너스 10년 시점 15%", GOLD), ("3", "이율확정 중 해지하면 MVA 적용", RED)])

im, d = canvas(900)
d.text((60, 55), "예시 (가상 · 필자 가정)", font=big, fill=c(NAVY))
d.text((60, 120), "실제 고객 사례가 아닙니다", font=body, fill=c(GRAY))
box(d, 190, 150, GREEN, "일시납 10만 달러 · 10년형 연금강화형", "10년 시점 보너스 = 10만 달러 x 15%", "1.5만 달러")
box(d, 370, 150, RED, "10년 전에 해지하면", "보너스 없음 · MVA 적용 가능", "미지급")
d.text((90, 590), "계산식은 사업방법서 연금강화보너스 조항", font=sub, fill=c(NAVY))
d.text((90, 650), "실제 조건은 보험사 · 상품설명서 확인", font=small, fill=c(GRAY))
im.save(f'{OUT}/t02_{P}_상담.png')

core(f't03_{P}_핵심.png', [("1", "생활자금은 받아도 · 쌓아도 됨", NAVY), ("2", "연금강화 보너스 10년 시점 15%", GOLD), ("3", "이율확정 중 해지하면 MVA 적용", RED)])
print('ok')
