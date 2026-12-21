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
desc = "퇴직금 지급기한을 근로자와 사업주 입장에서 정리했습니다. 퇴직한 날부터 14일 이내에 지급해야 하고 연장은 당사자 합의로만 가능합니다. 14일이 되는 날의 다음 날부터 연 20% 지연이자가 붙고, 퇴직금을 받을 권리는 3년 시효입니다. 필자 가정으로 3,000만 원이 30일 늦으면 약 49만 원입니다. DB·DC 사업장의 적용과 합의 연장의 서면 여부는 확인하지 못했습니다. 구체적 사안은 노무사나 고용노동부와 확인하세요. 특정 상품 가입을 권유하지 않습니다. #퇴직금지급기한 #퇴직금 #퇴직금지연이자"
sys.exit(subprocess.run([sys.executable,'naver_clip_poster.py','_tmp_vid/kb_anim.mp4',desc,'퇴직금 지급기한은 퇴직한 날부터 14일','1']).returncode)
