#!/usr/bin/env python3
"""장기요양등급 릴스 — kb_anim 4장면. 사실 출처: 노인장기요양보험법 시행령 제7조."""
import os, sys
sys.stdout.reconfigure(encoding='utf-8')
import kb_anim as K
from kb_anim import RED, GREEN, GOLD

TITLE = '장기요양등급 블로그 유도 릴스(애니메이션)'

SCENES = [
    dict(kind='list', title='장기요양등급', big='몇 점부터', small='시행령 제7조', col=GOLD,
         items=['1등급 95점 이상', '2등급 75점, 3등급 60점 이상', '4등급 51점 이상'],
         say='장기요양등급은 점수로 정합니다. 일 등급은 구십오 점 이상입니다.'),
    dict(kind='list', title='신청', big='30일 이내', small='국민건강보험공단', col=GREEN,
         items=['신청서와 의사소견서 제출', '공단 직원의 방문 조사', '가족이 대신 신청 가능'],
         say='공단에 신청하면 원칙적으로 삼십 일 안에 판정합니다.'),
    dict(kind='list', title='보험 확인', big='등급 조건', small='상품마다 다름', col=RED,
         items=['지급하는 등급 범위', '인지지원등급 포함 여부', '지정대리청구인 지정 여부'],
         say='간병보험은 지급하는 등급이 상품마다 다르니 약관을 확인하세요.'),
    dict(kind='cta', title='저장해두세요', big='미리 확인', small='부모님 보험증권', col=GOLD,
         panel='프로필 링크 → 블로그에 전체 정리',
         say='저장해 두고, 부모님 증권부터 확인해 보세요.'),
]

CAPTION = '''장기요양등급 점수와 신청 순서를 정리했습니다.

1. 1등급 95점, 2등급 75점, 3등급 60점, 4등급 51점 이상.
2. 신청일부터 30일 이내 판정이 원칙.
3. 간병·치매보험은 상품마다 지급하는 등급이 다릅니다.

자세한 내용은 블로그에 정리해두었습니다. 특정 상품 가입을 권유하지 않습니다.

#장기요양등급 #노인장기요양 #간병보험 #부모님돌봄'''


def main():
    K.publish(SCENES, CAPTION, TITLE)


if __name__ == '__main__':
    K.make_video(SCENES, os.environ.get('KB_OUT') or 'npa_anim_test.mp4')
