#!/usr/bin/env python3
"""퇴직연금 수령방법 릴스 — kb_anim 4장면. 사실 출처: 근로자퇴직급여 보장법 제17조."""
import os, sys
sys.stdout.reconfigure(encoding='utf-8')
import kb_anim as K
from kb_anim import RED, GREEN, GOLD

TITLE = '퇴직연금 수령방법 블로그 유도 릴스(애니메이션)'

SCENES = [
    dict(kind='list', title='퇴직연금 수령방법', big='연금은 55세 · 10년부터', small='근로자퇴직급여 보장법 제17조', col=GOLD,
         items=['55세 이상 가입기간 10년 이상', '연금 지급기간은 5년 이상', '요건 미충족 · 원하면 일시금'],
         say='퇴직연금을 연금으로 받으려면 55세 이상이고 가입기간이 10년 이상이어야 하고, 지급기간은 5년 이상이어야 합니다. 그렇지 않거나 원하면 일시금입니다.'),
    dict(kind='list', title='퇴직하면 급여는', big='IRP 이전이 원칙', small='지정하지 않으면 본인 IRP', col=GREEN,
         items=['가입자가 지정한 IRP 계정으로 이전', '지정하지 않으면 본인 명의 IRP', '지급 사유 발생 후 14일 이내'],
         say='퇴직급여는 가입자가 지정한 IRP 계정으로 이전하는 방법으로 지급됩니다. 지정하지 않으면 본인 명의 IRP로 이전됩니다.'),
    dict(kind='list', title='이전 예외', big='이런 경우는 안 옮겨도 됩니다', small='시행령 제9조', col=RED,
         items=['55세 이후 퇴직', '담보대출 상환 · 사망', '고시 금액 이하는 수치 확인 필요'],
         say='55세 이후 퇴직하거나 담보대출 상환, 사망 같은 경우는 IRP로 옮기지 않아도 됩니다. 고시 금액 이하 기준의 수치는 확인하지 못했습니다.'),
    dict(kind='cta', title='저장해두세요', big='받을 IRP 계정 정했나요?', small='내 조건은 퇴직연금사업자 · 회사 확인', col=GOLD,
         panel='프로필 링크 → 블로그에 전체 정리',
         say='저장해 두세요. 퇴직 전에 받을 IRP 계정을 정하고, 내 조건은 퇴직연금사업자와 회사에 확인하셔야 합니다.'),
]

CAPTION = '''퇴직연금 수령 방법을 한 번에 정리했습니다.

1. 연금은 55세 이상, 가입기간 10년 이상이어야 하고 지급기간은 5년 이상입니다(근로자퇴직급여 보장법 제17조).
2. 퇴직급여는 가입자가 지정한 IRP 계정으로 이전하는 것이 원칙이고, 지정하지 않으면 본인 명의 IRP로 갑니다.
3. 55세 이후 퇴직, 담보대출 상환 등은 이전 예외입니다.

자세한 내용은 블로그에 정리해두었습니다. 내 조건은 퇴직연금사업자와 회사에 확인하세요. 특정 상품 가입을 권유하지 않습니다.

#퇴직연금 #퇴직연금수령 #IRP #퇴직금'''


def main():
    K.publish(SCENES, CAPTION, TITLE)


if __name__ == '__main__':
    K.make_video(SCENES, os.environ.get('KB_OUT') or 'npa_anim_test.mp4')
