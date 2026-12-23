import csv,collections
rows=list(csv.DictReader(open('zero-area-causes.csv')))
def comp(v):
 v=int(v)
 for n,a,b in [('handL',11205,12788),('handR',12789,14372),('legL',14373,14564),('legR',14565,14756),('footL',14757,16340),('footR',16341,17924),('face',17925,99999)]:
  if a<=v<=b:return n
 return 'main'
print(collections.Counter(comp(r['v1']) for r in rows))
print('total',len(rows),'intent unconfirmed')
