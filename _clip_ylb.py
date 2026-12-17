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
desc = "유류분 비율과 청구 기한을 민법 기준으로 정리했습니다. 자녀와 배우자는 법정상속분의 2분의 1, 부모는 3분의 1이고 형제자매는 2024년에 삭제됐습니다. 부족분은 가액으로 청구하고 청구한 날부터 이자가 붙습니다. 안 날부터 1년, 상속개시 후 10년이 지나면 소멸합니다. 사망보험금과 유류분의 관계는 확인하지 못했습니다. 구체적 사안은 전문가와 확인하세요. 특정 상품 가입을 권유하지 않습니다. #유류분 #유류분비율 #상속"
sys.exit(subprocess.run([sys.executable,'naver_clip_poster.py','_tmp_vid/kb_anim.mp4',desc,'유류분, 자녀와 배우자는','1']).returncode)
