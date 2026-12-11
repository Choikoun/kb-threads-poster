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
desc = "퇴직연금 수령 방법을 근로자퇴직급여 보장법 기준으로 정리했습니다. 연금은 55세 이상이고 가입기간 10년 이상인 가입자에게 지급하며 지급기간은 5년 이상이어야 합니다. 연금 요건을 갖추지 못했거나 원하면 일시금으로 받습니다. 급여는 가입자가 지정한 IRP 계정으로 이전하는 것이 원칙이고 지정하지 않으면 본인 명의 IRP로 이전됩니다. 55세 이후 퇴직 등은 이전 예외입니다. 고시 금액 수치는 확인하지 못했습니다. 내 조건은 퇴직연금사업자와 회사에 확인하세요. 특정 상품 가입을 권유하지 않습니다. #퇴직연금 #퇴직연금수령 #IRP"
sys.exit(subprocess.run([sys.executable,'naver_clip_poster.py','_tmp_vid/kb_anim.mp4',desc,'퇴직연금수령방법, 55세 전에 퇴직하면','1']).returncode)
