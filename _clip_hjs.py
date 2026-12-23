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
desc = "한정승인의 기한과 절차, 단순승인으로 보는 경우를 정리했습니다. 한정승인은 상속받은 재산 한도에서만 빚을 갚는 조건의 승인입니다. 안 날부터 3개월 안에 재산목록을 붙여 법원에 신고하고, 신고 후 5일 안에 채권자에게 공고합니다. 상속재산을 처분하거나 숨기면 단순승인으로 봅니다. 관할 법원과 서류, 비용은 확인하지 못했습니다. 구체적 사안은 법원이나 전문가와 확인하세요. 특정 상품 가입을 권유하지 않습니다. #한정승인 #상속한정승인 #상속포기"
sys.exit(subprocess.run([sys.executable,'naver_clip_poster.py','_tmp_vid/kb_anim.mp4',desc,'한정승인은 상속받은 재산 한도에서만','1']).returncode)
