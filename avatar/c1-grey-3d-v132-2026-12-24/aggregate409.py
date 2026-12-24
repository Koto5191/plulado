import csv,collections
rows=list(csv.DictReader(open('hits409-detail.csv')))
print('aggregate pairs',len(set((r['face1'],r['face2']) for r in rows)),'records',len(rows))
