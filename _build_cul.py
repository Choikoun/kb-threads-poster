import re, json, ast, sys
ID = 'cul'
TNO = sys.argv[1]
NL = chr(10)
URL = 'https://blog.naver.com/sobok__biz/224537188593'
T = "문화비 소득공제, 헬스장·영화·책값은 총급여 7천만 원 이하만 30%로 공제됩니다"
MATCH = '문화비 소득공제, 헬스장'
blk = open('_cul_block.txt', encoding='utf-8').read()
s = open('promo_1022_ig_post.py', encoding='utf-8').read()
assert 'CUL = {' not in s
a = "if __name__ == '__main__':" + NL + "    mode = sys.argv[1]"
assert s.count(a) == 1
s = s.replace(a, blk + a)
for old, new in [("('loan', LOAN))", "('loan', LOAN), ('cul', CUL))"), ("'loan': LOAN}[mode]", "'loan': LOAN, 'cul': CUL}[mode]"),
                 ("'loan': '약관대출 블로그 요약 카드'}", "'loan': '약관대출 블로그 요약 카드', 'cul': '문화비공제 블로그 요약 카드'}")]:
    assert old in s
    s = s.replace(old, new)
ast.parse(s)
open('promo_1022_ig_post.py', 'w', encoding='utf-8').write(s)

r = open('loan_anim_reels_post.py', encoding='utf-8').read()
head = r[:r.index('TITLE =')].replace('약관대출 릴스', '문화비 공제 릴스').replace('금융감독원 보험 가입 후 안내', '조세특례제한법 제126조의2')
body = """TITLE = '문화비 소득공제 블로그 유도 릴스(애니메이션)'

SCENES = [
    dict(kind='list', title='헬스장도', big='공제 될까?', small='문화비 소득공제', col=RED,
         items=['헬스장·수영장', '영화관·공연', '책·신문·미술관'],
         say='헬스장에 낸 돈도 연말정산에서 공제가 될까요.'),
    dict(kind='list', title='조건', big='30% 공제', small='지정 사업자만', col=GOLD,
         items=['총급여 7천만 원 이하', '사용액이 총급여 25% 초과', '개인강습비는 제외'],
         say='총급여 칠천만 원 이하이고, 카드 사용액이 총급여의 사분의 일을 넘으면 삼십 퍼센트가 공제됩니다. 개인 강습비는 빠집니다.'),
    dict(kind='cta', title='저장해두세요', big='가는 곳 조회', small='문화비 소득공제 누리집', col=GREEN,
         panel='프로필 링크 → 블로그에 전체 정리',
         say='저장해 두고, 다니는 곳이 지정 사업자인지 확인하세요.'),
]

CAPTION = '''헬스장·영화·책값, 연말정산 문화비 소득공제 30%.

총급여 7천만 원 이하 근로자만 해당하고 카드 등 사용액이 총급여의 25%를 넘어야 합니다. 지정 사업자만 되고 개인강습비는 빠집니다(조세특례제한법 제126조의2).

#문화비소득공제 #연말정산 #헬스장소득공제'''


def main():
    K.publish(SCENES, CAPTION, TITLE)


if __name__ == '__main__':
    K.make_video(SCENES, os.environ.get('KB_OUT') or 'npa_anim_test.mp4')
"""
open('cul_anim_reels_post.py', 'w', encoding='utf-8').write(head + body)
ast.parse(head + body)

t = json.load(open('timed_social/loan.json', encoding='utf-8'))
t.update({
    "key": "culture_deduction", "date": "2026-12-30", "title_match": MATCH, "title": T,
    "tistory": "https://freedom-of-economic.tistory.com/" + TNO, "topic_tag": "연말정산",
    "reel_module": "cul_anim_reels_post", "ig_mode": "cul", "naver_url": URL,
    "threads_text": "헬스장 끊은 돈도 연말정산에서 30% 공제되는 거 알아?" + NL + NL + "단, 총급여 7천 이하만. PT 비용은 빠지고, 지정된 곳에서 낸 돈만 돼.",
    "comment": "되는 곳 조회랑 한도는 여기 {url}",
})
json.dump(t, open('timed_social/cul.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

c = open('_clip_loan.py', encoding='utf-8').read()
c, n = re.subn(r'desc = ".*"' + NL, 'desc = "문화비 소득공제는 총급여 7천만 원 이하 근로자가 지정 사업자에게 낸 책·공연·영화·헬스장 비용을 30% 공제받는 제도입니다. 카드 등 사용액이 총급여의 25%를 넘어야 하고 개인강습비는 빠집니다. #문화비소득공제 #연말정산"' + NL, c)
assert n == 1 and "'보험약관대출 안 갚으면'" in c
c = c.replace("'보험약관대출 안 갚으면'", repr(MATCH))
open('_clip_cul.py', 'w', encoding='utf-8').write(c)

q = json.load(open('answers.json', encoding='utf-8'))
q.append({"id": "culture-expense-deduction", "q": "헬스장 이용료도 연말정산에서 소득공제가 되나요?",
          "a": "총급여 7천만 원 이하 근로자가 문화체육관광부 지정 사업자인 수영장·체력단련장에 낸 이용료는 30% 소득공제 대상입니다. 카드 등 사용액이 총급여의 25%를 넘어야 합니다.",
          "points": ["책, 신문, 공연, 박물관·미술관, 영화관 입장료도 문화비에 들어갑니다.", "개인강습비와 회원 입회금처럼 시설 이용과 직접 관련 없는 비용은 빠집니다.",
                     "총급여 7천만 원 이하의 기본 한도는 신용카드 등 공제를 합쳐 연 300만 원이며, 부양 자녀가 있으면 350만~400만 원입니다.", "한도를 넘으면 전통시장·대중교통·문화비를 합쳐 연 300만 원까지 더 공제받을 수 있습니다."],
          "sources": [["조세특례제한법 제126조의2", "https://www.law.go.kr/법령/조세특례제한법"], ["문화비 소득공제 누리집", "https://www.culture.go.kr/deduction/"]],
          "checked": "2026-12-30", "blog": URL})
json.dump(q, open('answers.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok')
