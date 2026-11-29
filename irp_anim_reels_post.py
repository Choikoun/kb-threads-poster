#!/usr/bin/env python3
"""IRP 중도인출 릴스 — kb_anim 4장면. 사실 출처: 근로자퇴직급여 보장법 시행령 제2조·제18조, 소득세법 제129조."""
import os, sys
sys.stdout.reconfigure(encoding='utf-8')
import kb_anim as K
from kb_anim import RED, GREEN, GOLD

TITLE = 'IRP 중도인출 블로그 유도 릴스(애니메이션)'

SCENES = [
    dict(kind='list', title='IRP 중도인출', big='시행령이 정한 사유만', small='퇴직급여법 시행령 제18조', col=GOLD,
         items=['무주택자의 주택 구입과 전세금', '6개월 이상 요양 의료비', '재난 피해, 파산·개인회생'],
         say='IRP는 아무 때나 뺄 수 없습니다. 무주택자의 주택 구입과 전세금, 6개월 이상 요양 의료비, 재난 피해, 파산이나 개인회생 같은 사유가 있어야 합니다.'),
    dict(kind='list', title='학자금·혼례비', big='중도인출 사유 아님', small='담보대출 사유', col=RED,
         items=['대학등록금·혼례비·장례비', '담보제공 사유에 해당', '중도인출 사유에는 없음'],
         say='학자금이나 혼례비는 중도인출 사유가 아니라 담보대출 사유입니다. 이 목적이면 담보대출이 되는지 금융회사에 확인해야 합니다.'),
    dict(kind='list', title='인출하면 세금', big='기타소득 15% 원천징수', small='소득세법 제129조', col=GREEN,
         items=['세액공제 받은 금액과 운용수익', '연금 형태가 아니면 기타소득', '지방소득세 포함 세율은 확인 필요'],
         say='세액공제를 받은 납입액과 운용수익을 연금 형태가 아니게 빼면 기타소득으로 보아 15%가 원천징수됩니다.'),
    dict(kind='cta', title='저장해두세요', big='내 사정이 사유에 해당할까?', small='가능 여부는 금융회사에 확인', col=GOLD,
         panel='프로필 링크 → 블로그에 전체 정리',
         say='저장해 두세요. 내 사정이 인출 사유에 해당하는지는 금융회사에서 서류로 확인하셔야 합니다.'),
]

CAPTION = '''IRP 중도인출, 가능한 사유와 세금을 한 번에 정리했습니다.

1. 시행령 제18조: 주택 구입, 전세금, 6개월 이상 요양 의료비, 재난 피해, 파산·개인회생 등이 사유입니다.
2. 학자금·혼례비·장례비는 담보대출 사유이고 중도인출 사유가 아닙니다.
3. 세액공제 받은 금액을 인출하면 기타소득으로 15%가 원천징수됩니다.

자세한 내용은 블로그에 정리해두었습니다. 내 인출 가능 여부는 금융회사에 확인하세요. 특정 상품 가입을 권유하지 않습니다.

#IRP #IRP중도인출 #퇴직연금 #연금저축'''


def main():
    K.publish(SCENES, CAPTION, TITLE)


if __name__ == '__main__':
    K.make_video(SCENES, os.environ.get('KB_OUT') or 'npa_anim_test.mp4')
