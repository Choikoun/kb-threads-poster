#!/usr/bin/env python3
"""연말정산 간소화 릴스 — kb_anim 4장면. 사실 출처: 국세청 2026.12.28 보도참고자료."""
import os, sys
sys.stdout.reconfigure(encoding='utf-8')
import kb_anim as K
from kb_anim import RED, GREEN, GOLD

TITLE = '연말정산 간소화 블로그 유도 릴스(애니메이션)'

SCENES = [
    dict(kind='list', title='연말정산', big='간소화 개통', small='1월 15일 금요일', col=RED,
         items=['2026년에 쓴 돈', '홈택스에서 조회', '바로 내도 될까'],
         say='연말정산 간소화가 일월 십오일에 열립니다.'),
    dict(kind='list', title='주의', big='다 안 뜹니다', small='영수증 따로', col=GOLD,
         items=['안경·콘택트렌즈', '교복 구입비', '일부 기부금'],
         say='안경이나 교복처럼 화면에 안 뜨는 항목은 영수증을 따로 받아야 할 수 있어요.'),
    dict(kind='cta', title='저장해두세요', big='동의 확인', small='일괄제공은 19일', col=GREEN,
         panel='프로필 링크 → 블로그에 전체 정리',
         say='회사가 일괄제공을 쓰면 일월 십구일까지 동의하세요. 저장해 두세요.'),
]

CAPTION = '''2026년 귀속 연말정산 간소화 서비스는 2027년 1월 15일 개통합니다.

회사가 일괄제공 서비스를 쓰면 1월 19일까지 동의해야 하고, 조회되지 않는 영수증은 따로 챙겨야 합니다.

#연말정산 #연말정산간소화 #13월의월급'''


def main():
    K.publish(SCENES, CAPTION, TITLE)


if __name__ == '__main__':
    K.make_video(SCENES, os.environ.get('KB_OUT') or 'npa_anim_test.mp4')
