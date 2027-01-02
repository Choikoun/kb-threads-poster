#!/usr/bin/env python3
"""자동차세 연납 릴스 — kb_anim 4장면. 사실 출처: 지방세법 제128조·시행령 제125조."""
import os, sys
sys.stdout.reconfigure(encoding='utf-8')
import kb_anim as K
from kb_anim import RED, GREEN, GOLD

TITLE = '자동차세 연납 블로그 유도 릴스(애니메이션)'

SCENES = [
    dict(kind='list', title='자동차세', big='연납하세요?', small='2027년 1월', col=RED,
         items=['1년 치 미리 납부', '남은 기간분 공제', '얼마나 깎일까'],
         say='자동차세, 일월에 한 번에 내면 얼마나 깎일까요.'),
    dict(kind='list', title='정답', big='약 4.6%', small='1월 신청 기준', col=GOLD,
         items=['52만 원이면 약 23,800원', '3월은 약 3.8%', '늦을수록 줄어듦'],
         say='일월에 내면 약 사 점 육 퍼센트입니다. 연 오십이만 원이면 이만 삼천팔백 원 정도예요.'),
    dict(kind='cta', title='저장해두세요', big='2월 1일', small='1월 마감일', col=GREEN,
         panel='프로필 링크 → 블로그에 전체 정리',
         say='올해 일월 신청 마감은 이월 첫날입니다. 저장해 두세요.'),
]

CAPTION = '''2027년 자동차세 연납, 1월에 신청하면 연 세액의 약 4.6%가 공제됩니다.

1월 31일이 일요일이라 마감은 2월 1일입니다.

#자동차세연납 #자동차세 #위택스'''


def main():
    K.publish(SCENES, CAPTION, TITLE)


if __name__ == '__main__':
    K.make_video(SCENES, os.environ.get('KB_OUT') or 'npa_anim_test.mp4')
