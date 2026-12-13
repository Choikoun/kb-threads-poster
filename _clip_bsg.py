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
desc = "배우자상속공제를 상속세 및 증여세법 기준으로 정리했습니다. 배우자가 상속받은 금액이 없거나 5억 원 미만이어도 5억 원을 공제하고 한도는 최대 30억 원입니다. 5억 원을 넘겨 공제받으려면 신고기한 다음 날부터 9개월 안에 분할하고 신고해야 합니다. 배우자 사망 후 2차 상속에서는 배우자공제가 없어 1차와 2차를 합쳐 계산해야 합니다. 계산식 세부 항목은 확인하지 못했습니다. 실제 세액은 세무 전문가와 확인하세요. 특정 상품 가입을 권유하지 않습니다. #배우자상속공제 #상속세 #2차상속"
sys.exit(subprocess.run([sys.executable,'naver_clip_poster.py','_tmp_vid/kb_anim.mp4',desc,'배우자상속공제, 최소 5억에 최대 30억','1']).returncode)
