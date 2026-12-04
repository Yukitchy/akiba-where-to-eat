"""既存の静的 EAT ページ(where-to-eat/<area>/index.html)の見出し「Where to eat in」を
EAT / DRINK / BUY 切替ドロップダウンに差し替える（何度実行しても同じ）。使い方: python3 engine/patch_eat_kind.py shinjuku shibuya ..."""
import re,sys,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent)); import switch
W=pathlib.Path.home()/'where-to-eat'
for a in sys.argv[1:]:
    P=W/a/'index.html'; t=P.read_text(encoding='utf-8')
    t=re.sub(r'<style id="kindcss">.*?</style>','',t,flags=re.S); t=re.sub(r'<script id="kindjs">.*?</script>','',t,flags=re.S)
    t=re.sub(r'(<h1>Where to )(?:<details class="kindsw">.*?</details>|eat)( in)',lambda m:m.group(1)+switch.dropdown('eat',a)+m.group(2),t,count=1,flags=re.S)
    assert 'kindsw' in t,a
    t=t.replace('</head>','<style id="kindcss">'+switch.CSS+switch.CHIP_CSS+switch.TIGHT+'</style></head>',1)
    t=t.replace('</body>','<script id="kindjs">'+switch.JS+'</script></body>',1)
    P.write_text(t,encoding='utf-8'); print('patched',a)
