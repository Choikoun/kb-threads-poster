#!/usr/bin/env python3
"""약관대출 릴스 — kb_anim 4장면. 사실 출처: 금융감독원 보험 가입 후 안내."""
import os, sys
sys.stdout.reconfigure(encoding='utf-8')
import kb_anim as K
from kb_anim import RED, GREEN, GOLD

TITLE = '보험약관대출 블로그 유도 릴스(애니메이션)'

SCENES = [
    dict(kind='list', title='약관대출', big='안 갚으면?', small='해지환급금 범위 대출', col=RED,
         items=['갚는 날을 미룸', '이자가 쌓임', '잔액이 커짐'],
         say='보험약관대출을 받고 갚지 않으면 어떻게 될까요.'),
    dict(kind='list', title='두 가지', big='차감과 해지', small='원리금 확인', col=GOLD,
         items=['보험금에서 원리금 차감', '환급금 초과 시 해지 가능', '해지되면 보장 종료'],
         say='보험금을 받을 때 남은 원금과 이자가 빠집니다. 원리금이 해지환급금을 넘으면 계약이 해지될 수도 있습니다.'),
    dict(kind='cta', title='저장해두세요', big='잔액 확인', small='자동대출납입도 확인', col=GREEN,
         panel='프로필 링크 → 블로그에 전체 정리',
         say='저장해 두고, 지금 대출 잔액부터 확인하세요.'),
]

CAPTION = '''보험약관대출, 갚지 않으면 보험금에서 빠집니다.

원리금이 해지환급금을 넘으면 계약이 해지될 수 있습니다(금융감독원 안내). 상품마다 조건이 다르니 약관을 확인하세요. 특정 상품의 가입이나 대출을 권하지 않습니다.

#보험약관대출 #보험계약대출 #해지환급금'''


def main():
    K.publish(SCENES, CAPTION, TITLE)


if __name__ == '__main__':
    K.make_video(SCENES, os.environ.get('KB_OUT') or 'npa_anim_test.mp4')
