import csv, io, json, math, urllib.request, urllib.parse, os
from datetime import datetime, timezone, timedelta, date
from pathlib import Path
LIMITS={'NASDAQ100':(15000,50000,5),'DEXJPUS':(100,200,2),'DGS10':(0,10,0.2),'VIXCLS':(5,100,20),'NASDAQSOX':(3000,20000,8)}
def parse(text, series, today):
    reader=csv.DictReader(io.StringIO(text.lstrip('\ufeff')))
    if not reader.fieldnames or series not in reader.fieldnames: raise ValueError('Unexpected series header')
    key=reader.fieldnames[0]
    if key not in ('DATE','observation_date'): raise ValueError('Unexpected date header')
    rows={}
    for row in reader:
        try:
            d=date.fromisoformat(row[key]); v=float(row[series])
            if math.isfinite(v): rows[d]=v
        except (ValueError,TypeError,KeyError): continue
    if len(rows)<2: raise ValueError('Not enough valid observations')
    (pd,pv),(d,v)=sorted(rows.items())[-2:]
    lo,hi,max_change=LIMITS[series]
    if not(lo<=v<=hi and lo<=pv<=hi): raise ValueError(f'Out of range: {v} on {d}; previous {pv}')
    if not 0<=(today-d).days<=5: raise ValueError(f'Stale or future observation: {d}')
    change=v-pv if series=='DGS10' else (v/pv-1)*100
    if abs(change)>max_change: raise ValueError(f'Large move: {change:.2f} on {d}')
    return dict(status='ok',series=series,date=str(d),value=v,previous_date=str(pd),previous_value=pv,change=change,source='FRED',history=[dict(date=str(d0),value=v0) for d0,v0 in sorted(rows.items())[-80:]])
def main():
    now=datetime.now(timezone.utc); today=now.date(); result={}
    sox_enabled=os.getenv("ALLOW_SOX_PUBLICATION", "").lower()=="true"
    for series in LIMITS:
        if series=="NASDAQSOX" and not sox_enabled: continue
        try:
            url='https://fred.stlouisfed.org/graph/fredgraph.csv?'+urllib.parse.urlencode({'id':series,'cosd':str(today-timedelta(days=140))})
            req=urllib.request.Request(url,headers={'User-Agent':'ETFMonitor/2.4','Accept':'text/csv'})
            with urllib.request.urlopen(req,timeout=25) as response: text=response.read(1000000).decode('utf-8-sig')
            result[series]=parse(text,series,today)
        except Exception as ex: result[series]=dict(status='error',series=series,error=str(ex)[:250])
        print(series,result[series]['status'])
    Path('market.json').write_text(json.dumps(dict(generated_at=now.isoformat(),series=result,sox_enabled=sox_enabled),ensure_ascii=False,indent=2),encoding='utf-8')
if __name__=='__main__': main()
