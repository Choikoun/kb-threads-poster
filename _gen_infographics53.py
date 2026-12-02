from PIL import Image, ImageDraw
from card_generator import load_font, hex_to_rgb
import os
OUT = 'blog_images/2026-12-02_연금저축연금수령'
P = '연금저축연금수령'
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

cover(f'01_{P}_대표이미지.png', "연금저축", "연금수령 조건", "55세 · 5년 · 한도", "소득세법 시행령 제40조의2 · 2026.12.02 확인")

def req(fn):
    im, d = canvas(900)
    d.text((60, 55), "연금수령 3요건", font=big, fill=c(NAVY))
    d.text((60, 120), "시행령 제40조의2 제3항 · 모두 충족", font=body, fill=c(GRAY))
    box(d, 190, 140, NAVY, "55세 이후 개시 신청", "연금계좌취급자에게 신청한 뒤 인출", "55세")
    box(d, 360, 140, GOLD, "가입일부터 5년 경과", "이연퇴직소득이 있으면 예외", "5년")
    box(d, 530, 140, GREEN, "연금수령한도 이내", "과세기간 개시일 기준 계산", "한도")
    im.save(f'{OUT}/{fn}')
req(f'02_{P}_요건.png')
req(f't01_{P}_요건.png')

im, d = canvas(900)
d.text((60, 55), "한도를 넘기면", font=big, fill=c(NAVY))
d.text((60, 120), "시행령 제40조의2 제5항, 제40조의3 제3항", font=body, fill=c(GRAY))
box(d, 190, 150, GREEN, "한도 이내 인출", "연금수령으로 인정", "연금수령")
box(d, 370, 150, RED, "한도 초과 인출", "초과분은 연금외수령으로 봄", "연금외수령")
d.text((90, 590), "초과 인출 시 연금수령분이 먼저 나가는 것으로 봄", font=sub, fill=c(NAVY))
d.text((90, 650), "연금외수령 세율은 이 글에서 확인하지 못함", font=small, fill=c(GRAY))
im.save(f'{OUT}/03_{P}_한도초과.png')

im, d = canvas(900)
d.text((60, 55), "수령 전에 확인할 것", font=big, fill=c(NAVY))
d.text((60, 120), "금융회사에서 조회", font=body, fill=c(GRAY))
box(d, 190, 120, NAVY, "1", "만 55세가 되는 시점과 가입일", None)
box(d, 340, 120, GOLD, "2", "가입일부터 5년 경과 여부", None)
box(d, 490, 120, GREEN, "3", "올해 연금수령한도 조회", None)
box(d, 640, 120, RED, "4", "연금소득 연 1,500만 원 이하인지", None)
im.save(f'{OUT}/04_{P}_체크.png')

core(f'05_{P}_핵심정리.png', [("1", "55세 이후 신청, 가입 5년, 한도 이내", NAVY), ("2", "한도 초과분은 연금외수령으로 봄", GOLD), ("3", "연금소득 연 1,500만 원 이하 분리과세", GREEN)])

im, d = canvas(900)
d.text((60, 55), "예시: 만 56세, 가입 7년 (가상)", font=big, fill=c(NAVY))
d.text((60, 120), "실제 고객 사례가 아닙니다", font=body, fill=c(GRAY))
box(d, 190, 150, GREEN, "55세 이후 · 가입 5년 경과", "두 요건 충족", "충족")
box(d, 370, 150, GOLD, "개시 신청 + 올해 한도 조회", "한도 안에서 받으면 연금수령", "신청")
d.text((90, 590), "한도 계산식은 금융회사 안내로 확인", font=sub, fill=c(NAVY))
d.text((90, 650), "초과분은 연금외수령", font=small, fill=c(GRAY))
im.save(f'{OUT}/t02_{P}_상담.png')

core(f't03_{P}_핵심.png', [("1", "55세 이후 신청, 가입 5년, 한도 이내", NAVY), ("2", "한도 초과분은 연금외수령", GOLD), ("3", "연금소득 연 1,500만 원 이하 분리과세", GREEN)])
print('ok')
