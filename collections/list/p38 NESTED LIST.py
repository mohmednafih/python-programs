# #NESTED LIST--(create another list in a main list)

#1-Create another list in a list

# lst=[[101,'amal','k',30,'bigdata',1000],
#      [102,'arjun','p',2,'python',2000],
#      [103,'nafi','t',20,'data science',1000],
#      [104,'shiyas','m',24,'deeplearning',2000],
#      [105,'rinshad','p',30,'ai engineer',500]]
# for i in lst:
#  print(i)



#2-print only Age above 25

# lst=[[101,'amal','k',30,'bigdata',1000],
#      [102,'arjun','p',2,'python',2000],
#      [103,'nafi','t',20,'data science',1000],
#      [104,'shiyas','m',24,'deeplearning',2000],
#      [105,'rinshad','p',30,'ai engineer',500]]
# for i in lst:
#      if i[3] > 25:
#          print(i)



#3-print age above 25====> fname,lname,age,prof

# lst=[[101,'amal','k',30,'bigdata',1000],
#      [102,'arjun','p',25,'python',2000],
#      [103,'nafi','t',20,'data science',1000],
#      [104,'shiyas','m',24,'deeplearning',2000],
#      [105,'rinshad','p',30,'ai engineer',500]]
# for i in lst:
#     if i[3]>=25:
#         print(i[1:5])




#4.print age above 30====> fname,lname,age,prof

# lst=[[101,'amal','k',41,'bigdata',1000],
#     [102,'arjun','p',29,'python',2000],
#     [103,'nafi','t',20,'data science',1000],
#     [104,'shiyas','m',33,'deeplearning',2000],
#     [105,'rinshad','p',35,'ai engineer',500]]
# for i in lst:
#     if i[3]>30:
#         print(i[1:4])



#5-print bigdata prof====>fnam,lname,age

# lst=[[101,'amal','k',30,'bigdata',1000],
#     [102,'arjun','p',25,'python',2000],
#     [103,'nafi','t',20,'data science',1000],
#     [104,'shiyas','m',24,'bigdata',2000],
#     [105,'rinshad','p',30,'ai engineer',500]]
# for i in lst:
#     if i[4]=='bigdata':
#         print(i[1:4])




#6-print the salary less than 1000====>fname,lname,age

lst=[[101,'amal','k',30,'bigdata',1000],
    [102,'arjun','p',25,'python',999],
    [103,'nafi','t',20,'data science',700],
    [104,'shiyas','m',24,'bigdata',2000],
    [105,'rinshad','p',30,'ai engineer',500]]
for i in lst:
    if i[5]<1000:
        print(i[1:4])







