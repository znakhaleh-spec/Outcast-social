# Where our listings stand in Etsy search (first 100). Run: python3 -I etsy_rank.py  -> adds one day to etsy_rank.json
import json,subprocess,urllib.parse,time,os,datetime,concurrent.futures as cf
H=os.path.dirname(os.path.abspath(__file__));F=H+'/etsy_rank.json'
Q=['compass star hoodie','north star hoodie','globe graphic hoodie','orbit hoodie','skater hoodie back print','misfit hoodie','outcast hoodie','green undervisor hat','green undervisor snapback','star snapback','black flat brim snapback','skater snapback','five panel snapback','baggy gym shorts','pique shorts','unisex baggy shorts','cream gym shorts','heavyweight cotton shorts','baggy basketball shorts','compass star shirt','globe star shirt','outcast shirt','star back print shirt','stay different','stay different shirt','nonconformist shirt','handwritten back print shirt','white baggy sweatpants','oversized sweatpants men','white joggers unisex','globe star sweatshirt','compass star sweatshirt','star back print zip hoodie','compass zip hoodie','globe star long sleeve','star back print long sleeve']
def g(q):
    for _ in range(4):
        r=subprocess.run(['curl','-s','-m','20','https://api.etsy.com/v3/application/listings/active?'+urllib.parse.urlencode(dict(keywords=q,limit=100,sort_on='score'))],capture_output=True,text=True).stdout
        try:
            d=json.loads(r);return q,[d['count'],next((i+1 for i,l in enumerate(d['results']) if l['shop_id']==65071936),None)]
        except Exception: time.sleep(1)
    return q,None
with cf.ThreadPoolExecutor(5) as x: R=dict(x.map(g,Q))
o=json.load(open(F)) if os.path.exists(F) else {};day=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=4))).strftime('%Y-%m-%d');last=o[sorted(o)[-1]] if o else {}
for q in Q: print(q,'| listings, place:',R[q],'| before:',last.get(q))
o[day]=R;json.dump(o,open(F,'w'),indent=1);print('in first 100:',sum(1 for v in R.values() if v and v[1]),'of',len(Q),'| top 20:',sum(1 for v in R.values() if v and v[1] and v[1]<=20))
