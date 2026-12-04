# エリア別 BUY / DRINK ページ作成ブリーフ（2026-12-04 ユウキ指示「全エリア網羅」）

リポジトリ: /Users/yuki/akiba-where-to-eat （ここだけ書く。git commit/push は**しない**。~/where-to-eat/<area>/{buy,drink}/ へは ship_area.py が置く）
お手本: `packs/otemachi/{buy,drink,photos}.json`（スキーマ・文体・粒度の正）と ライブ https://yukitchy.github.io/where-to-eat/otemachi/drink/ ・/buy/
ビルド: `engine/build.py`（`python3 engine/ship_area.py <area> "<OG用の地名>"` で build→og.png→~/where-to-eat/<area>/{buy,drink}/ 配置まで）
大手町(otemachi)・akihabara は触らない。

## 作るもの（担当エリア1つ分）
- `packs/<area>/buy.json` 10〜12件 ／ `packs/<area>/drink.json` 10〜12件 ／ 写真は**担当kindごとに別ファイル** `packs/<area>/photos_buy.json` または `photos_drink.json`（ship_area.py が photos.json へ統合する。photos.json は直接触らない）
- 色は大手町と同じ: buy = accent/ac `2F6FDB`, ac2 `8DB4F0`, ac_text `1F4FA8`, toptag Buy ／ drink = `F4B223`,`F5B454`,`A86A00`, toptag Drink
- トップレベルのキー（title, desc, kind, accent, ac, ac2, ac_text, toptag, vt=縦書き地名の漢字, hero=[[id,写真index]x3], stations=[[NAME,lat,lng]...3〜4駅], mapcfg={jr:[[lat,lng]x3以上 実在路線の概形],landmarks:[]}, g1/g2={name,note,lg}, hb, know[], credit, places[]）は otemachi/*.json と同じにする。g1/g2 は駅周辺/少し歩く等、エリアの実情で2グループに分ける。ピンは地図に収まるよう stations と places の緯度経度の範囲を大きく広げすぎない。
- places[] の各項目: id, en(大文字), short, jp, genre, tile, group, area, note(英語2〜3文・実在の特徴だけ), hours=[{d:[曜日0=日..6=土],o,c}], txt(英語の営業時間表記), closed(定休), pay, src(公式URL優先＋必要ならTabelog), addr(日本語住所), walk(最寄駅から徒歩分), sta, lat, lng, groupNote:"" 。build.py が addr/jp/src 必須をassertする。
- BUY = 買い物スポット（百貨店・商業施設・専門店・書店・雑貨・和雑貨・ドラッグストア・土産・老舗など、外国人旅行者が実際に買い物するところ。ゲストが見せられる日本語名つき）。DRINK = カフェ・喫茶店・バー・日本茶・ホテルラウンジ・酒屋の立ち飲み等。EAT ページ(~/where-to-eat/<area>/index.html)に載っている食事の店は DRINK/BUY にはダブらせない（カフェ系は別物として可）。エリアらしさ優先、チェーンは目玉でない限り1〜2件まで。

## 品質ルール（破ったら作り直し）
1. **営業中を一次情報で確認**: 公式サイト／公式SNS／施設の営業案内で、2026-12 時点で営業していること・営業時間・定休を確認する。Tabelogは公式が見つからない時の補助（srcに明記）。閉店・移転・休業中・確認できないものは入れない。確認できた日付を know[] の末尾に「checked on 2026-12-0X」で書く。
2. **写真はその店・その場所そのものの実写**: 
   - DRINK: Tabelog `<店URL>/dtlphotolst/<n>/smp2/`（n=3内観,7ドリンク,4外観。curl に `-A "Mozilla/5.0 ..."` で取れる）から、順に Inside / Drink / Outside。URLは `640x640_rect_` に直した画像URL。photos.json は `{id:[[url,"Inside"],[url,"Drink"],[url,"Outside"]]}`。
   - BUY: 公式サイトの店舗/施設写真、Wikimedia Commons でその施設を名指しした写真（upload.wikimedia.org の直リンク、ライセンスと作者を credit に書く）、Tabelogは使わない。ラベルは Outside / Inside。最低でも1枚。2枚以上あるとカルーセルになる。
   - **全て自分で目視**: 画像をダウンロードして Read で見る（コンタクトシート可）。別の店・別の建物・人の顔が大きい・価格入り販促画像・ぼやけ・ストック画像は不採用。サムネが「何の店か」一目で分かること。haiku等に選ばせない。
   - 画像URLは公開後も有効な直リンク（ホットリンク可のもの）。404/403にならないか curl -I で確認。
3. 日本語名(jp)・住所(addr)は一次情報の表記どおり。地図で見つからない店は入れない。でっちあげ禁止（根拠のない「〜で有名」も書かない）。
4. 英語の note は断定を避け確認できた事実だけ。AI臭い定型句（"a must-visit", "hidden gem", "vibrant"）禁止。

## 検証（完了条件）
- `python3 engine/ship_area.py <area> "<地名>"` が通る（assertなし）。
- ~/where-to-eat/<area>/{buy,drink}/index.html をローカルで wkcheck:  `/Library/Frameworks/Python.framework/Versions/3.11/bin/python3 ~/bin/wkcheck.py file:///Users/yuki/where-to-eat/<area>/buy/index.html /tmp/<area>-buy.png --full`  → ERRORS: 0、画像が全て表示（naturalWidth>0）。代表カードを2〜3枚スクショで見て、写真が店と一致しているか最終確認。
- 報告に含める: 各ページの店舗一覧（id・名前・確認した一次情報URL・写真枚数）、入れられなかった候補とその理由、残課題。報告は短く。

## 運用の注意（2026-12-04 1回目が全滅した反省）
- **Bashで `sleep` を単独で打たない**（ハーネスに拒否されてエージェントごと止まる）。待ちが要るなら python スクリプト内の time.sleep で。Commons API 等のレート制限は、クエリ数を絞って回避する。
- **こまめに保存**: 店が3件決まるごとに packs/<area>/<kind>.json と photos_<kind>.json へ書き出す（途中で止まっても残る）。作業用ファイルは /tmp ではなくリポジトリ内 `work/<area>/`（.gitignore済み）に。
- 担当は**1エリア×1kindのみ**（buy か drink）。もう一方は別エージェントが並行して作る。上限の目安は60分。10件に届かなくても確認済みの分で一度 ship まで通し、足りない件数は報告に書く。
- ship_area.py は引数 `buy` か `drink` を付けて自分のkindだけ実行する: `python3 engine/ship_area.py <area> "<地名>" buy`（相手kindのjsonが無くてもよい）。
