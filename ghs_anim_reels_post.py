#!/usr/bin/env python3
"""고향사랑기부제 릴스 — kb_anim 4장면. 사실 출처: 조세특례제한법 제58조."""
import os, sys
sys.stdout.reconfigure(encoding='utf-8')
import kb_anim as K
from kb_anim import RED, GREEN, GOLD

TITLE = '고향사랑기부제 블로그 유도 릴스(애니메이션)'

SCENES = [
    dict(kind='list', title='고향사랑기부', big='10만원은 전액', small='2026년 기부 기준', col=GOLD,
         items=['10만원까지 지방소득세 포함 전액', '10만원 초과 20만원까지 44%', '20만원 초과분은 16.5%'],
         say='고향사랑기부제는 십만원까지 전액을 세금에서 빼 줍니다. 십만원을 넘으면 비율이 낮아집니다.'),
    dict(kind='list', title='조건', big='낼 세금 확인', small='조세특례제한법 제58조', col=RED,
         items=['낼 세금에서 빼 주는 방식', '결정세액이 0원이면 환급 없음', '못 받은 금액은 이월 안 됨'],
         say='다만 낼 세금이 없으면 돌려받지 못하고, 다음 해로 넘어가지도 않습니다. 결정세액부터 확인하세요.'),
    dict(kind='list', title='2027년', big='지역별 차등', small='2027년 1월 1일 시행', col=GREEN,
         items=['10만원 이하는 그대로', '일부 권역은 10만원 초과분 50%', '올해 기부는 지금 비율 적용'],
         say='이천이십칠년부터는 십만원을 넘는 부분의 공제율이 지역에 따라 달라집니다. 올해 기부에는 지금 비율이 적용됩니다.'),
    dict(kind='cta', title='저장해두세요', big='31일까지', small='홈택스 · 세무 전문가 확인', col=GOLD,
         panel='프로필 링크 → 블로그에 전체 정리',
         say='저장해 두세요. 올해 분은 십이월 삼십일일까지 기부해야 합니다.'),
]

CAPTION = '''고향사랑기부제 세액공제를 정리했습니다.

1. 10만원까지는 전액, 20만원까지 초과분 44%, 그 위는 16.5%입니다(2026년 기부).
2. 낼 세금이 없으면 돌려받지 못하고 이월되지 않습니다.
3. 2027년부터 10만원 초과분은 지역 권역에 따라 달라집니다.

자세한 내용은 블로그에 정리해두었습니다. 구체적 사안은 홈택스나 전문가와 확인하세요. 특정 상품 가입을 권유하지 않습니다.

#고향사랑기부제 #연말정산 #세액공제 #결정세액'''


def main():
    K.publish(SCENES, CAPTION, TITLE)


if __name__ == '__main__':
    K.make_video(SCENES, os.environ.get('KB_OUT') or 'npa_anim_test.mp4')
