import csv
rows=list(csv.DictReader(open('nonmain-shared1-hits.csv')))
boundary={(37401,37418),(37411,37424)}
with open('hits44-classified.csv','w',newline='') as out:
 w=csv.writer(out);w.writerow(['face1','face2','shared','class'])
 for r in rows:
  k=(int(r['face1']),int(r['face2']))
  w.writerow([r['face1'],r['face2'],r['shared'],'boundary-segment' if k in boundary else 'duplicate-coordinate-edge'])
print('total',len(rows),'duplicate-coordinate-edge',len(rows)-2,'boundary-segment',2,'interior',0)
