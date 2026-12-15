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
desc = "상속포기와 사망보험금을 민법과 상법 기준으로 정리했습니다. 상속포기는 상속개시 있음을 안 날부터 3개월 안에 가정법원에 신고해야 하고 기간을 넘기면 단순승인으로 봅니다. 채무 초과를 몰랐다면 안 날부터 3개월 안에 한정승인을 할 수 있습니다. 수익자로 지정된 상속인이 받는 사망보험금은 고유재산으로 본다는 것이 판례 취지로 소개되지만 판례 원문은 확인하지 못했습니다. 구체적 사안은 변호사나 법률구조공단과 확인하세요. 특정 상품 가입을 권유하지 않습니다. #상속포기 #상속포기기한 #사망보험금"
sys.exit(subprocess.run([sys.executable,'naver_clip_poster.py','_tmp_vid/kb_anim.mp4',desc,'상속포기, 안 날부터 3개월 안에','1']).returncode)
