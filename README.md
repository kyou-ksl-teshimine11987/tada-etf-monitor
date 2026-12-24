Ver.3.6
更新前にVer.3.5の個別・一括バックアップ（旧ニュース含む）を保存。ZIPの3ファイルをGitHubルートに上書き、Commit changes、ActionsのUpdate market and publish ETF MonitorをRun workflow、緑確認後再読み込み。既存のPython/YAML/Secretsは変更不要。
ニュース機能削除（旧記録は端末内に残す）。銘柄別価格・板確認、同値更新の不要な解除を減らす、日時自動入力、Yahooリンク、失敗項目再取得、Frankfurter無料日次参考為替を追加。実勢為替・ETF価格は手動、SOXはCSV維持。APIキー不要。無料日次参考値は実勢確認を代替しない。構文検査済み、実機・外部API通信未試験。