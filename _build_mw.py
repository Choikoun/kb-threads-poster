import re, json, ast, sys
ID = 'mw'
TNO = sys.argv[1]
NL = chr(10)
URL = 'https://blog.naver.com/sobok__biz/224537759965'
T = "2027 최저임금 시급 10,700원, 월급 2,236,300원은 주 40시간 기준입니다"
MATCH = '2027 최저임금 시급'
blk = open('_mw_block.txt', encoding='utf-8').read()
s = open('promo_1022_ig_post.py', encoding='utf-8').read()
assert 'MW = {' not in s
a = "if __name__ == '__main__':" + NL + "    mode = sys.argv[1]"
assert s.count(a) == 1
s = s.replace(a, blk + a)
for old, new in [("('cul', CUL))", "('cul', CUL), ('mw', MW))"), ("'cul': CUL}[mode]", "'cul': CUL, 'mw': MW}[mode]"),
                 ("'cul': '문화비공제 블로그 요약 카드'}", "'cul': '문화비공제 블로그 요약 카드', 'mw': '최저임금 블로그 요약 카드'}")]:
    assert old in s
    s = s.replace(old, new)
ast.parse(s)
open('promo_1022_ig_post.py', 'w', encoding='utf-8').write(s)

r = open('cul_anim_reels_post.py', encoding='utf-8').read()
head = r[:r.index('TITLE =')].replace('문화비 공제 릴스', '최저임금 릴스').replace('조세특례제한법 제126조의2', '고용노동부고시 제2026-60호·최저임금법')
body = """TITLE = '2027 최저임금 블로그 유도 릴스(애니메이션)'

SCENES = [
    dict(kind='list', title='2027년', big='내 월급은?', small='월 220만 원 가정', col=RED,
         items=['주 40시간 근무', '기본급과 식대', '합계 220만 원'],
         say='월급 이백이십만 원이면, 내년 최저임금에 괜찮을까요.'),
    dict(kind='list', title='정답', big='미달입니다', small='시급 10,700원', col=GOLD,
         items=['220만 원 나누기 209시간', '시급 약 10,526원', '한 달 36,300원 부족'],
         say='미달입니다. 내년 최저 시급은 만 칠백 원이고, 주 사십 시간 기준 월급은 이백이십삼만 육천삼백 원입니다.'),
    dict(kind='cta', title='저장해두세요', big='명세서 확인', small='1월 급여부터', col=GREEN,
         panel='프로필 링크 → 블로그에 전체 정리',
         say='저장해 두고, 일월 급여명세서로 확인하세요.'),
]

CAPTION = '''2027 최저임금 시급 10,700원, 주 40시간 월 2,236,300원.

주 40시간에 기본급과 식대 합계 220만 원이면 미달입니다(가정 계산). 근무시간이 다르면 금액도 달라집니다.

#2027최저임금 #최저시급 #월급'''


def main():
    K.publish(SCENES, CAPTION, TITLE)


if __name__ == '__main__':
    K.make_video(SCENES, os.environ.get('KB_OUT') or 'npa_anim_test.mp4')
"""
open('mw_anim_reels_post.py', 'w', encoding='utf-8').write(head + body)
ast.parse(head + body)

t = json.load(open('timed_social/cul.json', encoding='utf-8'))
t.update({
    "key": "min_wage_2027", "date": "2026-12-31", "title_match": MATCH, "title": T,
    "tistory": "https://freedom-of-economic.tistory.com/" + TNO, "topic_tag": "최저임금",
    "reel_module": "mw_anim_reels_post", "ig_mode": "mw", "naver_url": URL,
    "threads_text": "내일부터 최저시급 10,700원." + NL + NL + "주 40시간에 월급 220만 원(식대 포함) 받으면 괜찮을까?" + NL + NL + "아니, 한 달에 36,300원 모자라.",
    "comment": "계산하는 법이랑 수습 예외 {url}",
})
json.dump(t, open('timed_social/mw.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

c = open('_clip_cul.py', encoding='utf-8').read()
c, n = re.subn(r'desc = ".*"' + NL, 'desc = "2027 최저임금은 시급 10,700원, 주 40시간 기준 월 2,236,300원입니다. 기본급과 매월 식대 합계가 220만 원이면 미달입니다(가정 계산). 근무시간이 다르면 금액도 달라집니다. #2027최저임금 #최저시급"' + NL, c)
assert n == 1 and "'문화비 소득공제, 헬스장'" in c
c = c.replace("'문화비 소득공제, 헬스장'", repr(MATCH))
open('_clip_mw.py', 'w', encoding='utf-8').write(c)

q = json.load(open('answers.json', encoding='utf-8'))
q.append({"id": "minimum-wage-2027", "q": "2027년 최저임금은 얼마인가요?",
          "a": "시간급 10,700원입니다. 주 40시간 근무(월 209시간, 유급 주휴 포함) 기준 월 2,236,300원이며 2027년 1월 1일부터 적용됩니다.",
          "points": ["2026년 10,320원보다 380원 올랐고 업종 구분 없이 적용됩니다.", "매월 지급하는 정기상여금과 식비 같은 복리후생비는 2024년부터 전액 최저임금 계산에 들어갑니다.",
                     "1년 이상 계약한 수습 3개월 이내는 10% 낮출 수 있으나 고시된 단순노무 직종은 제외입니다.", "근무시간이 다르면 월 환산액도 달라집니다."],
          "sources": [["최저임금위원회", "https://www.minimumwage.go.kr/"], ["최저임금법", "https://www.law.go.kr/법령/최저임금법"]],
          "checked": "2026-12-31", "blog": URL})
json.dump(q, open('answers.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok')
