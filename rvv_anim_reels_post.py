#!/usr/bin/env python3
"""보험부활 릴스 — kb_anim 4장면. 사실 출처: 상법 제650조의2·생명보험 표준약관."""
import os, sys
sys.stdout.reconfigure(encoding='utf-8')
import kb_anim as K
from kb_anim import RED, GREEN, GOLD

TITLE = '보험 실효 부활 블로그 유도 릴스(애니메이션)'

SCENES = [
    dict(kind='list', title='해지됐다면', big='끝일까요?', small='보험료 미납 해지', col=RED,
         items=['보험료가 밀림', '납입 독촉', '계약 해지'],
         say='보험료를 못 내서 보험이 해지됐다면, 다시 살릴 수 있을까요.'),
    dict(kind='list', title='부활', big='3년 안에', small='해약환급금 미수령', col=GOLD,
         items=['해지된 날부터 3년', '밀린 보험료와 이자', '회사의 승낙 필요'],
         say='해약환급금을 받지 않았다면, 해지된 날부터 삼 년 안에 부활을 청약할 수 있습니다. 밀린 보험료와 이자를 내고, 회사의 승낙을 받아야 합니다.'),
    dict(kind='cta', title='저장해두세요', big='내 계약 확인', small='공백 사고는 보장 안 됨', col=GREEN,
         panel='프로필 링크 → 블로그에 전체 정리',
         say='해지돼 있던 동안의 사고는 보장되지 않습니다. 저장해 두고 내 계약부터 확인하세요.'),
]

CAPTION = '''보험료 미납으로 해지된 보험, 다시 살릴 수 있습니다.

해약환급금을 받지 않았다면 해지된 날부터 3년 안에 부활을 청약할 수 있습니다. 회사의 승낙이 필요하고 공백 기간의 사고는 보장되지 않습니다. 특정 상품의 가입이나 해지를 권하지 않습니다.

#보험실효 #보험부활 #보험료미납'''


def main():
    K.publish(SCENES, CAPTION, TITLE)


if __name__ == '__main__':
    K.make_video(SCENES, os.environ.get('KB_OUT') or 'npa_anim_test.mp4')
