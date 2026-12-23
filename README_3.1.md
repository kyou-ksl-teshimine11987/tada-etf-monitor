# ETF Monitor 3.1 通知先行更新
既存3.0の画面・資産保存は変更しない。scripts/notify_market.py と .github/workflows/update_market.yml を上書き、.github/workflows/notify_test.yml を新規作成。NTFY_TOPICは変更不要。ActionsのETF Monitor ntfy testを手動実行して確認。定期通知は従来5回、push時のみ抑制。観測日と日本語、通知タップでアプリを開く設定。定期実行間の完全な重複排除は未実装。実通信未試験。画面は3.0のまま。
