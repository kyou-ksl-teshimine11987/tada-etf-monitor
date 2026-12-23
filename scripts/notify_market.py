import json, os, re, urllib.request, math
from datetime import datetime, timezone
from pathlib import Path

def report(data, now):
    lines=[]
    for name in ('NASDAQ100','DEXJPUS','DGS10','VIXCLS'):
        m=data.get('series',{}).get(name,{})
        if m.get('status')!='ok':
            lines.append(name+' : data unavailable'); continue
        try:
            age=(now.date()-datetime.strptime(m['date'],'%Y-%m-%d').date()).days
            value=float(m['value']); change=float(m['change'])
            if not math.isfinite(value) or not math.isfinite(change) or age<0 or age>5: raise ValueError()
            # Avoid redistributing licensed market values via third-party notifications.
            if name=='NASDAQ100' and age<=1 and change<=-3: lines.append('NASDAQ100: decline alert; check official close')
            elif name=='NASDAQ100' and age<=1 and value>=27250: lines.append('NASDAQ100: reference threshold reached; verify official close')
            else: lines.append(name+(' : reference data available' if age<=1 else ' : delayed reference data'))
        except (ValueError,KeyError,TypeError): lines.append(name+' : invalid or stale data')
    return 'Market check (daily reference, not live)\n'+'\n'.join(lines)+'\nCheck SOX, ETF and FX manually. No order instruction.'

def main():
    data=json.loads(Path('market.json').read_text())
    msg=report(data,datetime.now(timezone.utc))
    summary=os.getenv('GITHUB_STEP_SUMMARY')
    if summary:
        with open(summary,'a') as f: f.write('## ETF Monitor 3.0\n\n'+msg+'\n')
    topic=os.getenv('NTFY_TOPIC','')
    if not topic: print('Optional notifications disabled'); return
    if not re.fullmatch(r'[A-Za-z0-9_-]{24,64}',topic): raise ValueError('Invalid secret topic format')
    req=urllib.request.Request('https://ntfy.sh/'+topic,data=msg.encode(),headers={'Title':'ETF Monitor market check','Content-Type':'text/plain; charset=utf-8'},method='POST')
    try:
        with urllib.request.urlopen(req,timeout=20) as res: print('Notification accepted:',res.status)
    except Exception: raise RuntimeError('Notification delivery failed; check service and secret') from None
if __name__=='__main__': main()
