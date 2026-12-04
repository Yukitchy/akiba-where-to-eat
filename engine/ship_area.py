#!/usr/bin/env python3
"""packs/<area>/{buy,drink}.json(+photos.json) -> build -> og.png -> ~/where-to-eat/<area>/{buy,drink}/ へ配置。
使い方: python3 engine/ship_area.py <area-slug> "<OG用の地名>" [buy|drink ...]   ※gitは触らない"""
import sys,json,pathlib,urllib.request,shutil,tempfile
E=pathlib.Path(__file__).resolve().parent; sys.path.insert(0,str(E)); R=E.parent
import build,make_og_area
W=pathlib.Path.home()/'where-to-eat'
def photos(area,kind):
    PH=json.loads((R/'packs'/area/'photos.json').read_text()); p=json.loads((R/'packs'/area/f'{kind}.json').read_text())
    tmp=pathlib.Path(tempfile.mkdtemp()); fs=[]
    for s in p['places']:
        L=PH.get(s['id']) or []
        if not L: continue
        try:
            u=L[0][0]; f=tmp/f'{len(fs)}.jpg'
            req=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0','Referer':''}); f.write_bytes(urllib.request.urlopen(req,timeout=30).read()); fs.append(str(f))
        except Exception as e: print('og skip',s['id'],e)
    return fs
def merge_photos(area):
    d=R/'packs'/area; m={}
    for f in (d/'photos.json',d/'photos_buy.json',d/'photos_drink.json'):
        if f.exists(): m.update(json.loads(f.read_text()))
    (d/'photos.json').write_text(json.dumps(m,ensure_ascii=False))
def main(area,label,kinds):
    merge_photos(area)
    for k in kinds:
        build.build(k,area)
        out=W/area/k; out.mkdir(parents=True,exist_ok=True)
        shutil.copy(R/'out'/area/k/'index.html',out/'index.html')
        fs=photos(area,k); assert len(fs)>=4,'og用の写真が足りない'
        make_og_area.build(label,k,fs,str(out/'og.png'))
        print('shipped',out)
if __name__=='__main__': main(sys.argv[1],sys.argv[2],sys.argv[3:] or ['buy','drink'])
