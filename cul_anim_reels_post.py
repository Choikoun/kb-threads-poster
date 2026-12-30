#!/usr/bin/env python3
"""문화비 공제 릴스 — kb_anim 4장면. 사실 출처: 조세특례제한법 제126조의2."""
import os, sys
sys.stdout.reconfigure(encoding='utf-8')
import kb_anim as K
from kb_anim import RED, GREEN, GOLD

TITLE = '문화비 소득공제 블로그 유도 릴스(애니메이션)'

SCENES = [
    dict(kind='list', title='헬스장도', big='공제 될까?', small='문화비 소득공제', col=RED,
         items=['헬스장·수영장', '영화관·공연', '책·신문·미술관'],
         say='헬스장에 낸 돈도 연말정산에서 공제가 될까요.'),
    dict(kind='list', title='조건', big='30% 공제', small='지정 사업자만', col=GOLD,
         items=['총급여 7천만 원 이하', '사용액이 총급여 25% 초과', '개인강습비는 제외'],
         say='총급여 칠천만 원 이하이고, 카드 사용액이 총급여의 사분의 일을 넘으면 삼십 퍼센트가 공제됩니다. 개인 강습비는 빠집니다.'),
    dict(kind='cta', title='저장해두세요', big='가는 곳 조회', small='문화비 소득공제 누리집', col=GREEN,
         panel='프로필 링크 → 블로그에 전체 정리',
         say='저장해 두고, 다니는 곳이 지정 사업자인지 확인하세요.'),
]

CAPTION = '''헬스장·영화·책값, 연말정산 문화비 소득공제 30%.

총급여 7천만 원 이하 근로자만 해당하고 카드 등 사용액이 총급여의 25%를 넘어야 합니다. 지정 사업자만 되고 개인강습비는 빠집니다(조세특례제한법 제126조의2).

#문화비소득공제 #연말정산 #헬스장소득공제'''


def main():
    K.publish(SCENES, CAPTION, TITLE)


if __name__ == '__main__':
    K.make_video(SCENES, os.environ.get('KB_OUT') or 'npa_anim_test.mp4')
