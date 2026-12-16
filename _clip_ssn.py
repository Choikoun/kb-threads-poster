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
desc = "상속순위를 민법 기준으로 정리했습니다. 직계비속, 직계존속, 형제자매, 4촌 이내 방계혈족 순이고 배우자는 1·2순위와 함께 상속하며 없으면 단독 상속인이 됩니다. 같은 순위는 균분하고 배우자는 5할을 더합니다. 배우자와 자녀 2명이면 3/7, 2/7, 2/7입니다. 부양의무를 중대하게 위반하면 법원이 상속권 상실을 선고할 수 있습니다. 선순위 전원 포기 시 차순위로 넘어가는 조문은 확인하지 못했습니다. 구체적 사안은 전문가와 확인하세요. 특정 상품 가입을 권유하지 않습니다. #상속순위 #법정상속분 #배우자상속분"
sys.exit(subprocess.run([sys.executable,'naver_clip_poster.py','_tmp_vid/kb_anim.mp4',desc,'상속순위, 자녀가 1순위이고','1']).returncode)
