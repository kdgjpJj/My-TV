import datetime as dt, json, pathlib, urllib.request, urllib.parse, xml.etree.ElementTree as ET, gzip, re
ROOT=pathlib.Path(__file__).resolve().parents[1]
JST=dt.timezone(dt.timedelta(hours=9))
def xmltime(s):
    return dt.datetime.strptime(s.strip(),'%Y%m%d%H%M%S %z').astimezone(JST)
def xml_events(raw,s):
    root=ET.fromstring(raw); channels={x.get('id'):x.findtext('display-name') for x in root.findall('channel')}; out=[]
    for p in root.findall('programme'):
        try: a=xmltime(p.get('start')); b=xmltime(p.get('stop')) if p.get('stop') else None
        except (ValueError,AttributeError): continue
        out.append(dict(date=a.strftime('%Y-%m-%d'),time=a.strftime('%H:%M'),end=b.strftime('%H:%M') if b else '',title=p.findtext('title') or '',channel=channels.get(p.get('channel')) or p.get('channel') or '',kind=s.get('kind','地上波'),region=s.get('region','未確認'),cast=[x.text for x in p.findall('credits/*') if x.text],description=p.findtext('desc') or '',url=p.findtext('url') or s.get('page','')))
    return out
def valid(e):
    try:
        dt.date.fromisoformat(e['date'])
        return isinstance(e['title'],str) and bool(e['title'].strip()) and isinstance(e['cast'],list) and all(isinstance(x,str) for x in e['cast']) and all(not e.get(k) or re.fullmatch(r'([01]\d|2[0-3]):[0-5]\d',e[k]) for k in ('time','end'))
    except (KeyError,TypeError,ValueError): return False
def main():
    path=ROOT/'data/programs.json'; old=json.loads(path.read_text()); sources=json.loads((ROOT/'data/sources.json').read_text())['sources']
    if not sources:
        if old.get('events') or old.get('updatedAt'): path.write_text(json.dumps({'updatedAt':None,'events':[],'errors':[]},ensure_ascii=False))
        print('No authorized feeds configured.');return
    now=dt.datetime.now(JST); start=(now.date()-dt.timedelta(days=7)).isoformat(); stop=(now.date()+dt.timedelta(days=60)).isoformat(); out=[]; errors=[]
    for s in sources:
        name=s.get('name','未設定')
        try:
            if s.get('authorized') is not True or urllib.parse.urlparse(s['url']).scheme!='https': raise ValueError('authorization or HTTPS missing')
            with urllib.request.urlopen(urllib.request.Request(s['url'],headers={'User-Agent':'MyTV/1.0'}),timeout=35) as r:
                if urllib.parse.urlparse(r.geturl()).scheme!='https': raise ValueError('HTTPS required')
                raw=r.read(16000001)
            if len(raw)>16000000: raise ValueError('large feed')
            if raw[:2]==b'\x1f\x8b': raw=gzip.decompress(raw)
            if len(raw)>32000000: raise ValueError('large feed')
            if s['format']=='xmltv': entries=xml_events(raw,s)
            elif s['format']=='json':
                obj=json.loads(raw); entries=obj if isinstance(obj,list) else obj['events']
            else: raise ValueError('unknown format')
            if not isinstance(entries,list) or not all(valid(e) for e in entries): raise ValueError('invalid events')
            out.extend({**e,'source':name,'region':e.get('region') or s.get('region','未確認')} for e in entries if start<=e['date']<=stop)
        except Exception as ex:
            errors.append(name); print(name,type(ex).__name__)
            if s.get('authorized') is True: out.extend(e for e in old.get('events',[]) if valid(e) and e.get('source')==name and start<=e['date']<=stop)
    unique={(e['date'],e.get('time',''),e['title'],e.get('channel','')):e for e in out}
    path.write_text(json.dumps(dict(updatedAt=now.isoformat(timespec='seconds'),events=sorted(unique.values(),key=lambda e:(e['date'],e.get('time','99:99'))),errors=errors),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
if __name__=='__main__': main()
