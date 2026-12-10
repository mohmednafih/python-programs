# # lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# # lst1=[i**2 for i in lst if i%2==0]
# # print(lst1)
#
# # lst=[]
# # for i in range(1,1000):
# #     total=0
# #     for j in range(1,i):
# #         if i%j==0:
# #             total+=j
# #     if total==i:
# #         lst.append(i)
# # print(lst)
# # print(f"sum is",sum(lst))
# # print(sum(lst)/len(lst))
# # print(max(lst))
# # print(min(lst))
#
#

# lst=[]
# for i in range(1,10000):
#     length=len(str(i))
#     a=0
#     temp=i
#     while temp>0:
#         digit=temp%10
#         tot=digit**length
#         temp//=10
#         a+=tot
#     if a==i:
#         lst.append(i)
# print(lst)
# print(sum(lst))
# print(sum(lst)/len(lst))
# print(max(lst))
# print(min(lst))
