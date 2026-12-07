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
desc = "연말정산 부양가족 기본공제는 소득세법 제50조에 따라 요건을 갖춘 한 명당 연 150만 원을 소득에서 공제합니다. 부모는 60세 이상, 자녀는 20세 이하, 형제자매는 20세 이하 또는 60세 이상이고 소득금액 합계 100만 원 이하(근로소득만 있으면 총급여 500만 원 이하)여야 합니다. 같은 가족을 둘이 올리면 직전에 공제받은 사람이 우선합니다. 내 공제 가능 여부는 홈택스나 세무 전문가에게 확인하세요. 특정 상품 가입을 권유하지 않습니다. #연말정산 #부양가족공제 #기본공제"
sys.exit(subprocess.run([sys.executable,'naver_clip_poster.py','_tmp_vid/kb_anim.mp4',desc,'연말정산 부양가족 공제, 생계를 같이','1']).returncode)
