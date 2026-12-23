import json, os, re, urllib.request, math, sys
from datetime import datetime, timezone
from pathlib import Path
APP='https://kyou-ksl-teshimine11987.github.io/tada-etf-monitor/'
NAMES={'NASDAQ100':'NASDAQ100','DEXJPUS':'ドル円','DGS10':'米10年金利','VIXCLS':'VIX'}
def report(data,now):
    lines=[]; urgent=False
    for key,name in NAMES.items():
        m=data.get('series',{}).get(key,{})
        try:
            if m.get('status')!='ok': raise ValueError()
            date=datetime.strptime(m['date'],'%Y-%m-%d').date(); age=(now.date()-date).days
            value=float(m['value']); change=float(m['change'])
            if not math.isfinite(value) or not math.isfinite(change) or not 0<=age<=5: raise ValueError()
            status='日次参考値取得済み' if age<=1 else '遅延・公式値要確認'
            if key=='NASDAQ100' and age<=1:
                if change<=-3: status='下落警戒・公式終値要確認'; urgent=True
                elif value>=27250: status='参考指数条件到達・公式終値要確認'
            lines.append(f'{name}：{status}（観測日 {date}）')
        except (ValueError,KeyError,TypeError):
            lines.append(name+'：取得失敗または鮮度不足'); urgent=True
    return ('重要警戒' if urgent else '定期市場確認'), '\n'.join(lines)+'\nSOX・ETF・実勢為替は手動確認。日次参考値、発注指示ではありません。',urgent

def main():
    test='--test' in sys.argv
    if test: title,msg,urgent='通知テスト','ntfy通知の接続試験です。売買条件ではありません。',False
    else: title,msg,urgent=report(json.loads(Path('market.json').read_text()),datetime.now(timezone.utc))
    summary=os.getenv('GITHUB_STEP_SUMMARY')
    if summary:
        with open(summary,'a',encoding='utf-8') as f: f.write('## ETF Monitor 3.1\n\n'+title+'\n'+msg+'\n')
    topic=os.getenv('NTFY_TOPIC','')
    if not topic:
        if test: raise RuntimeError('NTFY_TOPIC is not configured')
        print('Optional notifications disabled'); return
    if not re.fullmatch(r'[A-Za-z0-9_-]{24,64}',topic): raise ValueError('Invalid secret topic format')
    payload=json.dumps({'topic':topic,'title':'ETF Monitor '+title,'message':msg,'click':APP,'priority':4 if urgent else 3},ensure_ascii=False).encode()
    req=urllib.request.Request('https://ntfy.sh/',data=payload,headers={'Content-Type':'application/json; charset=utf-8'},method='POST')
    try:
        with urllib.request.urlopen(req,timeout=20) as res: print('Notification accepted:',res.status)
    except Exception: raise RuntimeError('Notification delivery failed; check service and secret') from None
if __name__=='__main__': main()
