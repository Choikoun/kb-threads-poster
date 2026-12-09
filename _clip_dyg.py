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
desc = "달러연금의 세금은 환율 효과와 보험차익을 나눠 봐야 합니다. 소득세법 제16조와 시행령 제25조에 따라 일시납 저축성보험은 계약자 1명당 납입보험료 합계 1억 원 이하이고 최초 납입일부터 10년 이상 유지해야 비과세 요건을 갖출 수 있습니다. 10년 전에 확정기간 연금으로 나눠 받으면 제외됩니다. 달러 보험의 원화 환산 방식과 환율 효과의 과세 여부는 확인하지 못했습니다. 내 과세 여부는 보험사나 세무 전문가에게 확인하세요. 특정 상품 가입을 권유하지 않습니다. #달러연금 #일시납연금보험 #보험차익"
sys.exit(subprocess.run([sys.executable,'naver_clip_poster.py','_tmp_vid/kb_anim.mp4',desc,'달러연금 환차익은 세금이 없다는데','1']).returncode)
