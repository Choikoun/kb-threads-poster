#!/usr/bin/env python3
"""최저임금 릴스 — kb_anim 4장면. 사실 출처: 고용노동부고시 제2026-60호·최저임금법."""
import os, sys
sys.stdout.reconfigure(encoding='utf-8')
import kb_anim as K
from kb_anim import RED, GREEN, GOLD

TITLE = '2027 최저임금 블로그 유도 릴스(애니메이션)'

SCENES = [
    dict(kind='list', title='2027년', big='내 월급은?', small='월 220만 원 가정', col=RED,
         items=['주 40시간 근무', '기본급과 식대', '합계 220만 원'],
         say='월급 이백이십만 원이면, 내년 최저임금에 괜찮을까요.'),
    dict(kind='list', title='정답', big='미달입니다', small='시급 10,700원', col=GOLD,
         items=['220만 원 나누기 209시간', '시급 약 10,526원', '한 달 36,300원 부족'],
         say='미달입니다. 내년 최저 시급은 만 칠백 원이고, 주 사십 시간 기준 월급은 이백이십삼만 육천삼백 원입니다.'),
    dict(kind='cta', title='저장해두세요', big='명세서 확인', small='1월 급여부터', col=GREEN,
         panel='프로필 링크 → 블로그에 전체 정리',
         say='저장해 두고, 일월 급여명세서로 확인하세요.'),
]

CAPTION = '''2027 최저임금 시급 10,700원, 주 40시간 월 2,236,300원.

주 40시간에 기본급과 식대 합계 220만 원이면 미달입니다(가정 계산). 근무시간이 다르면 금액도 달라집니다.

#2027최저임금 #최저시급 #월급'''


def main():
    K.publish(SCENES, CAPTION, TITLE)


if __name__ == '__main__':
    K.make_video(SCENES, os.environ.get('KB_OUT') or 'npa_anim_test.mp4')
