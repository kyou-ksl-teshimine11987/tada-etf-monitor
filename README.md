# ETF Monitor 2.4.1
更新前にJSONバックアップ。index.html、sw.js、README.md をルートに上書き。scripts/update_market.py と .github/workflows/update_market.yml を同じ場所に上書き。既存のPages設定は維持。ActionsでRun workflow。
SOXはFRED NASDAQSOX。データに著作権があるため公開再配布の許諾を取得するまでは自動公開を無効にしています。許諾確認後のみ Settings > Secrets and variables > Actions > Variables に ALLOW_SOX_PUBLICATION=true を設定すると取得対象に追加。通常はFREDサイトでCSVをダウンロードしてアプリの指数チャート内から端末内取込（公開されません）、または手入力。国内ETFはSBI証券から手入力。J-Quants無料枠は12週間遅延、Stooq無料データは2027年1月終了予定。最新価格確認15分ルールを維持。既存FRED系列についても公開配信権を確認して使用してください。チャートは観測値ベースで5/20/60件、移動平均5/20件。実機・外部ネットワーク未試験。自動発注なし。

### 2.4.1 更新
JSONをバックアップし、今回のindex.html、sw.js、README.mdのみをルートへ上書き。PythonとYAMLは変更不要。Actions実行後に再読み込み。SOXファイル選択の形式制限を撤廃。CSV全文貼り付けも可能。履歴は端末内に保存し再起動時に復元。古い観測値や異常値は従来通り拒否。実機試験は未実施。


### 2.4.2
今回の取込結果と保存履歴を別表示。CSVヘッダー・区切り・UTF-16対応。3ファイルを上書き。実機未試験。
