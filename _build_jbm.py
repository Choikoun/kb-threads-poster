import re, json, ast, sys
ID = 'jbm'
TNO = sys.argv[1]
NL = chr(10)
blk = open('_jbm_block.txt', encoding='utf-8').read()
s = open('promo_1022_ig_post.py', encoding='utf-8').read()
assert 'JBM = {' not in s
a = "if __name__ == '__main__':" + NL + "    mode = sys.argv[1]"
assert s.count(a) == 1
s = s.replace(a, blk + a)
assert "('ypr', YPR))" in s and "'ypr': YPR}[mode]" in s and "'ypr': '연금저축연금수령 블로그 요약 카드'}" in s
s = s.replace("('ypr', YPR))", "('ypr', YPR), ('jbm', JBM))")
s = s.replace("'ypr': YPR}[mode]", "'ypr': YPR, 'jbm': JBM}[mode]")
s = s.replace("'ypr': '연금저축연금수령 블로그 요약 카드'}", "'ypr': '연금저축연금수령 블로그 요약 카드', 'jbm': '종부세물납 블로그 요약 카드'}")
ast.parse(s)
open('promo_1022_ig_post.py', 'w', encoding='utf-8').write(s)

p = 'timed_social/schedule.json'
d = json.load(open(p, encoding='utf-8'))
d['2026-12-03'] = ID
json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

r = open('ypr_anim_reels_post.py', encoding='utf-8').read()
head = r[:r.index('TITLE =')].replace('연금저축 연금수령 릴스', '종부세 물납 릴스').replace('소득세법 제14조·제20조의3, 시행령 제40조의2·제40조의3', '종합부동산세법 제16조·제19조·제20조·제20조의2')
body = """TITLE = '종부세 물납 블로그 유도 릴스(애니메이션)'

SCENES = [
    dict(kind='list', title='종부세 물납', big='2016년 조문 삭제', small='종합부동산세법 제19조', col=RED,
         items=['제19조는 2016년 3월 2일 삭제', '부동산으로 대신 내는 물납', '올해분에 적용할 조문 없음'],
         say='종부세를 부동산으로 대신 내는 물납은 제19조가 2016년 3월 2일 삭제되어, 올해분에 적용할 조문이 없는 것으로 읽힙니다.'),
    dict(kind='list', title='남은 방법', big='분납 · 납부유예', small='제20조 · 제20조의2', col=GREEN,
         items=['세액 250만 원 초과 시 6개월 분납', '1세대 1주택자 납부유예', '유예는 담보 제공, 만료 3일 전 신청'],
         say='남은 방법은 세액이 250만 원을 넘을 때 6개월 이내 분납, 그리고 요건을 갖춘 1세대 1주택자의 납부유예입니다. 유예는 담보를 내고 만료 3일 전까지 신청합니다.'),
    dict(kind='list', title='납부기간', big='12월 1일 ~ 15일', small='제16조', col=GOLD,
         items=['납부기간 12월 1일부터 15일', '고지서 세액이 250만 원 넘는지', '납부유예 요건 네 가지 대조'],
         say='납부기간은 12월 1일부터 15일까지입니다. 고지서 세액이 250만 원을 넘는지, 납부유예 요건 네 가지를 갖췄는지 먼저 확인하세요.'),
    dict(kind='cta', title='저장해두세요', big='고지서 세액 확인했나요?', small='납부 방법은 세무서·세무 전문가 확인', col=GOLD,
         panel='프로필 링크 → 블로그에 전체 정리',
         say='저장해 두세요. 고지서 세액부터 확인하고, 납부 방법은 세무서나 세무 전문가에게 확인하셔야 합니다.'),
]

CAPTION = '''종부세 물납이 되는지 한 번에 정리했습니다.

1. 종합부동산세법 제19조는 2016년 3월 2일 삭제되었습니다.
2. 세액이 250만 원을 넘으면 납부기한이 지난 날부터 6개월 이내 분납할 수 있습니다(제20조).
3. 1세대 1주택자는 요건과 담보를 갖추면 납부유예를 신청할 수 있습니다(제20조의2).

자세한 내용은 블로그에 정리해두었습니다. 내 납부 방법은 세무서나 세무 전문가에게 확인하세요. 특정 상품 가입을 권유하지 않습니다.

#종부세 #종부세물납 #종부세분납 #종부세납부유예'''


def main():
    K.publish(SCENES, CAPTION, TITLE)


if __name__ == '__main__':
    K.make_video(SCENES, os.environ.get('KB_OUT') or 'npa_anim_test.mp4')
"""
open('jbm_anim_reels_post.py', 'w', encoding='utf-8').write(head + body)
ast.parse(open('jbm_anim_reels_post.py', encoding='utf-8').read())

t = json.load(open('timed_social/ypr.json', encoding='utf-8'))
t.update({
    "key": "jongbuse_mulnap", "date": "2026-12-03",
    "title_match": "종부세 물납, 2016년 법 개정으로",
    "title": "종부세 물납, 2016년 법 개정으로 없어져 지금은 분납과 납부유예만 가능합니다",
    "tistory": "https://freedom-of-economic.tistory.com/" + TNO, "topic_tag": "종부세",
    "reel_module": "jbm_anim_reels_post", "ig_mode": "jbm",
    "naver_url": "https://blog.naver.com/sobok__biz/224502155763",
    "threads_text": "고지서에 종부세 400만 원이 찍힌 집주인이 현금이 부족해서 집 일부로 대신 낼 수 있는지 물었어." + NL + NL + "종부세 물납 조문은 2016년 3월에 삭제돼서 정해진 길이 없어. 대신 세액이 250만 원을 넘으면 6개월 이내 분납이 가능하고, 1세대 1주택자는 요건과 담보를 갖추면 납부유예를 신청할 수 있어. 납부기간은 12월 15일까지야." + NL + NL + "내 고지서 세액은 얼마인지 확인해 봤어?",
    "comment": "분납과 납부유예 요건은 블로그에 정리해 뒀어 {url}",
})
json.dump(t, open('timed_social/jbm.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

c = open('_clip_ypr.py', encoding='utf-8').read()
c = re.sub(r'desc = ".*"' + NL, 'desc = "종부세 물납은 종합부동산세법 제19조가 2016년 3월 2일 삭제되어 올해분에 적용할 조문이 없는 것으로 읽힙니다. 세액이 250만 원을 넘으면 납부기한이 지난 날부터 6개월 이내 분납할 수 있고, 요건을 갖춘 1세대 1주택자는 담보를 제공해 납부유예를 신청할 수 있습니다. 납부기간은 12월 1일부터 15일까지입니다. 내 납부 방법은 세무서에 확인하세요. 특정 상품 가입을 권유하지 않습니다. #종부세 #종부세물납 #종부세분납"' + NL, c)
assert "'연금저축 연금수령 조건, 55세'" in c
c = c.replace("'연금저축 연금수령 조건, 55세'", "'종부세 물납, 2016년 법 개정으로'")
open('_clip_jbm.py', 'w', encoding='utf-8').write(c)
print('ok')
