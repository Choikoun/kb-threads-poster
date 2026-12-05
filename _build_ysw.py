import re, json, ast, sys
ID = 'ysw'
TNO = sys.argv[1]
NL = chr(10)
blk = open('_ysw_block.txt', encoding='utf-8').read()
s = open('promo_1022_ig_post.py', encoding='utf-8').read()
assert 'YSW = {' not in s
a = "if __name__ == '__main__':" + NL + "    mode = sys.argv[1]"
assert s.count(a) == 1
s = s.replace(a, blk + a)
assert "('ysm', YSM))" in s and "'ysm': YSM}[mode]" in s and "'ysm': '연말정산의료비 블로그 요약 카드'}" in s
s = s.replace("('ysm', YSM))", "('ysm', YSM), ('ysw', YSW))")
s = s.replace("'ysm': YSM}[mode]", "'ysm': YSM, 'ysw': YSW}[mode]")
s = s.replace("'ysm': '연말정산의료비 블로그 요약 카드'}", "'ysm': '연말정산의료비 블로그 요약 카드', 'ysw': '연말정산월세 블로그 요약 카드'}")
ast.parse(s)
open('promo_1022_ig_post.py', 'w', encoding='utf-8').write(s)

p = 'timed_social/schedule.json'
d = json.load(open(p, encoding='utf-8'))
d['2026-12-05'] = ID
json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

r = open('ysm_anim_reels_post.py', encoding='utf-8').read()
head = r[:r.index('TITLE =')].replace('연말정산 의료비 릴스', '연말정산 월세 릴스').replace('소득세법 제59조의4, 시행령 제118조의5', '조세특례제한법 제95조의2, 시행령 제95조')
body = """TITLE = '연말정산 월세 블로그 유도 릴스(애니메이션)'

SCENES = [
    dict(kind='list', title='연말정산 월세', big='연 1천만 원까지 · 15% 또는 17%', small='조세특례제한법 제95조의2', col=GOLD,
         items=['무주택 세대의 세대주', '총급여 8천만 원 이하', '월세 15% 세액공제, 5천500만 원 이하는 17%'],
         say='월세 세액공제는 무주택 세대의 세대주로 총급여 8천만 원 이하인 근로자가 받습니다. 공제율은 15%이고, 총급여 5천500만 원 이하 등이면 17%입니다.'),
    dict(kind='list', title='주택 요건', big='기준시가 4억 원 이하', small='시행령 제95조 제2항', col=GREEN,
         items=['국민주택규모 또는 기준시가 4억 원 이하', '오피스텔과 고시원도 포함', '계약서 주소와 주민등록 주소가 같을 것'],
         say='주택은 국민주택규모이거나 기준시가 4억 원 이하여야 하고, 오피스텔과 고시원도 포함합니다. 임대차계약서 주소와 주민등록 주소가 같아야 합니다.'),
    dict(kind='list', title='얼마나 돌려받나', big='월세 600만 원이면', small='필자 가정 · 지방소득세 제외', col=RED,
         items=['월 50만 원 × 12개월 = 600만 원', '17%면 102만 원', '15%면 90만 원'],
         say='필자 가정으로 월세가 월 50만 원이면 연 600만 원입니다. 17%면 102만 원, 15%면 90만 원입니다. 월세는 연 1천만 원까지만 인정합니다.'),
    dict(kind='cta', title='저장해두세요', big='우리 세대 무주택 맞나요?', small='환급액은 홈택스 · 세무 전문가 확인', col=GOLD,
         panel='프로필 링크 → 블로그에 전체 정리',
         say='저장해 두세요. 12월 31일 현재 우리 세대에 주택 소유자가 없는지 확인하고, 환급액은 홈택스나 세무 전문가에게 확인하셔야 합니다.'),
]

CAPTION = '''연말정산 월세 세액공제를 한 번에 정리했습니다.

1. 조세특례제한법 제95조의2: 무주택 세대의 세대주, 총급여 8천만 원 이하 근로자가 낸 월세의 15%를 세액공제합니다.
2. 총급여 5천500만 원 이하이고 종합소득금액 4천500만 원 이하이면 17%, 월세는 연 1천만 원까지입니다.
3. 주택은 국민주택규모 또는 기준시가 4억 원 이하이고, 계약서 주소와 주민등록 주소가 같아야 합니다(시행령 제95조).

자세한 내용은 블로그에 정리해두었습니다. 내 공제 가능 여부는 홈택스나 세무 전문가에게 확인하세요. 특정 상품 가입을 권유하지 않습니다.

#연말정산 #월세세액공제 #월세공제 #무주택세대주'''


def main():
    K.publish(SCENES, CAPTION, TITLE)


if __name__ == '__main__':
    K.make_video(SCENES, os.environ.get('KB_OUT') or 'npa_anim_test.mp4')
"""
open('ysw_anim_reels_post.py', 'w', encoding='utf-8').write(head + body)
ast.parse(open('ysw_anim_reels_post.py', encoding='utf-8').read())

t = json.load(open('timed_social/ysm.json', encoding='utf-8'))
t.update({
    "key": "yearend_monthly_rent", "date": "2026-12-05",
    "title_match": "연말정산 월세 세액공제, 총급여 8천만 원",
    "title": "연말정산 월세 세액공제, 총급여 8천만 원 이하 무주택 세대주가 월세 1천만 원까지 15% 또는 17%를 공제받습니다",
    "tistory": "https://freedom-of-economic.tistory.com/" + TNO, "topic_tag": "연말정산",
    "reel_module": "ysw_anim_reels_post", "ig_mode": "ysw",
    "naver_url": "https://blog.naver.com/sobok__biz/224505268338",
    "threads_text": "총급여 5천만 원 직장인이 월세로 한 달 50만 원씩 냈다면 연말정산에서 얼마를 돌려받을까?" + NL + NL + "연 600만 원이고 총급여 5천500만 원 이하에 종합소득금액 4천500만 원 이하면 17%라서 102만 원이야. 그런데 무주택 세대의 세대주여야 하고, 같이 사는 가족이 집을 가지고 있으면 무주택 요건에 걸릴 수 있어." + NL + NL + "12월 31일 현재 우리 세대 무주택인지 확인해 봤어?",
    "comment": "월세 공제 요건은 블로그에 정리해 뒀어 {url}",
})
json.dump(t, open('timed_social/ysw.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

c = open('_clip_ysm.py', encoding='utf-8').read()
c = re.sub(r'desc = ".*"' + NL, 'desc = "연말정산 월세 세액공제는 조세특례제한법 제95조의2에 따라 과세기간 종료일 현재 무주택 세대의 세대주로서 총급여 8천만 원 이하인 근로자가 낸 월세의 15%를 세액공제하고, 총급여 5천500만 원 이하이고 종합소득금액 4천500만 원 이하이면 17%를 적용합니다. 월세는 연 1천만 원까지만 인정합니다. 내 공제 가능 여부는 홈택스나 세무 전문가에게 확인하세요. 특정 상품 가입을 권유하지 않습니다. #연말정산 #월세세액공제 #월세공제"' + NL, c)
assert "'연말정산 의료비 공제, 총급여의 3%를'" in c
c = c.replace("'연말정산 의료비 공제, 총급여의 3%를'", "'연말정산 월세 세액공제, 총급여 8천만 원'")
open('_clip_ysw.py', 'w', encoding='utf-8').write(c)
print('ok')
