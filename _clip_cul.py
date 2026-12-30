import subprocess, json, time, sys, os
sys.stdout.reconfigure(encoding='utf-8')
def sh(*a): return subprocess.run(a, capture_output=True, text=True, encoding='utf-8').stdout.strip()
runs = None
for _ in range(5):
    try:
        runs = json.loads(sh('gh','run','list','--workflow=blog_reel_now.yml','-L','1','--json','databaseId,createdAt'))
        import datetime
        age = (datetime.datetime.now(datetime.timezone.utc) - datetime.datetime.fromisoformat(runs[0]['createdAt'].replace('Z','+00:00'))).total_seconds()
        if age > 900:
            time.sleep(15); continue
        break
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
desc = "문화비 소득공제는 총급여 7천만 원 이하 근로자가 지정 사업자에게 낸 책·공연·영화·헬스장 비용을 30% 공제받는 제도입니다. 카드 등 사용액이 총급여의 25%를 넘어야 하고 개인강습비는 빠집니다. #문화비소득공제 #연말정산"
sys.exit(subprocess.run([sys.executable,'naver_clip_poster.py','_tmp_vid/kb_anim.mp4',desc,'문화비 소득공제, 헬스장','1']).returncode)
