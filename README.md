# ETF Monitor 2.2
1. Back up JSON on Xperia.
2. Upload root files to existing main branch. Create scripts/update_market.py and .github/workflows/update_market.yml using GitHub Add file / Create new file if folders cannot be uploaded.
3. Settings > Pages > Source > GitHub Actions (not Deploy from a branch).
4. Actions > Update market and publish ETF Monitor > Run workflow > main > Run workflow.
5. Wait for green status, reload existing URL.
Data: FRED daily observations, not live. SOX and ETF prices manual. No API key or paid service. Scheduled times JST 07:15,08:30,12:15,16:00,21:15; delays possible. Error records block buying; manually verify official data. Public files contain default settings; do not upload personal backups. No push notifications. External network and Android not tested.
