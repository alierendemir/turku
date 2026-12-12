# Yeni yöre kategorileri (Bingöl, Erzurum, Kars, Kahramanmaraş, Adıyaman) -> ws/lists4.json, ws/pages4.json
exec(open('wsget.py').read().split("if __name__")[0])
import time,json,re
ADAY=['Bingöl türküleri','Bingöl Türküleri','Erzurum türküleri','Erzurum Türküleri','Kars türküleri','Kars Türküleri','Kahramanmaraş türküleri','Kahramanmaraş Türküleri','Maraş türküleri','Adıyaman türküleri','Adıyaman Türküleri']
def iste(**p):
    for k in range(10):
        d=api(**p)
        if d: return d
        time.sleep(30)
l={}
for c in ADAY:
    d=iste(action='query',list='categorymembers',cmtitle='Kategori:'+c,cmlimit=500)
    l[c]=[x['title'] for x in d['query']['categorymembers']] if d else []
    print(c,len(l[c]),flush=True); time.sleep(3)
json.dump(l,open('ws/lists4.json','w'),ensure_ascii=False,indent=0)
eski=json.load(open('ws/pages.json')); eski.update(json.load(open('ws/pages3.json')))
hedef=sorted(set(t for v in l.values() for t in v if ':' not in t and t not in eski))
pages={}
for i in range(0,len(hedef),50):
    d=iste(action='query',prop='revisions|categories',rvprop='content|ids',rvslots='main',cllimit='max',titles='|'.join(hedef[i:i+50]),redirects=1)
    for p in d['query']['pages'].values():
        if 'revisions' in p:
            pages[p['title']]={'wt':p['revisions'][0]['slots']['main']['*'],'revid':p['revisions'][0]['revid'],'cats':[c['title'] for c in p.get('categories',[])]}
    print(i,len(pages),flush=True); time.sleep(5)
json.dump(pages,open('ws/pages4.json','w'),ensure_ascii=False,indent=1)
sayfa=set()
for t,p in pages.items():
    for m in re.finditer(r'<pages\s+index="([^"]+)"\s+from=(\d+)\s+to=(\d+)',p['wt']):
        for n in range(int(m.group(2)),int(m.group(3))+1): sayfa.add('Sayfa:%s/%d'%(m.group(1),n))
eskiS=json.load(open('ws/sayfalar.json'))
sayfa=sorted(s for s in sayfa if s not in eskiS)
for i in range(0,len(sayfa),50):
    d=iste(action='query',prop='revisions',rvprop='content',rvslots='main',titles='|'.join(sayfa[i:i+50]))
    for p in d['query']['pages'].values():
        if 'revisions' in p: eskiS[p['title']]={'wt':p['revisions'][0]['slots']['main']['*']}
    time.sleep(5)
json.dump(eskiS,open('ws/sayfalar.json','w'),ensure_ascii=False,indent=1)
print('BITTI',len(pages),'aktarılan sayfa',len(sayfa))
