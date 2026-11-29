from PIL import Image, ImageDraw
from card_generator import load_font, hex_to_rgb
import os
OUT = 'blog_images/2026-11-30_IRP중도인출'
P = 'IRP중도인출'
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

cover(f'01_{P}_대표이미지.png', "IRP 중도인출", "시행령이 정한 사유만", "주택 · 전세 · 의료비", "근로자퇴직급여 보장법 시행령 제18조 · 2026.11.30 확인")
cover('t01_IRP중도인출_사유.png', "IRP 중도인출", "언제 되나", "사유 6가지", "시행령 제18조 · 2026.11.30 확인")

im, d = canvas(1000)
d.text((60, 55), "중도인출 사유 (시행령 제18조 제2항)", font=big, fill=c(NAVY))
d.text((60, 120), "해당 서류는 금융회사에 제출", font=body, fill=c(GRAY))
box(d, 190, 100, NAVY, "주택 구입", "무주택자 본인 명의", None)
box(d, 310, 100, GOLD, "전세금 · 보증금", "무주택자 · 한 사업 근로 중 1회", None)
box(d, 430, 100, GREEN, "의료비", "6개월 이상 요양 · 본인 배우자 부양가족", None)
box(d, 550, 100, RED, "재난 피해", "재난으로 피해를 입은 경우", None)
box(d, 670, 100, NAVY, "파산 · 개인회생", "신청일부터 5년 이내", None)
box(d, 790, 100, GOLD, "담보대출 원리금 상환", "고시 사유 · 상환 필요 금액 이하", None)
im.save(f'{OUT}/02_{P}_사유.png')

im, d = canvas(900)
d.text((60, 55), "인출하면 세금은", font=big, fill=c(NAVY))
d.text((60, 120), "소득세법 제20조의3 · 제21조 · 제129조", font=body, fill=c(GRAY))
box(d, 190, 150, RED, "세액공제 받은 납입액과 운용수익", "연금외수령 = 기타소득", "15%")
box(d, 370, 150, NAVY, "인출 순서 (시행령 제40조의3)", "공제 안 받은 금액 → 이연퇴직소득 → 공제받은 금액", None)
d.text((90, 590), "지방소득세 포함 세율은 확인하지 못함", font=small, fill=c(GRAY))
im.save(f'{OUT}/03_{P}_세금.png')

im, d = canvas(900)
d.text((60, 55), "인출 전 확인할 것", font=big, fill=c(NAVY))
box(d, 190, 120, NAVY, "1", "내 사유가 시행령 제18조 제2항에 해당하는지", None)
box(d, 340, 120, GOLD, "2", "세액공제 받은 금액이 있는지", None)
box(d, 490, 120, GREEN, "3", "담보대출 가능 여부 비교", None)
box(d, 640, 120, RED, "4", "금융회사 필요 서류 확인", None)
im.save(f'{OUT}/04_{P}_체크.png')

core(f'05_{P}_핵심정리.png', [("1", "시행령 제18조 사유일 때만 중도인출", NAVY), ("2", "학자금 · 혼례비 · 장례비는 담보대출 사유", GOLD), ("3", "공제받은 금액 인출 시 기타소득 15%", RED)])

im, d = canvas(900)
d.text((60, 55), "학자금이 급할 때 (가상 예시)", font=big, fill=c(NAVY))
d.text((60, 120), "중도인출 사유에는 없음", font=body, fill=c(GRAY))
box(d, 190, 150, RED, "중도인출", "학자금은 제18조 사유에 없음", "불가")
box(d, 370, 150, GREEN, "담보대출", "학자금은 제2조 담보제공 사유", "확인")
d.text((90, 590), "가능 여부와 한도는 금융회사에 확인", font=sub, fill=c(NAVY))
im.save(f'{OUT}/t02_{P}_상담.png')

core(f't03_{P}_핵심.png', [("1", "시행령 제18조 사유일 때만 인출", NAVY), ("2", "학자금 · 혼례비는 담보대출 사유", GOLD), ("3", "공제받은 금액 인출 시 15% 원천징수", RED)])
print('ok')
