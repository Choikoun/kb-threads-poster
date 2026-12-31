#!/usr/bin/env python3
"""쇼핑 글 자산 일괄 생성(이미지·릴스 모듈·캡션). 매일 반복 작업의 토큰을 줄이기 위해 만든 도구(2026-11-13).
사용: python shop_make.py <글폴더>      (글폴더/spec.json 필요, naver.txt 는 따로 작성)
spec.json 예시는 shop_spec_example.json 참고.
만드는 것: 글폴더/01_*.jpg(펙셀 대표) + spec.images 의 PNG + shop_reel_<key>_split_anim.py + _cap_<key>_ig/th/th_reply/tt.txt
"""
import sys, os, re, json, ast
sys.stdout.reconfigure(encoding='utf-8')
from dotenv import load_dotenv; load_dotenv()
from PIL import Image, ImageDraw
from card_generator import load_font, hex_to_rgb

BG = "#F7F5F0"; NAVY = "#1B2A4A"; GOLD = "#B8925A"; GRAY = "#6B7280"; RED = "#B5473A"; GREEN = "#2F7D5D"; W = 1200
c = hex_to_rgb


def canvas(h):
    im = Image.new('RGB', (W, h), c(BG))
    return im, ImageDraw.Draw(im)


def head(d, t, s):
    d.text((60, 55), t, font=load_font('extrabold', 40), fill=c(NAVY))
    d.text((60, 120), s, font=load_font('regular', 26), fill=c(GRAY))


def img_bars(o):
    """rows: [[라벨, 숫자]], footer: 하단 강조 문구, unit: 단위(기본 '원')"""
    rows, unit = o['rows'], o.get('unit', '원')
    mx = max(v for _, v in rows) * 1.08
    im, d = canvas(200 + 135 * len(rows) + 110)
    head(d, o['title'], o['sub'])
    y = 190
    for n, v in rows:
        d.text((60, y), n, font=load_font('bold', 26), fill=c(GRAY))
        w = int(880 * v / mx)
        d.rectangle([60, y + 44, 60 + w, y + 100], fill=c(GOLD))
        d.text((60 + w + 14, y + 72), f"{v:,}{unit}", font=load_font('extrabold', 30), fill=c(NAVY), anchor='lm')
        y += 135
    if o.get('footer'):
        d.text((60, y), o['footer'], font=load_font('extrabold', 32), fill=c(RED))
    return im


def img_kv(o):
    """rows: [[항목, 값]]"""
    rows = o['rows']
    im, d = canvas(190 + 108 * len(rows) + 60)
    head(d, o['title'], o['sub'])
    y = 190
    for a, b in rows:
        d.rectangle([40, y, W - 40, y + 92], fill=c("#FFFFFF"))
        d.text((80, y + 46), a, font=load_font('bold', 26), fill=c(GRAY), anchor='lm')
        d.text((W - 80, y + 46), b, font=load_font('extrabold', 28), fill=c(NAVY), anchor='rm')
        y += 108
    return im


def img_table(o):
    """hdr: [열 제목...], rows: [[...]] (첫 열은 넓게)"""
    hdr, rows = o['hdr'], o['rows']
    n = len(hdr)
    xs = [50] + [330 + int((W - 380) * i / (n - 1)) for i in range(n - 1)]
    im, d = canvas(190 + 52 + 112 * len(rows) + 60)
    head(d, o['title'], o['sub'])
    y = 190
    for i, h in enumerate(hdr):
        d.text((xs[i], y), h, font=load_font('extrabold', 24), fill=c(GOLD))
    y += 52
    for r in rows:
        d.rectangle([30, y - 8, W - 30, y + 84], fill=c("#FFFFFF"))
        for i, t in enumerate(r):
            d.text((xs[i], y + 38), t, font=load_font('bold', 21), fill=c(NAVY), anchor='lm')
        y += 112
    return im


def img_cards(o):
    """rows: [[라벨, 값]] 큰 카드"""
    rows = o['rows']
    im, d = canvas(200 + 145 * len(rows) + 40)
    head(d, o['title'], o['sub'])
    y = 200
    for a, b in rows:
        d.rectangle([40, y, W - 40, y + 120], fill=c("#FFFFFF"), outline=c(GOLD), width=3)
        d.text((80, y + 60), a, font=load_font('bold', 28), fill=c(GRAY), anchor='lm')
        d.text((W - 80, y + 60), b, font=load_font('extrabold', 34), fill=c(NAVY), anchor='rm')
        y += 145
    return im


def img_checklist(o):
    items = o['items']
    rows = (len(items) + 1) // 2
    im, d = canvas(200 + 190 * rows + 40)
    head(d, o.get('title', '결제 전 확인할 6가지'), o['sub'])
    for i, t in enumerate(items):
        col, row = i % 2, i // 2
        x0, y0 = 60 + col * 570, 200 + row * 190
        d.rectangle([x0, y0, x0 + 540, y0 + 150], fill=c("#FFFFFF"), outline=c(GOLD), width=3)
        d.text((x0 + 40, y0 + 75), "□", font=load_font('extrabold', 44), fill=c(GREEN), anchor='lm')
        d.text((x0 + 100, y0 + 75), t, font=load_font('bold', 22), fill=c(NAVY), anchor='lm')
    return im


def img_product(o):
    """쿠팡 파트너스 API 의 상품 사진 카드. o: pid(상품번호), q(검색어), title(표시 이름), price(표시 문구), note(한 줄), rocket(bool)
    사진은 쿠팡 파트너스 API 가 주는 productImage 만 쓴다(공식몰 이미지는 저작권 때문에 쓰지 않는다)."""
    import io, requests
    import coupang_api as ca
    url = None
    for q in dict.fromkeys([o['q'], o['title'], f"{o['q']} {o['title']}"]):  # 못 찾으면 다른 검색어로 재시도
        code, j = ca.search(q, limit=10)
        for x in j.get('data', {}).get('productData', []):
            if str(x['productId']) == str(o['pid']):
                url = x['productImage']
                break
        if url:
            break
    im, d = canvas(520)
    d.rectangle([40, 40, W - 40, 480], fill=c("#FFFFFF"), outline=c(GOLD), width=3)
    if url:
        ph = Image.open(io.BytesIO(requests.get(url, timeout=20).content)).convert('RGB').resize((400, 400))
        im.paste(ph, (70, 60))
    else:
        print('경고: 상품 사진 없음', o['pid'])
    d.text((520, 110), o['title'], font=load_font('extrabold', 34), fill=c(NAVY))
    d.text((520, 200), o['price'], font=load_font('extrabold', 52), fill=c(RED))
    if o.get('rocket'):
        d.text((520, 280), "로켓 표기", font=load_font('bold', 28), fill=c(GREEN))
    d.text((520, 350), o.get('note', ''), font=load_font('regular', 26), fill=c(GRAY))
    d.text((520, 430), "쿠팡 검색 목록 표기 · 옵션별로 달라요", font=load_font('regular', 22), fill=c(GRAY))
    return im


KINDS = dict(bars=img_bars, kv=img_kv, table=img_table, cards=img_cards, checklist=img_checklist, product=img_product)


# 2026-12-30: 화면은 shop_reel_v2.py(배경 영상 + 큰 상품 사진 + 숫자 막대). 배경 영상은 Pexels 무료 영상(사용자 승인 12-30).
V2_RENDER = 'import shop_reel_v2\nrender = shop_reel_v2.make(IMG, SCENES)\n\n\n'


def save_broll(query, folder):
    """Pexels 세로 영상 1개를 3초·720x1280·무음으로 줄여 <폴더>/broll.mp4 로 저장"""
    import requests, tempfile, subprocess
    out = f'{folder}/broll.mp4'
    if os.path.exists(out):
        return
    from stock_card_poster import PEXELS_KEY
    r = requests.get('https://api.pexels.com/videos/search', headers={'Authorization': PEXELS_KEY},
                     params={'query': query, 'per_page': 10, 'orientation': 'portrait'}, timeout=20)
    r.raise_for_status()
    for v in r.json().get('videos', []):
        files = sorted((f for f in v['video_files'] if f.get('file_type') == 'video/mp4' and (f.get('width') or 0) >= 720), key=lambda f: f['width'])
        if v.get('duration', 0) >= 3 and files:
            with tempfile.TemporaryDirectory() as tmp:
                raw = os.path.join(tmp, 'raw.mp4')
                open(raw, 'wb').write(requests.get(files[0]['link'], timeout=120).content)
                subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-t', '3', '-i', raw, '-an', '-vf',
                                'scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,fps=30', '-c:v', 'libx264', '-crf', '28', out], check=True)
                print('배경 영상', v['url'], f"원본 {os.path.getsize(raw)//1024}KB → {os.path.getsize(out)//1024}KB")
            return
    print('경고: 배경 영상 없음(남색 배경으로 만듭니다):', query)


def save_raw_photo(pid, q, folder):
    import io, requests
    import coupang_api as ca
    out = f'{folder}/raw_{pid}.jpg'
    if os.path.exists(out):
        return
    code, j = ca.search(q, limit=10)
    for x in j.get('data', {}).get('productData', []):
        if str(x['productId']) == str(pid):
            Image.open(io.BytesIO(requests.get(x['productImage'], timeout=20).content)).convert('RGB').save(out, quality=95)
            return
    raise SystemExit(f'릴스용 상품 사진을 못 찾음: {pid} ({q})')


def make_images(spec, folder):
    hero = spec['hero_file']
    if not os.path.exists(f'{folder}/{hero}'):
        from stock_card_poster import search_pexels_photo
        print('대표이미지', search_pexels_photo(spec['hero_query'], output_path=f'{folder}/{hero}', orientation='landscape'))
    for o in spec['images']:
        KINDS[o['kind']](o).save(f"{folder}/{o['file']}")
        print('이미지', o['file'])
    qs = {o['pid']: o['q'] for o in spec['images'] if o['kind'] == 'product'}
    for sc in spec['reel']['scenes']:
        for pid in sc.get('pids', []):
            save_raw_photo(pid, qs[pid], folder)
    save_broll(spec['broll_query'], folder)


def make_reel_module(spec, folder):
    key = spec['key']
    src = open('shop_reel_c3_split_anim.py', encoding='utf-8').read()
    h = src[:src.index('SCENES = [')]
    tail = src[src.index('_bg = {}'):]
    doc = f"{spec['keyword']} 릴스 분할비교형({spec['date']}): shop_make.py 가 spec.json 으로 생성.\nSHOP_VOICE / SHOP_OUT / SHOP_PREVIEW"
    h = re.sub(r'""".*?"""', '"""' + doc + '"""', h, count=1, flags=re.S)
    h = h.replace("IMG = 'blog_images/shop_2026-11-06_타임모어C3'", "IMG = '" + folder.replace('\\', '/') + "'")
    h = h.replace("reel_c3_split.mp4", f"reel_{key}_split.mp4").replace("BG = '01_타임모어C3_대표이미지.jpg'", "BG = '" + spec['hero_file'] + "'")
    # 2026-12-27: 쇼츠·릴스·틱톡 설명란 링크는 눌리지 않음 → 프로필 링크의 블로그로 안내('설명란' 금지)
    cta = dict(kind='cta', title='전체 비교는 블로그에', head="프로필 링크 → 블로그", note='직접 써본 후기 아님 · 쿠팡 파트너스 수수료',
               say=spec['reel'].get('loop_say', '전체 비교는 프로필 링크의 블로그에 있어요. 그래서 차이가 뭐였냐면,'))  # 첫 장면으로 이어지는 반복 재생
    # 2026-12-24 영상 스킬 적용: 행동 요청은 링크 하나만, 광고 문구는 플랫폼 버튼에 가리지 않는 높이로
    tail, n1 = re.subn(r"\n        if t > 0\.6:\n.*?댓글에 .*?\n(?=    ImageDraw)", "\n", tail, flags=re.S)
    tail, n2 = re.subn(r"\(A\.W // 2, 1790\)", "(A.W // 2, 1450)", tail)  # 자막이 h*0.68(1306~1400)이라 그 아래
    assert n1 == 1 and n2 == 1, f'릴스 틀이 바뀌었어요(댓글 안내 {n1}, 광고 문구 {n2})'
    scenes = spec['reel']['scenes'] + [cta]
    main_at = tail.index("if __name__ == '__main__':")
    tail = tail[:main_at] + V2_RENDER + tail[main_at:]
    code = h + 'SCENES = [\n' + ''.join('    ' + repr(s) + ',\n' for s in scenes) + ']\n' + tail
    ast.parse(code)
    name = f'shop_reel_{key}_split_anim.py'
    open(name, 'w', encoding='utf-8').write(code)
    print('릴스 모듈', name)


def check_reel(spec):
    """영상 규칙 점검(권고). 첫 문장에 키워드와 숫자 차이, 제목·설명 첫머리에 키워드."""
    kw = spec['keyword'].replace(' ', '')
    brand = spec['keyword'].split()[0]
    first = spec['reel']['scenes'][0]
    hook = re.split(r'(?<=[.?!])\s', first['say'])[0]
    warn = []
    if '설명란' in spec['reel'].get('loop_say', '') or any('설명란' in sc.get('say', '') for sc in spec['reel']['scenes']):
        warn.append('영상에서 "설명란" 링크를 안내함(눌리지 않음 → 프로필 링크의 블로그)')
    if sum(len(sc.get('say', '')) for sc in spec['reel']['scenes']) < 110:
        warn.append('대사가 짧음(조회수 상위 영상은 28~38초) → 장면 음성 합계 110~150자')
    if re.search(r'[A-Z]{2,}[-]?\d{2,}', spec['yt_title']):
        warn.append('영상 제목에 모델번호가 있음(상위 영상은 생활 품목 이름) → 빼기')
    if not re.search(r'차이|왜|vs|\?|면 ', spec['yt_title']):
        warn.append('영상 제목에 "N원 차이 / 왜 / A vs B / ~면" 형태가 없음')
    if first.get('kind') != 'photo':
        warn.append('첫 장면이 상품 사진(kind=photo)이 아님')
    if len(first['say']) > 50:
        warn.append(f'첫 장면 음성이 길어요({len(first["say"])}자, 50자 이내: 설명은 둘째 장면으로)')
    if len(hook) > 32:
        warn.append(f'음성 첫 문장이 길어요({len(hook)}자, 32자 이내): {hook}')
    if brand not in hook:
        warn.append(f'음성 첫 문장에 "{brand}" 없음')
    if not re.search(r'\d', first.get('head', '')):
        warn.append('첫 화면 큰 글씨(head)에 숫자 없음')
    if not spec['yt_title'].replace(' ', '').startswith(kw):
        warn.append(f'유튜브 제목이 키워드 "{spec["keyword"]}"로 시작하지 않음')
    if kw not in re.split(r'[,.]\s', spec['caption']['headline'])[0].replace(' ', ''):
        warn.append('설명 첫 구절에 키워드 없음')
    print(f'영상 점검: 권고 {len(warn)}개')
    for w in warn:
        print('  -', w)


def make_captions(spec):
    key, cap = spec['key'], spec['caption']
    link = f"쿠팡 {cap['reply_name']} 보기: {spec['reply_link']}"
    ig = (f"[광고] 쿠팡 파트너스 수수료 포함\n{cap['headline']}\n{cap['detail']}\n{link}\n"
          f"※ 직접 써본 후기가 아닌 가격 정보 정리예요. 이 포스팅은 쿠팡 파트너스 활동의 일환으로, 수수료를 제공받습니다.\n\n{cap['tags']} #광고\n")
    th = f"{cap['headline']}\n{cap['detail_short']}\n쿠팡 링크는 아래 댓글에 있어요. 직접 써본 후기가 아닌 가격 정보 정리예요.\n"
    files = {f'_cap_{key}_ig.txt': ig, f'_cap_{key}_tt.txt': ig, f'_cap_{key}_th.txt': th,
             f'_cap_{key}_th_reply.txt': f"쿠팡 {cap['reply_name']} 보기 → {spec['reply_link']}\n"}
    for n, t in files.items():
        open(n, 'w', encoding='utf-8').write(t)
    print('캡션', ', '.join(files))


if __name__ == '__main__':
    folder = sys.argv[1].rstrip('/\\')
    spec = json.load(open(f'{folder}/spec.json', encoding='utf-8'))
    make_images(spec, folder)
    make_reel_module(spec, folder)
    make_captions(spec)
    check_reel(spec)
