#!/usr/bin/env python3
"""5세대 실손 전환 릴스 — kb_anim 4장면. 사실 출처: 금융위원회 2026.11.19 보도자료."""
import os, sys
sys.stdout.reconfigure(encoding='utf-8')
import kb_anim as K
from kb_anim import RED, GREEN, GOLD

TITLE = '5세대 실손 전환 블로그 유도 릴스(애니메이션)'

SCENES = [
    dict(kind='list', title='5세대 실손', big='3년 50%', small='전환 할인', col=GOLD,
         items=['2013년 3월 이전 재가입 조건 없는 실손', '가입한 보험사의 5세대로 전환', '대상기간 2027년 5월 22일까지'],
         say='오래된 실손을 오세대로 바꾸면 삼 년 동안 보험료를 반값으로 해 줍니다.'),
    dict(kind='list', title='대신', big='보장 축소', small='4세대와 비교', col=RED,
         items=['비중증 비급여 한도 1,000만원', '입원 자기부담률 50%', '도수치료·비급여 주사 제외'],
         say='대신 중증이 아닌 비급여는 보장이 줄고, 도수치료는 빠집니다.'),
    dict(kind='list', title='주의', big='해지 주의', small='할인 조건', col=GREEN,
         items=['실손이 붙은 기존 계약 해지 시', '할인 제외 또는 중단', '철회는 조건에 따라 6개월 이내'],
         say='실손이 붙어 있던 계약을 해지하면 할인이 사라질 수 있습니다.'),
    dict(kind='cta', title='저장해두세요', big='비교 먼저', small='내 병원비부터 확인', col=GOLD,
         panel='프로필 링크 → 블로그에 전체 정리',
         say='저장해 두고, 바꾸기 전에 내 병원비부터 확인하세요.'),
]

CAPTION = '''5세대 실손 전환 할인 조건을 정리했습니다.

1. 전환하면 3년간 50% 할인, 대상기간 2027년 5월 22일까지.
2. 비중증 비급여는 한도 1,000만원, 입원 자기부담 50%.
3. 실손이 붙은 기존 계약을 해지하면 할인에서 빠질 수 있습니다.

자세한 내용은 블로그에 정리해두었습니다. 특정 상품 가입이나 전환을 권유하지 않습니다.

#실손보험 #5세대실손 #실손전환 #보험료'''


def main():
    K.publish(SCENES, CAPTION, TITLE)


if __name__ == '__main__':
    K.make_video(SCENES, os.environ.get('KB_OUT') or 'npa_anim_test.mp4')
