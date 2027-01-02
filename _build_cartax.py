import re, json, ast, sys
ID = 'cartax'
TNO = sys.argv[1]
NL = chr(10)
URL = 'https://blog.naver.com/sobok__biz/224540299956'
T = "2027 자동차세 연납, 1월에 내면 얼마 깎이고 언제까지인가"
MATCH = '2027 자동차세 연납'
blk = open('_cartax_block.txt', encoding='utf-8').read()
s = open('promo_1022_ig_post.py', encoding='utf-8').read()
assert 'CARTAX = {' not in s
a = "if __name__ == '__main__':" + NL + "    mode = sys.argv[1]"
assert s.count(a) == 1
s = s.replace(a, blk + a)
for old, new in [("('gsh', GSH))", "('gsh', GSH), ('cartax', CARTAX))"), ("'gsh': GSH}[mode]", "'gsh': GSH, 'cartax': CARTAX}[mode]"),
                 ("'gsh': '간소화 블로그 요약 카드'}", "'gsh': '간소화 블로그 요약 카드', 'cartax': '자동차세 블로그 요약 카드'}")]:
    assert old in s
    s = s.replace(old, new)
ast.parse(s)
open('promo_1022_ig_post.py', 'w', encoding='utf-8').write(s)

r = open('gsh_anim_reels_post.py', encoding='utf-8').read()
head = r[:r.index('TITLE =')].replace('연말정산 간소화 릴스', '자동차세 연납 릴스').replace('국세청 2026.12.28 보도참고자료', '지방세법 제128조·시행령 제125조')
body = """TITLE = '자동차세 연납 블로그 유도 릴스(애니메이션)'

SCENES = [
    dict(kind='list', title='자동차세', big='연납하세요?', small='2027년 1월', col=RED,
         items=['1년 치 미리 납부', '남은 기간분 공제', '얼마나 깎일까'],
         say='자동차세, 일월에 한 번에 내면 얼마나 깎일까요.'),
    dict(kind='list', title='정답', big='약 4.6%', small='1월 신청 기준', col=GOLD,
         items=['52만 원이면 약 23,800원', '3월은 약 3.8%', '늦을수록 줄어듦'],
         say='일월에 내면 약 사 점 육 퍼센트입니다. 연 오십이만 원이면 이만 삼천 원 정도예요.'),
    dict(kind='cta', title='저장해두세요', big='2월 1일', small='1월 마감일', col=GREEN,
         panel='프로필 링크 → 블로그에 전체 정리',
         say='올해 일월 신청 마감은 이월 첫날입니다. 저장해 두세요.'),
]

CAPTION = \'\'\'2027년 자동차세 연납, 1월에 신청하면 연 세액의 약 4.6%가 공제됩니다.

1월 31일이 일요일이라 마감은 2월 1일입니다.

#자동차세연납 #자동차세 #위택스\'\'\'


def main():
    K.publish(SCENES, CAPTION, TITLE)


if __name__ == '__main__':
    K.make_video(SCENES, os.environ.get('KB_OUT') or 'npa_anim_test.mp4')
"""
open('cartax_anim_reels_post.py', 'w', encoding='utf-8').write(head + body)
ast.parse(head + body)

t = json.load(open('timed_social/gsh.json', encoding='utf-8'))
t.update({
    "key": "car_tax_prepay_2027", "date": "2027-01-02", "title_match": MATCH, "title": T,
    "tistory": ("https://freedom-of-economic.tistory.com/" + TNO) if TNO != '-' else '', "topic_tag": "자동차세",
    "reel_module": "cartax_anim_reels_post", "ig_mode": "cartax", "naver_url": URL,
    "threads_text": "자동차세 연납하면 5% 할인인 줄 알았지?" + NL + NL + "1월에 내도 실제로는 약 4.6%야." + NL + NL + "지나간 1월분은 빼고 계산하거든.",
    "comment": "신청 달별 공제액이랑 마감일 {url}",
})
json.dump(t, open('timed_social/cartax.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

c = open('_clip_gsh.py', encoding='utf-8').read()
c, n = re.subn(r'desc = ".*"' + NL, 'desc = "2027년 자동차세 연납은 1월 신청 시 연 세액의 약 4.6%가 공제됩니다. 1월 31일이 일요일이라 마감은 2월 1일입니다. #자동차세연납 #자동차세"' + NL, c)
assert n == 1 and "'연말정산 간소화 1월 15일'" in c
c = c.replace("'연말정산 간소화 1월 15일'", repr(MATCH))
open('_clip_cartax.py', 'w', encoding='utf-8').write(c)

q = json.load(open('answers.json', encoding='utf-8'))
q.append({"id": "car-tax-prepay-2027", "q": "2027년 자동차세 연납은 언제까지이고 얼마나 공제되나요?",
          "a": "1월 신청은 1월 16일부터 2월 1일까지이며(31일이 일요일), 연 세액의 약 4.6%가 공제됩니다.",
          "points": ["남은 기간분 세액에 이자율 5%를 적용해 계산합니다.", "3월, 6월, 9월에도 신청할 수 있지만 공제액은 줄어듭니다.",
                     "연 세액 52만 원을 가정하면 1월 공제액은 약 2만 3,800원입니다.", "차를 팔면 보유 일수만큼 다시 계산합니다."],
          "sources": [["지방세법", "https://www.law.go.kr/법령/지방세법"], ["지방세법 시행령", "https://www.law.go.kr/법령/지방세법시행령"]],
          "checked": "2027-01-02", "blog": URL})
json.dump(q, open('answers.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok')
