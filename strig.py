# names= "Harry , shubham"
# print(names[0:5])
# name="harry"
# print(name[-4:-2])
# print(name.upper())
# print(name.lower( ))
# print(names.replace("Harry", "tisha"))
# print(names.split(" "))
# blogHeading="introduction to js"
# print(blogHeading.title())



s= "Hello World"
split_words= s.split(" ")
print(split_words)
lst=[]
for word in split_words:
    s1=word[::-1]
    lst.append(s1)
print(" ".join(lst))
