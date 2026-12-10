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
desc = "달러연금보험 생활자금형은 이율확정기간 중 매월 생활자금이 나오지만 받지 않고 적립이율로 쌓아둘 수도 있습니다. 10년 이율확정형 연금강화형은 이율확정 종료 시점에 일시납 보험료의 15%가 적립액에 더해지고 보너스 발생일 전에 해지하면 받지 못합니다. 이율확정기간 중 해지하면 시장가격조정률이 적용됩니다. 현재 공시이율과 사업비는 확인하지 못했습니다. 실제 조건은 약관과 보험사에 확인하세요. 특정 상품 가입을 권유하지 않습니다. #달러연금보험 #연금강화형 #이율확정형"
sys.exit(subprocess.run([sys.executable,'naver_clip_poster.py','_tmp_vid/kb_anim.mp4',desc,'달러연금보험 생활자금은 받아도 되고','1']).returncode)
