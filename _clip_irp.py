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
desc = "IRP 중도인출은 근로자퇴직급여 보장법 시행령 제18조가 정한 사유가 있을 때만 가능합니다. 무주택자의 주택 구입과 전세금, 6개월 이상 요양 의료비, 재난 피해, 파산이나 개인회생 등이 해당하고 학자금·혼례비·장례비는 담보대출 사유입니다. 세액공제 받은 금액을 인출하면 기타소득으로 15%가 원천징수됩니다. 내 인출 가능 여부는 금융회사에 확인하세요. 특정 상품 가입을 권유하지 않습니다. #IRP중도인출 #IRP #퇴직연금"
sys.exit(subprocess.run([sys.executable,'naver_clip_poster.py','_tmp_vid/kb_anim.mp4',desc,'IRP 중도인출, 주택 구입','1']).returncode)
