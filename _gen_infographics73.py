from PIL import Image, ImageDraw
from card_generator import load_font, hex_to_rgb
import os
OUT = 'blog_images/2026-12-26_5세대실손전환'
P = '5세대실손전환'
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

cover(f'01_{P}_대표이미지.png', "5세대 실손 전환", "3년간 보험료 50% 할인", "대상기간 2027년 5월 22일까지", "금융위원회 보도자료 · 2026.12.26 확인")
def chart(fn, title, sub_, rows, foot):
    im, d = canvas(900)
    d.text((60, 55), title, font=big, fill=c(NAVY))
    d.text((60, 120), sub_, font=body, fill=c(GRAY))
    for i,(a,b_,r,col) in enumerate(rows):
        box(d, 190+i*180, 150, col, a, b_, r)
    d.text((90, 760), foot, font=sub, fill=c(NAVY))
    im.save(f'{OUT}/{fn}')
for fn in (f'02_{P}_보험료.png', f't01_{P}_보험료.png'):
    chart(fn, "월 보험료 예시", "60대 여성 · 금융위원회 예시", [("1세대 현재","초기 실손","176,982원",NAVY),("5세대 전환","할인 없이","43,241원",GOLD),("전환 할인","3년 동안","21,620원",GREEN)], "회사·나이에 따라 다름")
chart(f'03_{P}_보장.png', "비중증 비급여", "4세대와 5세대 비교", [("연간 한도","5,000만원에서","1,000만원",RED),("입원 자기부담률","30%에서","50%",RED),("중증 비급여","5,000만원 · 30%","유지",GREEN)], "내 계약 약관과 직접 비교")
for fn in (f'04_{P}_주의.png', f't03_{P}_주의.png'):
    chart(fn, "신청 전 확인", "조건을 놓치면 달라집니다", [("기존 계약 해지","실손 외 보장을 해지하면","할인 제외",RED),("철회","지급사유 없으면","6개월",GOLD),("대상기간","2027년","5월 22일",NAVY)], "자세한 조건은 가입한 보험사에 확인")
core(f'05_{P}_핵심정리.png', [("1", "전환 할인 3년 50%, 2027.5.22.까지", NAVY), ("2", "비중증 비급여 1,000만원·자기부담 50%", GOLD), ("3", "기존 계약 해지하면 할인 제외 가능", RED)])
chart(f't02_{P}_상담.png', "예시 (가상 · 필자 해석)", "실제 고객 사례가 아닙니다", [("먼저 볼 것","최근 비급여 사용액",None,GOLD),("바꾼다면","철회 기간 확인",None,GREEN),("안 바꾼다면","선택형 할인특약",None,NAVY)], "전환 권유가 아닙니다")
print('ok')
