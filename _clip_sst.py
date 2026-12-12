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
desc = "실손보험 청구서류를 금융위원회 실손24 안내와 상법 기준으로 정리했습니다. 실손24로 청구하면 병원에서 서류를 발급받지 않아도 되지만 병원이 연계돼 있어야 합니다. 안내 시점 의료기관 연계율은 47%였고 연계 전 병원은 영수증과 세부내역서 등 종이 서류로 청구합니다. 구간별 서류는 보험사마다 달라 확인하지 못했습니다. 보험금청구권은 3년이 지나면 소멸합니다. 내 계약의 서류는 보험사에 확인하세요. 특정 상품 가입을 권유하지 않습니다. #실손보험 #실손24 #보험금청구"
sys.exit(subprocess.run([sys.executable,'naver_clip_poster.py','_tmp_vid/kb_anim.mp4',desc,'실손보험청구서류, 실손24로 청구하면','1']).returncode)
