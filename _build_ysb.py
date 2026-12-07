import re, json, ast, sys
ID = 'ysb'
TNO = sys.argv[1]
NL = chr(10)
blk = open('_ysb_block.txt', encoding='utf-8').read()
s = open('promo_1022_ig_post.py', encoding='utf-8').read()
assert 'YSB = {' not in s
a = "if __name__ == '__main__':" + NL + "    mode = sys.argv[1]"
assert s.count(a) == 1
s = s.replace(a, blk + a)
assert "('ysw', YSW))" in s and "'ysw': YSW}[mode]" in s and "'ysw': '연말정산월세 블로그 요약 카드'}" in s
s = s.replace("('ysw', YSW))", "('ysw', YSW), ('ysb', YSB))")
s = s.replace("'ysw': YSW}[mode]", "'ysw': YSW, 'ysb': YSB}[mode]")
s = s.replace("'ysw': '연말정산월세 블로그 요약 카드'}", "'ysw': '연말정산월세 블로그 요약 카드', 'ysb': '연말정산부양가족 블로그 요약 카드'}")
ast.parse(s)
open('promo_1022_ig_post.py', 'w', encoding='utf-8').write(s)

p = 'timed_social/schedule.json'
d = json.load(open(p, encoding='utf-8'))
d['2026-12-07'] = ID
json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

r = open('ysw_anim_reels_post.py', encoding='utf-8').read()
head = r[:r.index('TITLE =')].replace('연말정산 월세 릴스', '연말정산 부양가족 릴스').replace('조세특례제한법 제95조의2, 시행령 제95조', '소득세법 제50조, 시행령 제106조')
body = """TITLE = '연말정산 부양가족 블로그 유도 릴스(애니메이션)'

SCENES = [
    dict(kind='list', title='연말정산 부양가족', big='1명당 150만 원 소득공제', small='소득세법 제50조', col=GOLD,
         items=['부모 60세 이상', '자녀 20세 이하', '형제자매 20세 이하 또는 60세 이상'],
         say='부양가족 기본공제는 한 명당 연 150만 원을 소득에서 뺍니다. 부모는 60세 이상, 자녀는 20세 이하, 형제자매는 20세 이하 또는 60세 이상입니다.'),
    dict(kind='list', title='소득 요건', big='소득금액 100만 원 이하', small='근로소득만이면 총급여 500만 원 이하', col=GREEN,
         items=['소득금액 합계 100만 원 이하', '근로소득만 있으면 총급여 500만 원 이하', '장애인은 나이 제한 없음'],
         say='소득금액 합계가 100만 원 이하여야 합니다. 근로소득만 있으면 총급여 500만 원 이하까지 포함하고, 장애인은 나이 제한을 받지 않습니다.'),
    dict(kind='list', title='같은 가족을 둘이 올리면', big='직전에 공제받은 사람 우선', small='시행령 제106조 제2항', col=RED,
         items=['배우자는 공제대상배우자로', '부양가족은 직전에 공제받은 사람', '없으면 소득금액이 많은 사람'],
         say='같은 가족을 두 사람이 올리면 한 쪽에서만 공제합니다. 직전 과세기간에 공제받은 사람이 우선이고, 없으면 소득금액이 많은 사람입니다.'),
    dict(kind='cta', title='저장해두세요', big='가족별 나이와 소득은?', small='공제 가능 여부는 홈택스 · 세무 전문가 확인', col=GOLD,
         panel='프로필 링크 → 블로그에 전체 정리',
         say='저장해 두세요. 가족별 올해 나이와 소득을 먼저 확인하고, 공제 가능 여부는 홈택스나 세무 전문가에게 확인하셔야 합니다.'),
]

CAPTION = '''연말정산 부양가족 공제 요건을 한 번에 정리했습니다.

1. 소득세법 제50조: 요건을 갖춘 부양가족 1명당 연 150만 원을 소득에서 공제합니다.
2. 부모 60세 이상, 자녀 20세 이하, 형제자매 20세 이하 또는 60세 이상이고 소득금액 합계 100만 원 이하(근로소득만이면 총급여 500만 원 이하)입니다.
3. 같은 가족을 둘이 올리면 직전에 공제받은 사람이 우선합니다(시행령 제106조).

자세한 내용은 블로그에 정리해두었습니다. 내 공제 가능 여부는 홈택스나 세무 전문가에게 확인하세요. 특정 상품 가입을 권유하지 않습니다.

#연말정산 #부양가족공제 #기본공제 #인적공제'''


def main():
    K.publish(SCENES, CAPTION, TITLE)


if __name__ == '__main__':
    K.make_video(SCENES, os.environ.get('KB_OUT') or 'npa_anim_test.mp4')
"""
open('ysb_anim_reels_post.py', 'w', encoding='utf-8').write(head + body)
ast.parse(open('ysb_anim_reels_post.py', encoding='utf-8').read())

t = json.load(open('timed_social/ysw.json', encoding='utf-8'))
t.update({
    "key": "yearend_dependents", "date": "2026-12-07",
    "title_match": "연말정산 부양가족 공제, 생계를 같이",
    "title": "연말정산 부양가족 공제, 생계를 같이 하고 소득금액 100만 원 이하여야 하며 부모는 60세 이상 자녀는 20세 이하입니다",
    "tistory": "https://freedom-of-economic.tistory.com/" + TNO, "topic_tag": "연말정산",
    "reel_module": "ysb_anim_reels_post", "ig_mode": "ysb",
    "naver_url": "https://blog.naver.com/sobok__biz/224506872781",
    "threads_text": "직장인이 만 62세 어머니를 연말정산 부양가족으로 올릴 수 있을까?" + NL + NL + "60세 이상이고 소득금액 합계가 100만 원 이하면 요건을 갖춰. 한 명당 연 150만 원이 소득에서 빠져. 그런데 형제가 이미 어머니를 올렸다면 직전에 공제받은 사람이 우선이야." + NL + NL + "올해 우리 가족 나이와 소득, 확인해 봤어?",
    "comment": "부양가족 공제 요건은 블로그에 정리해 뒀어 {url}",
})
json.dump(t, open('timed_social/ysb.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

c = open('_clip_ysw.py', encoding='utf-8').read()
c = re.sub(r'desc = ".*"' + NL, 'desc = "연말정산 부양가족 기본공제는 소득세법 제50조에 따라 요건을 갖춘 한 명당 연 150만 원을 소득에서 공제합니다. 부모는 60세 이상, 자녀는 20세 이하, 형제자매는 20세 이하 또는 60세 이상이고 소득금액 합계 100만 원 이하(근로소득만 있으면 총급여 500만 원 이하)여야 합니다. 같은 가족을 둘이 올리면 직전에 공제받은 사람이 우선합니다. 내 공제 가능 여부는 홈택스나 세무 전문가에게 확인하세요. 특정 상품 가입을 권유하지 않습니다. #연말정산 #부양가족공제 #기본공제"' + NL, c)
assert "'연말정산 월세 세액공제, 총급여 8천만 원'" in c
c = c.replace("'연말정산 월세 세액공제, 총급여 8천만 원'", "'연말정산 부양가족 공제, 생계를 같이'")
open('_clip_ysb.py', 'w', encoding='utf-8').write(c)
print('ok')
