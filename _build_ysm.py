import re, json, ast, sys
ID = 'ysm'
TNO = sys.argv[1]
NL = chr(10)
blk = open('_ysm_block.txt', encoding='utf-8').read()
s = open('promo_1022_ig_post.py', encoding='utf-8').read()
assert 'YSM = {' not in s
a = "if __name__ == '__main__':" + NL + "    mode = sys.argv[1]"
assert s.count(a) == 1
s = s.replace(a, blk + a)
assert "('jbm', JBM))" in s and "'jbm': JBM}[mode]" in s and "'jbm': '종부세물납 블로그 요약 카드'}" in s
s = s.replace("('jbm', JBM))", "('jbm', JBM), ('ysm', YSM))")
s = s.replace("'jbm': JBM}[mode]", "'jbm': JBM, 'ysm': YSM}[mode]")
s = s.replace("'jbm': '종부세물납 블로그 요약 카드'}", "'jbm': '종부세물납 블로그 요약 카드', 'ysm': '연말정산의료비 블로그 요약 카드'}")
ast.parse(s)
open('promo_1022_ig_post.py', 'w', encoding='utf-8').write(s)

p = 'timed_social/schedule.json'
d = json.load(open(p, encoding='utf-8'))
d['2026-12-04'] = ID
json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

r = open('jbm_anim_reels_post.py', encoding='utf-8').read()
head = r[:r.index('TITLE =')].replace('종부세 물납 릴스', '연말정산 의료비 릴스').replace('종합부동산세법 제16조·제19조·제20조·제20조의2', '소득세법 제59조의4, 시행령 제118조의5')
body = """TITLE = '연말정산 의료비 블로그 유도 릴스(애니메이션)'

SCENES = [
    dict(kind='list', title='연말정산 의료비', big='총급여 3% 초과분 · 15%', small='소득세법 제59조의4 제2항', col=GOLD,
         items=['총급여의 3%를 넘는 의료비', '넘는 금액의 15%를 세액공제', '일반 가족은 연 700만 원 한도'],
         say='연말정산 의료비는 총급여의 3%를 넘게 쓴 금액의 15%를 세액공제합니다. 일반 가족 의료비는 연 700만 원까지만 봅니다.'),
    dict(kind='list', title='한도가 다른 경우', big='본인 · 65세 이상 · 6세 이하 · 장애인', small='제59조의4 제2항 제2호', col=GREEN,
         items=['본인 의료비', '65세 이상 · 6세 이하 · 장애인', '700만 원 한도 문구 없음'],
         say='본인, 65세 이상, 6세 이하, 장애인 가족의 의료비는 700만 원 한도 문구가 조문에 없습니다.'),
    dict(kind='list', title='실손보험금은', big='의료비에서 제외', small='시행령 제118조의5', col=RED,
         items=['실손의료보험금으로 받은 금액 제외', '미용 · 성형 비용도 제외', '안경 1명당 연 50만 원'],
         say='실손의료보험금으로 돌려받은 금액은 의료비에서 제외합니다. 미용과 성형 비용도 포함하지 않고, 안경은 1명당 연 50만 원까지입니다.'),
    dict(kind='cta', title='저장해두세요', big='내 의료비 3% 넘었나요?', small='환급액은 홈택스 · 세무 전문가 확인', col=GOLD,
         panel='프로필 링크 → 블로그에 전체 정리',
         say='저장해 두세요. 올해 내 의료비가 총급여의 3%를 넘는지 계산하고, 환급액은 홈택스나 세무 전문가에게 확인하셔야 합니다.'),
]

CAPTION = '''연말정산 의료비 세액공제를 한 번에 정리했습니다.

1. 소득세법 제59조의4 제2항: 총급여 3%를 초과하는 의료비의 15%를 세액공제합니다.
2. 일반 가족은 연 700만 원 한도, 본인·65세 이상·6세 이하·장애인은 한도 문구가 없습니다.
3. 실손의료보험금으로 받은 금액은 의료비에서 제외합니다(시행령 제118조의5).

자세한 내용은 블로그에 정리해두었습니다. 내 환급액은 홈택스나 세무 전문가에게 확인하세요. 특정 상품 가입을 권유하지 않습니다.

#연말정산 #의료비세액공제 #의료비공제 #세액공제'''


def main():
    K.publish(SCENES, CAPTION, TITLE)


if __name__ == '__main__':
    K.make_video(SCENES, os.environ.get('KB_OUT') or 'npa_anim_test.mp4')
"""
open('ysm_anim_reels_post.py', 'w', encoding='utf-8').write(head + body)
ast.parse(open('ysm_anim_reels_post.py', encoding='utf-8').read())

t = json.load(open('timed_social/jbm.json', encoding='utf-8'))
t.update({
    "key": "yearend_medical_expense", "date": "2026-12-04",
    "title_match": "연말정산 의료비 공제, 총급여의 3%를",
    "title": "연말정산 의료비 공제, 총급여의 3%를 넘는 금액부터 15% 세액공제이고 한도는 대상자별로 다릅니다",
    "tistory": "https://freedom-of-economic.tistory.com/" + TNO, "topic_tag": "연말정산",
    "reel_module": "ysm_anim_reels_post", "ig_mode": "ysm",
    "naver_url": "https://blog.naver.com/sobok__biz/224503641261",
    "threads_text": "총급여 5천만 원 직장인이 올해 본인 병원비로 400만 원을 썼는데 연말정산에서 얼마나 공제될까?" + NL + NL + "총급여의 3%인 150만 원을 넘는 250만 원에 15%를 곱해서 37만 5천 원이야. 그런데 실손보험으로 100만 원을 받았다면 그 금액은 의료비에서 빼고 다시 계산해야 해." + NL + NL + "내 의료비가 총급여 3%를 넘는지 계산해 봤어?",
    "comment": "의료비 공제 계산은 블로그에 정리해 뒀어 {url}",
})
json.dump(t, open('timed_social/ysm.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

c = open('_clip_jbm.py', encoding='utf-8').read()
c = re.sub(r'desc = ".*"' + NL, 'desc = "연말정산 의료비 세액공제는 소득세법 제59조의4 제2항에 따라 총급여의 3%를 초과하는 의료비의 15%를 세액공제합니다. 일반 가족 의료비는 연 700만 원 한도가 있고 본인, 65세 이상, 6세 이하, 장애인은 한도 문구가 없습니다. 실손의료보험금으로 받은 금액은 의료비에서 제외합니다. 내 환급액은 홈택스나 세무 전문가에게 확인하세요. 특정 상품 가입을 권유하지 않습니다. #연말정산 #의료비세액공제 #의료비공제"' + NL, c)
assert "'종부세 물납, 2016년 법 개정으로'" in c
c = c.replace("'종부세 물납, 2016년 법 개정으로'", "'연말정산 의료비 공제, 총급여의 3%를'")
open('_clip_ysm.py', 'w', encoding='utf-8').write(c)
print('ok')
