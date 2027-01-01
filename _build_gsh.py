import re, json, ast, sys
ID = 'gsh'
TNO = sys.argv[1]
NL = chr(10)
URL = 'https://blog.naver.com/sobok__biz/224539560396'
T = "연말정산 간소화 1월 15일 개통, 바로 제출하기 전에 확인할 것"
MATCH = '연말정산 간소화 1월 15일'
blk = open('_gsh_block.txt', encoding='utf-8').read()
s = open('promo_1022_ig_post.py', encoding='utf-8').read()
assert 'GSH = {' not in s
a = "if __name__ == '__main__':" + NL + "    mode = sys.argv[1]"
assert s.count(a) == 1
s = s.replace(a, blk + a)
for old, new in [("('mw', MW))", "('mw', MW), ('gsh', GSH))"), ("'mw': MW}[mode]", "'mw': MW, 'gsh': GSH}[mode]"),
                 ("'mw': '최저임금 블로그 요약 카드'}", "'mw': '최저임금 블로그 요약 카드', 'gsh': '간소화 블로그 요약 카드'}")]:
    assert old in s
    s = s.replace(old, new)
ast.parse(s)
open('promo_1022_ig_post.py', 'w', encoding='utf-8').write(s)

r = open('mw_anim_reels_post.py', encoding='utf-8').read()
head = r[:r.index('TITLE =')].replace('최저임금 릴스', '연말정산 간소화 릴스').replace('고용노동부고시 제2026-60호·최저임금법', '국세청 2026.12.28 보도참고자료')
body = """TITLE = '연말정산 간소화 블로그 유도 릴스(애니메이션)'

SCENES = [
    dict(kind='list', title='연말정산', big='간소화 개통', small='1월 15일 금요일', col=RED,
         items=['2026년에 쓴 돈', '홈택스에서 조회', '바로 내도 될까'],
         say='연말정산 간소화가 일월 십오일에 열립니다.'),
    dict(kind='list', title='주의', big='다 안 뜹니다', small='영수증 따로', col=GOLD,
         items=['안경·콘택트렌즈', '교복 구입비', '일부 기부금'],
         say='안경이나 교복처럼 화면에 안 뜨는 항목은 영수증을 따로 받아야 할 수 있어요.'),
    dict(kind='cta', title='저장해두세요', big='동의 확인', small='일괄제공은 19일', col=GREEN,
         panel='프로필 링크 → 블로그에 전체 정리',
         say='회사가 일괄제공을 쓰면 일월 십구일까지 동의하세요. 저장해 두세요.'),
]

CAPTION = \'\'\'2026년 귀속 연말정산 간소화 서비스는 2027년 1월 15일 개통합니다.

회사가 일괄제공 서비스를 쓰면 1월 19일까지 동의해야 하고, 조회되지 않는 영수증은 따로 챙겨야 합니다.

#연말정산 #연말정산간소화 #13월의월급\'\'\'


def main():
    K.publish(SCENES, CAPTION, TITLE)


if __name__ == '__main__':
    K.make_video(SCENES, os.environ.get('KB_OUT') or 'npa_anim_test.mp4')
"""
open('gsh_anim_reels_post.py', 'w', encoding='utf-8').write(head + body)
ast.parse(head + body)

t = json.load(open('timed_social/mw.json', encoding='utf-8'))
t.update({
    "key": "year_end_simplified_2027", "date": "2027-01-01", "title_match": MATCH, "title": T,
    "tistory": ("https://freedom-of-economic.tistory.com/" + TNO) if TNO != '-' else '', "topic_tag": "연말정산",
    "reel_module": "gsh_anim_reels_post", "ig_mode": "gsh", "naver_url": URL,
    "threads_text": "연말정산 간소화, 15일에 열리자마자 내려받아 냈어?" + NL + NL + "안경값은 안 떠 있을 수 있어." + NL + NL + "뜨는 게 전부가 아니야.",
    "comment": "일정이랑 따로 챙길 영수증 {url}",
})
json.dump(t, open('timed_social/gsh.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

c = open('_clip_mw.py', encoding='utf-8').read()
c, n = re.subn(r'desc = ".*"' + NL, 'desc = "2026년 귀속 연말정산 간소화 서비스는 2027년 1월 15일 개통합니다. 일괄제공을 쓰는 회사는 1월 19일까지 동의가 필요하고, 안경이나 교복 구입비처럼 조회되지 않는 영수증은 따로 챙기세요. #연말정산 #연말정산간소화"' + NL, c)
assert n == 1 and "'2027 최저임금 시급'" in c
c = c.replace("'2027 최저임금 시급'", repr(MATCH))
open('_clip_gsh.py', 'w', encoding='utf-8').write(c)

q = json.load(open('answers.json', encoding='utf-8'))
q.append({"id": "year-end-tax-simplified-2027", "q": "2026년 귀속 연말정산 간소화 서비스는 언제 열리나요?",
          "a": "2027년 1월 15일(금)에 개통합니다. 회사가 일괄제공 서비스를 쓰면 1월 19일까지 자료 제공에 동의해야 합니다.",
          "points": ["일괄제공 회사는 1월 14일까지 명단을 등록합니다.", "회사는 1월 20일부터 내려받고, 추가 자료가 반영된 최종본은 1월 22일부터입니다.",
                     "발급기관이 자료를 내지 않은 영수증은 따로 받아 제출해야 합니다.", "조회되는 자료라도 공제 요건은 본인이 확인해야 합니다."],
          "sources": [["국세청 보도자료", "https://www.nts.go.kr/nts/na/ntt/selectNttList.do?mi=2201&bbsId=1028"]],
          "checked": "2027-01-01", "blog": URL})
json.dump(q, open('answers.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok')
