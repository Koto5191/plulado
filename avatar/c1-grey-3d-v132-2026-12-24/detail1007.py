import csv
rows=[r for r in csv.DictReader(open('pairs2343.csv')) if r['class']=='zero']
print('detail1007',len(rows))
