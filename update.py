import os,json,datetime,urllib.request,urllib.parse,time,pathlib
p=pathlib.Path('data.json'); db=json.loads(p.read_text()) if p.exists() else {}; today=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).date(); cfg={'539':('Daily539Result','daily539Res',39,5),'649':('Lotto649Result','lotto649Res',49,6),'638':('SuperLotto638Result','superLotto638Res',38,6)}
for g,(endpoint,key,n,k) in cfg.items():
    old={r['id']:r for r in db.get(g,[])}; months=int(os.getenv("BACKFILL_MONTHS","0")) or (2 if old else 12)
    for offset in range(months):
        y,m=divmod(today.year*12+today.month-1-offset,12); month=f'{y}-{m+1:02d}'
        for page in range(1,11):
            url='https://api.taiwanlottery.com/TLCAPIWeB/Lottery/'+endpoint+'?'+urllib.parse.urlencode({'period':'','month':month,'pageNum':page,'pageSize':50})
            req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0','Accept':'application/json','Referer':'https://www.taiwanlottery.com/'})
            with urllib.request.urlopen(req,timeout=30) as res: payload=json.load(res)
            rows=payload['content'][key]
            for row in rows:
                ident=str(row['period']); date=str(row['lotteryDate'])[:10]; raw=list(map(int,row['drawNumberSize'])); nums=raw[:k]; extra=raw[k] if len(raw)>k else row.get('specialNumber'); extra=int(extra) if extra is not None and g!='539' else None
                if len(ident)!=9 or not ident.isdigit() or len(nums)!=k or len(set(nums))!=k or not all(1<=x<=n for x in nums) or (g!='539' and (extra is None or not 1<=extra<=(8 if g=='638' else 49) or (g=='649' and extra in nums))): raise ValueError('Unexpected draw schema')
                datetime.date.fromisoformat(date);old[ident]={'id':ident,'date':date,'nums':nums,'extra':extra}
            if len(rows)<50:break
            time.sleep(.4)
    if not old:raise ValueError('No records for '+g)
    db[g]=sorted(old.values(),key=lambda r:r['id'])
db['_meta']={'updated_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source':'Taiwan Lottery API'}
tmp=p.with_suffix('.tmp');tmp.write_text(json.dumps(db,ensure_ascii=False),encoding='utf-8');tmp.replace(p)
