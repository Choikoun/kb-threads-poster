import subprocess, json, time, sys, os
sys.stdout.reconfigure(encoding='utf-8')
def sh(*a): return subprocess.run(a, capture_output=True, text=True, encoding='utf-8').stdout.strip()
runs = None
for _ in range(5):
    try:
        runs = json.loads(sh('gh','run','list','--workflow=blog_reel_now.yml','-L','1','--json','databaseId,createdAt')); break
    except Exception:
        time.sleep(10)
rid = str(runs[0]['databaseId']); print('run', rid)
while True:
    try:
        r = json.loads(sh('gh','run','view',rid,'--json','status,conclusion'))
        if r['status']=='completed': break
    except Exception as e:
        print('gh 재시도', str(e)[:60])
    time.sleep(30)
if r['conclusion']!='success': sys.exit('reel failed')
tags = json.loads(sh('gh','release','list','-L','6','--json','tagName'))
os.makedirs('_tmp_vid', exist_ok=True)
for t in tags:
    a = sh('gh','release','view',t['tagName'],'--json','assets','-q','.assets[].name')
    if 'kb_anim.mp4' in a:
        subprocess.run(['gh','release','download',t['tagName'],'-p','kb_anim.mp4','-D','_tmp_vid','--clobber'],check=True); print('영상', t['tagName']); break
desc = "고용보험법 제10조와 시행령 제3조는 1주 소정근로시간 15시간 미만 또는 1개월 60시간 미만 근로자를 적용 제외로 정합니다. 다만 같은 사업장에서 3개월 이상 계속 근로하는 근로자와 일용근로자는 대상입니다. 2026년 3월 17일 공포된 개정법에 따라 2027년 1월 1일부터는 소정근로시간 대신 보수가 소득기준 미만인지를 봅니다. 소득기준 금액은 확인하지 못했습니다. 내 가입 여부는 근로복지공단이나 고용센터에 확인하세요. 특정 상품 가입을 권유하지 않습니다. #고용보험 #고용보험가입 #일용직"
sys.exit(subprocess.run([sys.executable,'naver_clip_poster.py','_tmp_vid/kb_anim.mp4',desc,'고용보험 가입 조건, 주 15시간 이상이면','1']).returncode)
