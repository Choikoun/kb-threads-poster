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
desc = "종부세 물납은 종합부동산세법 제19조가 2016년 3월 2일 삭제되어 올해분에 적용할 조문이 없는 것으로 읽힙니다. 세액이 250만 원을 넘으면 납부기한이 지난 날부터 6개월 이내 분납할 수 있고, 요건을 갖춘 1세대 1주택자는 담보를 제공해 납부유예를 신청할 수 있습니다. 납부기간은 12월 1일부터 15일까지입니다. 내 납부 방법은 세무서에 확인하세요. 특정 상품 가입을 권유하지 않습니다. #종부세 #종부세물납 #종부세분납"
sys.exit(subprocess.run([sys.executable,'naver_clip_poster.py','_tmp_vid/kb_anim.mp4',desc,'종부세 물납, 2016년 법 개정으로','1']).returncode)
