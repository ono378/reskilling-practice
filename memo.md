関数1 名前: read_schedule  受け取るもの: ファイルパス 返すもの: エンコード後のファイルjson.load 役割:jsonファイルをUTF-8でエンコードする
関数2 名前: filter_by_date 受け取るもの:関数read_scheduleにて変換後のファイルevents,ファイル実行時に指定した日付date_txt 返すもの:schedule.json内のstartの年、月、日の部分の値と実行時に指定した日付が一致するオブジェクトリスト 役割:ファイル実行時に指定した日と一致するstart値のオブジェクトを抽出する
関数3 名前: format_event 受け取るもの:filter_by_date処理後のソートされたオブジェクトリストevent 返すもの: event内のオブジェクトを指定された形で並べた文字列line 役割: filter_by_date処理後に残ったオブジェクトの値を指定したとおりに1列に並べる

## 第3回 午前
1ページ開いたときの往復の数（およそ）: 4145 回
curl -I の1行目: HTTP/2 200
無いページの1行目: HTTP/2 404
API の full_name: ono378/reskilling-practice pushed_at: 2026-12-02T05:13:51Z
