# My TV — iPhone向け個人用番組表

## すぐ試す
`index.html` をブラウザで開くと基本操作ができます。PCで完全に試す場合はフォルダで `python -m http.server 8000` を実行し、http://localhost:8000 を開きます。iPhoneへのインストール・データ更新にはHTTPSでの公開が必要です。

## GitHub Pagesで公開（無料の公開リポジトリ）
1. GitHubで新しい公開リポジトリ（例: my-tv）を作成。My Lifeとは別にしてください。
2. ZIPを展開し、中のファイルとフォルダをすべてリポジトリのルートに配置。`.github/workflows/update.yml` も必要です。ブラウザのアップロードで隠しフォルダが入らない場合は Add file > Create new file から `.github/workflows/update.yml` を作成して内容を貼り付けます。
3. Settings > Pages > Build and deployment > Source を **GitHub Actions** に変更。
4. Actions > Update and publish My TV > Run workflow（main）を実行。初回は Actions 有効化や Pages デプロイ許可が必要な場合があります。
5. Settings > Pages の公開URLをiPhoneのSafariで開き、共有 > ホーム画面に追加。

簡易公開: Actionsを使わず Settings > Pages > Deploy from a branch > main / (root) でも表示できますが、定期更新には上のActions方式を使用してください。

## データについて（重要）
- 2026-12-17に確認した超ときめき♡宣伝部の公式出演予定4件を初期データとして収録。日付が過ぎれば今後の予定には表示されません。地方での放送は未確認のものがあります。公式発表と照合してください。
- エバースは公式プロフィールへのリンクを収録。テレビ出演を自動取得できる無料の許可済みデータ元は未設定です。名前登録だけで民放の出演が網羅されるわけではありません。
- TVerは検索・公式ページへのリンク。配信中かどうかは自動判定しません。配信サービス自体に有料のものもあります。
- NHK公式APIは別途利用登録・規約への適合が必要。データ保存・再配布条件があるため無条件で公開JSONに保存する処理は実装していません。
- お気に入りと手動予定は端末内に保存。別端末との同期はありません。バックアップ/復元ができます。Safariとホーム画面アプリのストレージは別扱いになることがあります。ブラウザデータを削除すると消える可能性があります。
- 地域設定は大分/全国。地域確認済みフィルタはデータに付与された地域ラベルを使用します。実際の受信や配信を保証しません。

## 自動更新（任意・上級者向け）
GitHub Actionsは6時間ごとに `scripts/update.py` を実行し、設定された許可済みフィードを読み込み、`data/programs.json` を更新してPagesへ公開します。開始が遅れる場合があります。初期状態では `data/sources.json` が空なので、外部サイトのスクレイピングも自動取得も行いません。

データ提供者が自動取得・保存・公開再配布を許可しているHTTPSのJSONまたはXMLTVフィードがある場合に限り、`data/sources.json` に追加してください。URLに秘密鍵や個人情報を入れないでください。保存期間や表示条件等も遵守してください。

設定例（実在しない例示URL）:
```json
{"sources":[{"name":"許可済みフィード名","format":"xmltv","url":"https://example.invalid/epg.xml","region":"大分","kind":"地上波","authorized":true}]}
```
JSON形式なら `format` を `json` に変更。データは配列または `{"events":[...]}` を返す必要があります。

番組データ形式（アプリの設定画面で手動読み込みする場合も同じ）：
```json
{"events":[{"date":"2027-01-01","time":"20:00","end":"21:00","title":"番組名","channel":"放送局","kind":"地上波","region":"未確認","cast":["出演者名"],"url":"https://example.invalid/","description":"出演者を含む情報"}]}
```
時刻が未定なら `time` / `end` を省略できます。種別は地上波、BS・CS、ラジオ、配信。日付・時刻は日本時間（24時以降は翌日へ換算）。タイトル・出演者・説明を名前で部分一致検索するため、同名や言及だけの場合もあります。出演は元ページで確認してください。

## 公式参照先
- https://toki-sen.com/vertical_calendar/2026/12?tag=media
- https://toki-sen.com/contents/1137627
- https://toki-sen.com/contents/740481
- https://toki-sen.com/contents/1138799
- https://toki-sen.com/contents/1138798
- https://profile.yoshimoto.co.jp/talent/8988
- https://api-portal.nhk.or.jp/terms

非公式の個人用ツールです。番組映像・公式写真などは収録していません。

## v1.1 (2026-12-17)
- 空前メテオを芸人として追加。既存の端末内登録は保持し、初回のみ追加します。追加後に削除した場合は再起動で復活しません。
- 12月20日 18:30〜22:10のM-1グランプリ2026決勝を追加。大分朝日放送での放送確認済み。
- 既存の公開先を更新する場合は index.html と sw.js を同じリポジトリのルートに上書きしてください。
- 出演情報の自動取得元は引き続き未設定です。
- https://profile.yoshimoto.co.jp/talent/8101
- https://www.tv-asahi.co.jp/pr/sphone/20261220_05169.html
