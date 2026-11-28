from PIL import Image, ImageDraw
from card_generator import load_font, hex_to_rgb
import os
OUT = 'blog_images/2026-11-29_연금저축세액공제한도'
P = '연금저축세액공제한도'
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

cover(f'01_{P}_대표이미지.png', "연금저축", "세액공제한도", "600만 원 · 합산 900만 원", "소득세법 제59조의3 · 2026.11.29 확인")

im, d = canvas(900)
d.text((60, 55), "연금계좌 세액공제 한도", font=big, fill=c(NAVY))
d.text((60, 120), "소득세법 제59조의3 제1항", font=body, fill=c(GRAY))
box(d, 190, 140, GOLD, "연금저축계좌", "납입액 중 공제 인정 한도", "600만 원")
box(d, 360, 140, NAVY, "연금저축 600만 원 이내 + 퇴직연금계좌", "합산 공제 인정 한도", "900만 원")
box(d, 530, 140, GRAY, "연금계좌 납입 한도(공제와 별개)", "시행령 제40조의2", "1,800만 원")
im.save(f'{OUT}/02_{P}_한도.png')

im, d = canvas(900)
d.text((60, 55), "공제율과 최대 공제 세액", font=big, fill=c(NAVY))
d.text((60, 120), "필자 계산 · 지방소득세 제외", font=body, fill=c(GRAY))
box(d, 190, 150, GREEN, "총급여 5,500만 원 이하 (공제율 15%)", "600만 원 90만 원 · 900만 원 135만 원", "15%")
box(d, 370, 150, NAVY, "그 외 (공제율 12%)", "600만 원 72만 원 · 900만 원 108만 원", "12%")
d.text((90, 590), "종합소득금액 4,500만 원 이하도 15%", font=sub, fill=c(NAVY))
d.text((90, 650), "낼 세금이 적으면 돌려받는 금액도 줄 수 있음", font=small, fill=c(GRAY))
im.save(f'{OUT}/03_{P}_공제율.png')

im, d = canvas(900)
d.text((60, 55), "연말에 확인할 것", font=big, fill=c(NAVY))
d.text((60, 120), "올해분은 12월 31일 전에", font=body, fill=c(GRAY))
box(d, 190, 120, NAVY, "1", "올해 납입액 확인 (연금저축 · 퇴직연금)", None)
box(d, 340, 120, GOLD, "2", "남은 한도 계산 (600만 원 · 900만 원)", None)
box(d, 490, 120, GREEN, "3", "내 공제율 확인 (15% 또는 12%)", None)
box(d, 640, 120, RED, "4", "금융회사 마감 시각 확인", None)
im.save(f'{OUT}/04_{P}_연말체크.png')

core(f'05_{P}_핵심정리.png', [("1", "연금저축 600만 원, 합산 900만 원까지 공제", NAVY), ("2", "공제율 12%, 총급여 5,500만 원 이하 15%", GOLD), ("3", "올해 한도는 12월 31일 전에 채우기", GREEN)])

cover('t01_연금저축세액공제한도_한도.png', "연금저축 연말", "얼마까지 넣나", "600만 원 · 900만 원", "소득세법 제59조의3 · 2026.11.29 확인")

im, d = canvas(900)
d.text((60, 55), "예시: 총급여 6,000만 원 (필자 계산)", font=big, fill=c(NAVY))
d.text((60, 120), "올해 연금저축 400만 원 납입, 공제율 12%", font=body, fill=c(GRAY))
box(d, 190, 150, GOLD, "연금저축 200만 원 추가", "600만 원 한도까지 채움", "+24만 원")
box(d, 370, 150, NAVY, "IRP 300만 원 추가", "합산 900만 원까지 채움", "+36만 원")
d.text((90, 590), "한도를 넘겨 넣어도 공제는 한도까지", font=sub, fill=c(NAVY))
d.text((90, 650), "지방소득세는 제외한 계산", font=small, fill=c(GRAY))
im.save(f'{OUT}/t02_{P}_상담.png')

core(f't03_{P}_핵심.png', [("1", "연금저축 600만 원, 합산 900만 원", NAVY), ("2", "공제율 12%, 총급여 5,500만 원 이하 15%", GOLD), ("3", "12월 31일 전에 올해 한도 확인", GREEN)])
print('ok')
