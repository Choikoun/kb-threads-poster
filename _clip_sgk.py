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
desc = "상속세 신고기한을 상속세 및 증여세법과 국세기본법 기준으로 정리했습니다. 상속개시일이 속하는 달의 말일부터 6개월 이내에 신고해야 하고 외국에 주소가 있으면 9개월입니다. 기한 안에 신고하면 3% 공제를 받고, 신고하지 않으면 무신고가산세 20%가 붙고 일괄공제는 5억 원만 적용됩니다. 기한이 지나도 기한 후 신고로 가산세를 일부 감면받을 수 있습니다. 기간 계산 세부는 확인하지 못했습니다. 실제 신고는 세무 전문가와 확인하세요. 특정 상품 가입을 권유하지 않습니다. #상속세신고기한 #상속세 #무신고가산세"
sys.exit(subprocess.run([sys.executable,'naver_clip_poster.py','_tmp_vid/kb_anim.mp4',desc,'상속세신고기한, 사망한 달 말일부터 6개월','1']).returncode)
