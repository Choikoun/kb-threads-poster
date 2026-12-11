from PIL import Image, ImageDraw
from card_generator import load_font, hex_to_rgb
import os
OUT = 'blog_images/2026-12-11_퇴직연금수령방법'
P = '퇴직연금수령방법'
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

cover(f'01_{P}_대표이미지.png', "퇴직연금", "수령방법", "55세 전 퇴직 · IRP 이전이 원칙", "근로자퇴직급여 보장법 제17조 · 2026.12.11 확인")

im, d = canvas(900)
d.text((60, 55), "연금과 일시금", font=big, fill=c(NAVY))
d.text((60, 120), "근로자퇴직급여 보장법 제17조 제1항", font=body, fill=c(GRAY))
box(d, 190, 150, GREEN, "연금", "55세 이상 · 가입기간 10년 이상", "5년 이상 지급")
box(d, 380, 150, GOLD, "일시금", "연금 요건 미충족 또는 일시금 원하는 가입자", "선택 가능")
d.text((90, 620), "급여 지급 사유 발생일부터 14일 이내 지급", font=sub, fill=c(NAVY))
d.text((90, 680), "특별한 사정이 있으면 합의로 기일 연장 가능", font=small, fill=c(GRAY))
im.save(f'{OUT}/02_{P}_연금일시금.png')

def irp(fn):
    im, d = canvas(900)
    d.text((60, 55), "급여는 어디로 이전되나요", font=big, fill=c(NAVY))
    d.text((60, 120), "법 제17조 제4항·제5항 · 시행령 제9조", font=body, fill=c(GRAY))
    box(d, 190, 120, NAVY, "원칙", "가입자가 지정한 IRP 계정으로 이전", "IRP")
    box(d, 330, 120, GOLD, "계정을 지정하지 않으면", "가입자 명의 IRP 계정으로 이전", "본인 IRP")
    box(d, 470, 120, GREEN, "예외 1", "55세 이후 퇴직 · 사망 · 담보대출 상환", "이전 안 함")
    box(d, 610, 120, GRAY, "예외 2", "고시 금액 이하 · 다른 법령 공제 · 외국인 출국", "이전 안 함")
    im.save(f'{OUT}/{fn}')
irp(f'03_{P}_IRP이전.png')
irp(f't01_{P}_IRP이전.png')

im, d = canvas(900)
d.text((60, 55), "받는 순서", font=big, fill=c(NAVY))
d.text((60, 120), "퇴직 전에 정리", font=body, fill=c(GRAY))
box(d, 190, 110, NAVY, "1", "내 제도 확인: DB · DC · 퇴직금", None)
box(d, 330, 110, GOLD, "2", "지급 사유 발생일부터 14일 이내 지급", None)
box(d, 470, 110, GREEN, "3", "급여 받을 IRP 계정 지정 (미지정 시 본인 IRP)", None)
box(d, 610, 110, RED, "4", "연금 또는 일시금 선택 · 요건 확인", None)
im.save(f'{OUT}/04_{P}_순서.png')

core(f'05_{P}_핵심정리.png', [("1", "연금: 55세 이상 · 가입 10년 · 5년 이상 지급", NAVY), ("2", "55세 전 퇴직은 IRP 이전이 원칙", GOLD), ("3", "55세 이후 퇴직 등은 이전 예외", GREEN)])

im, d = canvas(900)
d.text((60, 55), "예시 (가상 · 필자 가정)", font=big, fill=c(NAVY))
d.text((60, 120), "실제 고객 사례가 아닙니다", font=body, fill=c(GRAY))
box(d, 190, 150, GOLD, "52세 퇴직 · 고시 금액 초과", "55세 이후 예외 아님 · IRP 이전이 원칙", "IRP 이전")
box(d, 370, 150, GREEN, "57세 퇴직", "55세 이후 퇴직 예외 · 연금은 가입 10년 확인", "예외")
d.text((90, 590), "고시 금액 수치는 확인하지 못함", font=sub, fill=c(NAVY))
d.text((90, 650), "내 조건은 퇴직연금사업자 · 회사 확인", font=small, fill=c(GRAY))
im.save(f'{OUT}/t02_{P}_상담.png')

core(f't03_{P}_핵심.png', [("1", "연금: 55세 이상 · 가입 10년 · 5년 이상 지급", NAVY), ("2", "55세 전 퇴직은 IRP 이전이 원칙", GOLD), ("3", "55세 이후 퇴직 등은 이전 예외", GREEN)])
print('ok')
