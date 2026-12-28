#!/usr/bin/env python3
"""청약철회 릴스 — kb_anim 4장면. 사실 출처: 금융소비자보호법 제46조."""
import os, sys
sys.stdout.reconfigure(encoding='utf-8')
import kb_anim as K
from kb_anim import RED, GREEN, GOLD

TITLE = '보험 청약철회 블로그 유도 릴스(애니메이션)'

SCENES = [
    dict(kind='list', title='날짜 문제', big='마감은 언제?', small='3월 2일 청약', col=RED,
         items=['증권은 3월 25일 도착', '15일을 세면 4월 9일', '정답은 4월 1일'],
         say='삼월 이일에 청약하고 증권을 이십오일에 받았다면, 철회 마감은 언제일까요.'),
    dict(kind='list', title='이유', big='먼저 끝나는 날', small='법 제46조', col=GOLD,
         items=['증권 받은 날부터 15일', '청약한 날부터 30일', '둘 중 먼저 오는 날'],
         say='정답은 사월의 첫날입니다. 증권 받고 십오일과 청약 후 삼십일 중 먼저 오는 날이 마감입니다.'),
    dict(kind='cta', title='저장해두세요', big='두 날짜 확인', small='청약일 · 증권 수령일', col=GREEN,
         panel='프로필 링크 → 블로그에 전체 정리',
         say='저장해 두고, 청약한 날부터 확인하세요.'),
]

CAPTION = '''보험 청약철회 마감일, 증권 받고 15일이 전부가 아닙니다.

청약 후 30일이 먼저 오면 거기서 끝납니다(금융소비자보호법 제46조). 예외가 있으니 약관을 확인하세요. 특정 상품의 가입이나 철회를 권하지 않습니다.

#보험청약철회 #보험가입 #보험료환급'''


def main():
    K.publish(SCENES, CAPTION, TITLE)


if __name__ == '__main__':
    K.make_video(SCENES, os.environ.get('KB_OUT') or 'npa_anim_test.mp4')
