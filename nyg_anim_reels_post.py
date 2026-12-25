#!/usr/bin/env python3
"""국민연금 2027 릴스 — kb_anim 4장면. 사실 출처: 국민연금법 제88조·부칙."""
import os, sys
sys.stdout.reconfigure(encoding='utf-8')
import kb_anim as K
from kb_anim import RED, GREEN, GOLD

TITLE = '국민연금 2027 블로그 유도 릴스(애니메이션)'

SCENES = [
    dict(kind='list', title='국민연금', big='2027년 10%', small='국민연금법 부칙', col=GOLD,
         items=['보험료율 9.5%에서 10%로', '직장가입자 본인 몫은 5%', '지역가입자는 10% 모두 본인 부담'],
         say='이천이십칠년부터 국민연금 보험료율이 십 퍼센트가 됩니다.'),
    dict(kind='list', title='월급 300만원', big='7,500원 더', small='직장가입자 본인 · 가정 계산', col=RED,
         items=['142,500원에서 150,000원', '지역가입자는 15,000원 증가', '상한·하한에 따라 달라짐'],
         say='기준소득이 삼백만원인 직장인은 한 달에 칠천오백원을 더 냅니다.'),
    dict(kind='list', title='추납', big='12월엔 9.5%', small='2026년 12월 특례', col=GREEN,
         items=['12월 신청, 같은 달 납부', '대상은 못 낸 가입 기간 등', '대상 확인은 국민연금공단'],
         say='못 냈던 기간이 있다면, 이번 달에 추납을 신청하고 이번 달에 내면 구점오 퍼센트로 계산합니다.'),
    dict(kind='cta', title='저장해두세요', big='31일 전에', small='국민연금공단 1355 확인', col=GOLD,
         panel='프로필 링크 → 블로그에 전체 정리',
         say='저장해 두고, 대상인지 먼저 확인하세요.'),
]

CAPTION = '''2027년 국민연금 보험료와 12월 추납을 정리했습니다.

1. 보험료율 10%, 직장가입자 본인 5%.
2. 2026년 12월에 신청하고 같은 달에 내는 추납은 9.5%.
3. 2027년 연금액 인상률은 아직 미정.

자세한 내용은 블로그에 정리해두었습니다. 추납 대상은 국민연금공단에서 확인하세요. 특정 상품 가입을 권유하지 않습니다.

#국민연금 #국민연금보험료 #추납 #노후준비'''


def main():
    K.publish(SCENES, CAPTION, TITLE)


if __name__ == '__main__':
    K.make_video(SCENES, os.environ.get('KB_OUT') or 'npa_anim_test.mp4')
