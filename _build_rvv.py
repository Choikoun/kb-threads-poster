import re, json, ast, sys
ID = 'rvv'
TNO = sys.argv[1]
NL = chr(10)
URL = 'https://blog.naver.com/sobok__biz/224535353228'
T = "보험 실효 부활, 해약환급금을 안 받았다면 해지일부터 3년 안에 청약할 수 있습니다"
MATCH = '보험 실효 부활, 해약환급금'
blk = open('_rvv_block.txt', encoding='utf-8').read()
s = open('promo_1022_ig_post.py', encoding='utf-8').read()
assert 'RVV = {' not in s
a = "if __name__ == '__main__':" + NL + "    mode = sys.argv[1]"
assert s.count(a) == 1
s = s.replace(a, blk + a)
for old, new in [("('cool', COOL))", "('cool', COOL), ('rvv', RVV))"), ("'cool': COOL}[mode]", "'cool': COOL, 'rvv': RVV}[mode]"),
                 ("'cool': '청약철회 블로그 요약 카드'}", "'cool': '청약철회 블로그 요약 카드', 'rvv': '보험부활 블로그 요약 카드'}")]:
    assert old in s
    s = s.replace(old, new)
ast.parse(s)
open('promo_1022_ig_post.py', 'w', encoding='utf-8').write(s)

p = 'timed_social/schedule.json'
d = json.load(open(p, encoding='utf-8'))
d['2026-12-29'] = ID
json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

r = open('cool_anim_reels_post.py', encoding='utf-8').read()
head = r[:r.index('TITLE =')].replace('청약철회 릴스', '보험부활 릴스').replace('금융소비자보호법 제46조', '상법 제650조의2·생명보험 표준약관')
body = """TITLE = '보험 실효 부활 블로그 유도 릴스(애니메이션)'

SCENES = [
    dict(kind='list', title='해지됐다면', big='끝일까요?', small='보험료 미납 해지', col=RED,
         items=['보험료가 밀림', '납입 독촉', '계약 해지'],
         say='보험료를 못 내서 보험이 해지됐다면, 다시 살릴 수 있을까요.'),
    dict(kind='list', title='부활', big='3년 안에', small='해약환급금 미수령', col=GOLD,
         items=['해지된 날부터 3년', '밀린 보험료와 이자', '회사의 승낙 필요'],
         say='해약환급금을 받지 않았다면, 해지된 날부터 삼 년 안에 부활을 청약할 수 있습니다. 밀린 보험료와 이자를 내고, 회사의 승낙을 받아야 합니다.'),
    dict(kind='cta', title='저장해두세요', big='내 계약 확인', small='공백 사고는 보장 안 됨', col=GREEN,
         panel='프로필 링크 → 블로그에 전체 정리',
         say='해지돼 있던 동안의 사고는 보장되지 않습니다. 저장해 두고 내 계약부터 확인하세요.'),
]

CAPTION = '''보험료 미납으로 해지된 보험, 다시 살릴 수 있습니다.

해약환급금을 받지 않았다면 해지된 날부터 3년 안에 부활을 청약할 수 있습니다. 회사의 승낙이 필요하고 공백 기간의 사고는 보장되지 않습니다. 특정 상품의 가입이나 해지를 권하지 않습니다.

#보험실효 #보험부활 #보험료미납'''


def main():
    K.publish(SCENES, CAPTION, TITLE)


if __name__ == '__main__':
    K.make_video(SCENES, os.environ.get('KB_OUT') or 'npa_anim_test.mp4')
"""
open('rvv_anim_reels_post.py', 'w', encoding='utf-8').write(head + body)
ast.parse(head + body)

t = json.load(open('timed_social/cool.json', encoding='utf-8'))
t.update({
    "key": "revival", "date": "2026-12-29", "title_match": MATCH, "title": T,
    "tistory": "https://freedom-of-economic.tistory.com/" + TNO, "topic_tag": "보험",
    "reel_module": "rvv_anim_reels_post", "ig_mode": "rvv", "naver_url": URL,
    "threads_text": "보험료 몇 번 밀려서 해지된 보험, 그냥 끝난 줄 알지?" + NL + NL + "해약환급금을 안 받았으면 3년 안에 다시 살려달라고 할 수 있어." + NL + NL + "다만 죽어 있던 동안 생긴 사고는 안 돼.",
    "comment": "내야 하는 돈이랑 확인할 것 {url}",
})
json.dump(t, open('timed_social/rvv.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

c = open('_clip_cool.py', encoding='utf-8').read()
c, n = re.subn(r'desc = ".*"' + NL, 'desc = "보험료 미납으로 해지된 보험은 해약환급금을 받지 않았다면 해지된 날부터 3년 안에 부활을 청약할 수 있습니다. 회사 승낙이 필요하고 공백 기간 사고는 보장되지 않습니다. 특정 상품의 가입이나 해지를 권하지 않습니다. #보험실효 #보험부활"' + NL, c)
assert n == 1 and "'보험 청약철회 기간, 증권'" in c
c = c.replace("'보험 청약철회 기간, 증권'", repr(MATCH))
open('_clip_rvv.py', 'w', encoding='utf-8').write(c)

q = json.load(open('answers.json', encoding='utf-8'))
q.append({"id": "lapsed-policy-revival", "q": "보험료를 못 내 해지된 보험을 다시 살릴 수 있나요?",
          "a": "해약환급금을 받지 않았다면 해지된 날부터 3년 안에 부활(효력회복)을 청약할 수 있습니다. 회사의 승낙이 필요합니다.",
          "points": ["밀린 보험료에 평균공시이율 + 1% 범위에서 회사가 정한 이자를 더해 냅니다.", "해지돼 있던 동안 생긴 사고는 보장되지 않고, 보장은 부활을 청약한 때부터 다시 시작합니다.",
                     "두 번째 이후 보험료가 밀리면 보험사는 상당한 기간을 정해 독촉한 뒤에야 해지할 수 있습니다.", "설계사 등이 기존 보험을 부당하게 소멸시킨 경우에는 소멸일부터 6개월 안에 부활을 청구하고 새 계약을 취소할 수 있습니다."],
          "sources": [["생활법령정보: 보험계약의 부활", "https://www.easylaw.go.kr/CSA/template/hwp/csm/2588/4-2-1-1/parsed/content.view.html"], ["상법 제650조·제650조의2", "https://www.law.go.kr/법령/상법"]],
          "checked": "2026-12-29", "blog": URL})
json.dump(q, open('answers.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok')
