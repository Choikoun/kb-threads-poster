import re, json, ast, sys
ID = 'ypr'
TNO = sys.argv[1]
NL = chr(10)
BS = chr(92)
blk = open('_ypr_block.txt', encoding='utf-8').read()
s = open('promo_1022_ig_post.py', encoding='utf-8').read()
assert 'YPR = {' not in s
a = "if __name__ == '__main__':" + NL + "    mode = sys.argv[1]"
assert s.count(a) == 1
s = s.replace(a, blk + a)
assert "('gys', GYS))" in s and "'gys': GYS}[mode]" in s and "'gys': '증여세10년합산 블로그 요약 카드'}" in s
s = s.replace("('gys', GYS))", "('gys', GYS), ('ypr', YPR))")
s = s.replace("'gys': GYS}[mode]", "'gys': GYS, 'ypr': YPR}[mode]")
s = s.replace("'gys': '증여세10년합산 블로그 요약 카드'}", "'gys': '증여세10년합산 블로그 요약 카드', 'ypr': '연금저축연금수령 블로그 요약 카드'}")
ast.parse(s)
open('promo_1022_ig_post.py', 'w', encoding='utf-8').write(s)

p = 'timed_social/schedule.json'
d = json.load(open(p, encoding='utf-8'))
d['2026-12-02'] = ID
json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

r = open('gys_anim_reels_post.py', encoding='utf-8').read()
head = r[:r.index('TITLE =')].replace('증여세 10년 합산 릴스', '연금저축 연금수령 릴스').replace('상속세 및 증여세법 제13조·제47조·제53조·제58조·제68조', '소득세법 제14조·제20조의3, 시행령 제40조의2·제40조의3')
body = """TITLE = '연금저축 연금수령 블로그 유도 릴스(애니메이션)'

SCENES = [
    dict(kind='list', title='연금저축 연금수령', big='55세 · 5년 · 한도', small='소득세법 시행령 제40조의2', col=GOLD,
         items=['55세 이후 연금수령 개시 신청', '가입일부터 5년 경과', '연금수령한도 이내에서 인출'],
         say='연금저축을 연금으로 인정받으려면, 55세 이후 연금수령을 신청하고, 가입일부터 5년이 지나야 하며, 연금수령한도 안에서 인출해야 합니다.'),
    dict(kind='list', title='한도를 넘기면', big='초과분은 연금외수령', small='제40조의2 제5항', col=RED,
         items=['세 요건 중 하나라도 빠지면', '연금외수령으로 봄', '초과 인출은 연금수령분이 먼저'],
         say='세 요건 중 하나라도 빠지거나 한도를 넘긴 금액은 연금외수령으로 봅니다. 한도를 넘겨 꺼내면 연금수령분이 먼저 나가는 것으로 봅니다.'),
    dict(kind='list', title='세금은', big='연 1천500만 원 이하', small='소득세법 제14조', col=GREEN,
         items=['연금소득 합계 연 1천500만 원 이하', '분리과세연금소득으로 구분', '세율표는 금융회사에서 확인'],
         say='연금소득 합계가 연 1천500만 원 이하이면 분리과세연금소득으로 구분합니다. 세율표와 한도 계산식은 금융회사에서 확인하셔야 합니다.'),
    dict(kind='cta', title='저장해두세요', big='내 가입일 55세 시점은?', small='수령 계획은 금융회사·세무 전문가 확인', col=GOLD,
         panel='프로필 링크 → 블로그에 전체 정리',
         say='저장해 두세요. 내 가입일과 55세가 되는 시점을 먼저 확인하고, 수령 계획은 금융회사나 세무 전문가에게 확인하셔야 합니다.'),
]

CAPTION = '''연금저축 연금수령 조건을 한 번에 정리했습니다.

1. 시행령 제40조의2 제3항: 55세 이후 연금수령 개시를 신청하고, 가입일부터 5년이 지난 뒤, 연금수령한도 이내에서 인출해야 합니다.
2. 한도를 넘겨 인출한 금액은 연금외수령으로 봅니다.
3. 연금소득 합계 연 1천500만 원 이하는 분리과세연금소득입니다.

자세한 내용은 블로그에 정리해두었습니다. 내 수령 계획은 금융회사나 세무 전문가에게 확인하세요. 특정 상품 가입을 권유하지 않습니다.

#연금저축 #연금수령 #연금수령한도 #노후준비'''


def main():
    K.publish(SCENES, CAPTION, TITLE)


if __name__ == '__main__':
    K.make_video(SCENES, os.environ.get('KB_OUT') or 'npa_anim_test.mp4')
"""
open('ypr_anim_reels_post.py', 'w', encoding='utf-8').write(head + body)
ast.parse(open('ypr_anim_reels_post.py', encoding='utf-8').read())

t = json.load(open('timed_social/gys.json', encoding='utf-8'))
t.update({
    "key": "pension_savings_payout", "date": "2026-12-02",
    "title_match": "연금저축 연금수령 조건, 55세",
    "title": "연금저축 연금수령 조건, 55세 이후 가입 5년이 지나고 연간 한도 안에서만 인정됩니다",
    "tistory": "https://freedom-of-economic.tistory.com/" + TNO, "topic_tag": "연금저축",
    "reel_module": "ypr_anim_reels_post", "ig_mode": "ypr",
    "naver_url": "https://blog.naver.com/sobok__biz/224501747441",
    "threads_text": "만 56세 직장인이 7년 전에 가입한 연금저축을 지금 연금으로 받을 수 있을까?" + NL + NL + "55세 이후이고 가입 5년이 지났으니 두 요건은 충족해. 그런데 연금수령 개시를 신청하고, 올해 연금수령한도 안에서 받아야 연금으로 인정돼. 한도를 넘겨 꺼낸 금액은 연금외수령으로 봐." + NL + NL + "내 가입일과 55세 시점, 확인해 봤어?",
    "comment": "연금수령 요건은 블로그에 정리해 뒀어 {url}",
})
json.dump(t, open('timed_social/ypr.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

c = open('_clip_gys.py', encoding='utf-8').read()
c = re.sub(r'desc = ".*"' + NL, 'desc = "연금저축 연금수령은 소득세법 시행령 제40조의2 제3항에 따라 55세 이후 연금수령 개시를 신청하고, 가입일부터 5년이 지난 뒤, 연금수령한도 이내에서 인출하는 것을 말합니다. 한도를 넘겨 인출한 금액은 연금외수령으로 봅니다. 한도 계산식과 세율표는 금융회사에서 확인하세요. 특정 상품 가입을 권유하지 않습니다. #연금저축 #연금수령 #연금수령한도"' + NL, c)
assert "'증여세 10년 합산, 같은 사람에게'" in c
c = c.replace("'증여세 10년 합산, 같은 사람에게'", "'연금저축 연금수령 조건, 55세'")
open('_clip_ypr.py', 'w', encoding='utf-8').write(c)
print('ok')
