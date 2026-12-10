#value above 2000 print key in uppercase

dic={'bike':500,'bus':5000,'car':2000,'jeep':2500,'cycle':100,'mini_van':1000}
lst=[i.upper() for i in dic if dic[i]>2000]
print(lst)