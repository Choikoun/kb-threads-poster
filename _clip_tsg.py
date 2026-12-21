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
desc = "퇴직금 세금의 계산 순서와 세금을 미루는 방법을 정리했습니다. 근속연수공제와 환산급여공제를 거쳐 과세표준을 구하고 기본세율을 적용합니다. 국세청 계산 사례로 근속 20년에 퇴직금 1억 원이면 산출세액은 112만 원입니다. 필자 가정으로 3억 원이면 약 1,804만 원입니다. 연금계좌로 받거나 60일 안에 입금하면 연금외수령 전까지 원천징수하지 않습니다. 지방소득세와 임원 한도는 확인하지 못했습니다. 실제 세액은 세무사와 확인하세요. 특정 상품 가입을 권유하지 않습니다. #퇴직금세금 #퇴직소득세 #IRP"
sys.exit(subprocess.run([sys.executable,'naver_clip_poster.py','_tmp_vid/kb_anim.mp4',desc,'퇴직금 세금은 근속연수공제와','1']).returncode)
