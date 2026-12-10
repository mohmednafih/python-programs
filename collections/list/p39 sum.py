#print sum of all salaries

lst=[[101,'amal','k',30,'bigdata',1000],
   [102,'arjun','p',29,'python',750],
   [103,'nafi','t',20,'data science',1500],
   [104,'safvan','j',36,'py',2500]]

sum=0
for i in lst:
    sum+=i[5]
print(sum)