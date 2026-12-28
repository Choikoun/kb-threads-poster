# -*- coding: utf-8 -*-
"""검색·AI 검색용 문답 페이지 생성: answers.json → docs/q/*.html, docs/sitemap.xml.
블로그 본문을 복사하지 않고 질문 하나에 짧게 답한다. 글 발행 뒤 answers.json에 한 항목을 더하고
`python gen_answers.py` 실행 후 push, `python gen_answers.py ping`으로 IndexNow에 알린다."""
import json, os, sys, html, urllib.request

BASE = 'https://choikoun.github.io/kb-threads-poster/'
KEY = '7c1f4e9a2b8d4a6f9e3c5d1b0a7f8e21'
SITE = '재무설계 실전노트'
CONSULT = 'https://naver.me/FRLbSbiJ'
CSS = ('body{font-family:-apple-system,"Malgun Gothic",sans-serif;color:#222;line-height:1.75;margin:0}'
       'main{max-width:640px;margin:0 auto;padding:28px 18px 60px}h1{font-size:21px;color:#0F1F3D;line-height:1.45}'
       'h2{font-size:16px;color:#0F1F3D;margin-top:26px}.a{background:#F4F6F9;border-radius:12px;padding:16px}'
       'small,footer{color:#777;font-size:12px}a{color:#1d5fbf}')
e = html.escape


def page(path, title, desc, body, ld=None):
    ld_tag = '<script type="application/ld+json">%s</script>' % json.dumps(ld, ensure_ascii=False) if ld else ''
    out = ('<!DOCTYPE html>\n<html lang="ko"><head><meta charset="utf-8">'
           '<meta name="viewport" content="width=device-width,initial-scale=1">'
           f'<title>{e(title)} | {SITE}</title><meta name="description" content="{e(desc)}">'
           f'<link rel="canonical" href="{BASE}{path}"><style>{CSS}</style>{ld_tag}</head><body><main>'
           f'{body}<footer><p>일반적인 정보 제공이며 특정 상품의 가입·해지를 권유하지 않습니다. 제도는 바뀔 수 있으니 확인일 이후의 변경은 원문을 확인하세요.</p></footer></main></body></html>\n')
    with open(os.path.join('docs', path), 'w', encoding='utf-8', newline='\n') as f:
        f.write(out)


def build():
    items = json.load(open('answers.json', encoding='utf-8'))
    os.makedirs('docs/q', exist_ok=True)
    for it in items:
        q, a = it['q'], it['a']
        body = (f'<p><a href="./">질문 모음</a></p><h1>{e(q)}</h1><p class="a">{e(a)}</p>'
                '<h2>자세히</h2><ul>' + ''.join(f'<li>{e(x)}</li>' for x in it['points']) + '</ul>'
                '<h2>근거</h2><ul>' + ''.join(f'<li><a href="{e(u)}">{e(n)}</a></li>' for n, u in it['sources']) + '</ul>'
                f'<p><small>확인일 {it["checked"]} · 작성 {SITE}</small></p>'
                f'<p><a href="{it["blog"]}">계산 예시와 더 긴 설명</a> · <a href="{CONSULT}">내 상황 상담 신청</a></p>')
        ld = {'@context': 'https://schema.org', '@type': 'FAQPage', 'dateModified': it['checked'],
              'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}}]}
        page(f'q/{it["id"]}.html', q, a[:150], body, ld)
    rows = ''.join(f'<li><a href="{it["id"]}.html">{e(it["q"])}</a></li>' for it in reversed(items))
    page('q/index.html', '보험·연금 질문 모음', '보험·연금·세금 질문에 근거 조문과 함께 짧게 답합니다.',
         f'<p><a href="../">자료실</a></p><h1>보험·연금 질문 모음</h1><ul>{rows}</ul>')
    urls = [('', None), ('q/', items[-1]['checked'])] + [(f'q/{i["id"]}.html', i['checked']) for i in items]
    with open('docs/sitemap.xml', 'w', encoding='utf-8', newline='\n') as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                + ''.join(f'<url><loc>{BASE}{p}</loc>' + (f'<lastmod>{d}</lastmod>' if d else '') + '</url>\n' for p, d in urls)
                + '</urlset>\n')
    with open(f'docs/{KEY}.txt', 'w', encoding='utf-8', newline='') as f:
        f.write(KEY)
    print('pages', len(items))


def ping():
    items = json.load(open('answers.json', encoding='utf-8'))
    data = {'host': 'choikoun.github.io', 'key': KEY, 'keyLocation': f'{BASE}{KEY}.txt',
            'urlList': [BASE, BASE + 'q/'] + [f'{BASE}q/{i["id"]}.html' for i in items]}
    req = urllib.request.Request('https://api.indexnow.org/indexnow', json.dumps(data).encode(),
                                 {'Content-Type': 'application/json; charset=utf-8'})
    print('IndexNow', urllib.request.urlopen(req, timeout=20).status)


if __name__ == '__main__':
    ping() if sys.argv[1:] == ['ping'] else build()
