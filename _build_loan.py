import re, json, ast, sys
ID = 'loan'
TNO = sys.argv[1]
NL = chr(10)
URL = 'https://blog.naver.com/sobok__biz/224536024172'
T = "보험약관대출 안 갚으면 어떻게 될까, 원리금이 해지환급금을 넘으면 해지될 수 있습니다"
MATCH = '보험약관대출 안 갚으면'
blk = open('_loan_block.txt', encoding='utf-8').read()
s = open('promo_1022_ig_post.py', encoding='utf-8').read()
assert 'LOAN = {' not in s
a = "if __name__ == '__main__':" + NL + "    mode = sys.argv[1]"
assert s.count(a) == 1
s = s.replace(a, blk + a)
for old, new in [("('rvv', RVV))", "('rvv', RVV), ('loan', LOAN))"), ("'rvv': RVV}[mode]", "'rvv': RVV, 'loan': LOAN}[mode]"),
                 ("'rvv': '보험부활 블로그 요약 카드'}", "'rvv': '보험부활 블로그 요약 카드', 'loan': '약관대출 블로그 요약 카드'}")]:
    assert old in s
    s = s.replace(old, new)
ast.parse(s)
open('promo_1022_ig_post.py', 'w', encoding='utf-8').write(s)

p = 'timed_social/schedule.json'
d = json.load(open(p, encoding='utf-8'))
d['2026-12-30'] = ID
json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

r = open('rvv_anim_reels_post.py', encoding='utf-8').read()
head = r[:r.index('TITLE =')].replace('보험부활 릴스', '약관대출 릴스').replace('상법 제650조의2·생명보험 표준약관', '금융감독원 보험 가입 후 안내')
body = """TITLE = '보험약관대출 블로그 유도 릴스(애니메이션)'

SCENES = [
    dict(kind='list', title='약관대출', big='안 갚으면?', small='해지환급금 범위 대출', col=RED,
         items=['갚는 날을 미룸', '이자가 쌓임', '잔액이 커짐'],
         say='보험약관대출을 받고 갚지 않으면 어떻게 될까요.'),
    dict(kind='list', title='두 가지', big='차감과 해지', small='원리금 확인', col=GOLD,
         items=['보험금에서 원리금 차감', '환급금 초과 시 해지 가능', '해지되면 보장 종료'],
         say='보험금을 받을 때 남은 원금과 이자가 빠집니다. 원리금이 해지환급금을 넘으면 계약이 해지될 수도 있습니다.'),
    dict(kind='cta', title='저장해두세요', big='잔액 확인', small='자동대출납입도 확인', col=GREEN,
         panel='프로필 링크 → 블로그에 전체 정리',
         say='저장해 두고, 지금 대출 잔액부터 확인하세요.'),
]

CAPTION = '''보험약관대출, 갚지 않으면 보험금에서 빠집니다.

원리금이 해지환급금을 넘으면 계약이 해지될 수 있습니다(금융감독원 안내). 상품마다 조건이 다르니 약관을 확인하세요. 특정 상품의 가입이나 대출을 권하지 않습니다.

#보험약관대출 #보험계약대출 #해지환급금'''


def main():
    K.publish(SCENES, CAPTION, TITLE)


if __name__ == '__main__':
    K.make_video(SCENES, os.environ.get('KB_OUT') or 'npa_anim_test.mp4')
"""
open('loan_anim_reels_post.py', 'w', encoding='utf-8').write(head + body)
ast.parse(head + body)

t = json.load(open('timed_social/rvv.json', encoding='utf-8'))
t.update({
    "key": "policy_loan", "date": "2026-12-30", "title_match": MATCH, "title": T,
    "tistory": "https://freedom-of-economic.tistory.com/" + TNO, "topic_tag": "보험",
    "reel_module": "loan_anim_reels_post", "ig_mode": "loan", "naver_url": URL,
    "threads_text": "보험에서 빌린 돈은 내 돈이니까 안 갚아도 된다고 생각하기 쉬워." + NL + NL + "근데 보험금 받을 때 원금+이자가 그대로 빠지고, 해지환급금보다 커지면 계약이 해지될 수도 있어.",
    "comment": "확인할 순서는 여기 {url}",
})
json.dump(t, open('timed_social/loan.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

c = open('_clip_rvv.py', encoding='utf-8').read()
c, n = re.subn(r'desc = ".*"' + NL, 'desc = "보험약관대출은 갚지 않으면 보험금이나 해지환급금에서 원리금이 빠지고, 원리금이 해지환급금을 넘으면 계약이 해지될 수 있습니다. 상품마다 조건이 다르니 약관을 확인하세요. 특정 상품의 가입이나 대출을 권하지 않습니다. #보험약관대출 #보험계약대출"' + NL, c)
assert n == 1 and "'보험 실효 부활, 해약환급금'" in c
c = c.replace("'보험 실효 부활, 해약환급금'", repr(MATCH))
open('_clip_loan.py', 'w', encoding='utf-8').write(c)

q = json.load(open('answers.json', encoding='utf-8'))
q.append({"id": "policy-loan-unpaid", "q": "보험약관대출을 갚지 않으면 어떻게 되나요?",
          "a": "보험금이나 해지환급금을 받을 때 대출 원금과 이자가 빠지며, 원리금이 해지환급금을 초과하면 계약이 해지될 수 있습니다.",
          "points": ["보험약관대출은 해지환급금 범위 안에서 받는 대출입니다.", "보험사 계약대출처럼 금리 기준이 미리 정해진 상품은 금리인하요구권 대상이 아닙니다.",
                     "자동대출납입을 오래 쓰면 대출 잔액이 늘어납니다.", "대출 가능 여부와 조건은 상품마다 다를 수 있어 약관이 우선입니다."],
          "sources": [["금융감독원: 보험 가입 후 기본사항", "https://law.fss.or.kr/main/prc/is/sub/is015.jsp?menuNo=900419"]],
          "checked": "2026-12-30", "blog": URL})
json.dump(q, open('answers.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok')
