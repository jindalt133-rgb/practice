# def bubble_sort_algo(duration):
#     n= len(duration)
#     for i in range(n):
#         swapped =False
#         for j in range(0, n-i-1):
#             if duration[j]>duration[j+1]:
#                 duration[j], duration[j+1] = duration[j+1], duration[j]
#                 swapped =True
#         if not swapped:
#             break
#     return duration

# print(bubble_sort_algo([3.2,1.1,4.5,0.9,2.7]))


ids =["TC-101","TC-205","TC-101","TC-309","TC-205","TC-410","TC-101"]
l2=[]
for id in ids:
    if ids.count(id)==2:
        l2.append(id)

print(l2)
