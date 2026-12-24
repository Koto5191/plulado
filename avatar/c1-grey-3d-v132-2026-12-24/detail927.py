import csv
rows=[r for r in csv.DictReader(open('pairs2343.csv')) if r['class']=='coord1']
print('detail927',len(rows))
