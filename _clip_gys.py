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
desc = "증여세 10년 합산은 상속세 및 증여세법 제47조 제2항에 따라 증여일 전 10년 이내에 같은 사람에게 받은 증여가 합계 1천만 원 이상이면 이번 증여세 과세가액에 더하는 제도입니다. 증여자가 직계존속이면 그 배우자도 같은 사람으로 봅니다. 합산한 증여의 납부세액은 제58조에 따라 공제하고, 12월 증여는 다음 해 3월 31일까지 신고합니다. 내 증여세는 세무서나 세무 전문가에게 확인하세요. 특정 상품 가입을 권유하지 않습니다. #증여세 #증여세10년합산 #증여재산공제"
sys.exit(subprocess.run([sys.executable,'naver_clip_poster.py','_tmp_vid/kb_anim.mp4',desc,'증여세 10년 합산, 같은 사람에게','1']).returncode)
