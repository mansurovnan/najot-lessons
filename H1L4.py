# # a = int(input("son kiritng:"))
# # if a > 0 and a % 2==0:
# #     print("TOg'ri son kiritdingiz")
# # else:
# #     print("son mos emas")



# # a = int(input("a ni kiriting"))
# # b = int(input("b ni kiriting"))
# # if a > 0 and b>0:
# #     print(a + b)
# # else:
# #     print("son mos emas")

# # a = int(input("put number between 10 and 100"))
# # if 10< a <100:
# #     print("oraliqda")
# # else:
# #     print("son mos emas")


# # a = int(input("enter number please"))
# # if a % 2 ==0 and a % 7 ==0:
# #      print("bolinadi")
# # else:
# #     print("son mos emas")

# # a = int(input("a ni kiriting"))
# # b = int(input("b ni kiriting"))
# # if a < b and b %2 ==0:
# #     print("shart bajarildi")
# # else:
# #     print("shart bajarilmadi")

# # a = int(input("a ni kiriting"))
# # b = int(input("b ni kiriting"))
# # c = int(input("bni kiriting"))

# # print(f"shu 3ta sondan eng katta son {max(a,b,c)}")


# # a = int(input("a ni kiriting"))
# # if 100 <a<1000:
# #     print("son 3xonali")
# # else:
# #     print("son 3 xonali emas")


# a = int(input("a ni kiriting"))
# if a >= 1000:
#     bonus = a * 10 /100
# elif 500<a<1000:
#     bonus = a * 5 /100
# else:
#     bonus = 0

# umumiy = bonus + a
# print(f"umumiy pul: {umumiy}")


# a = int(input("a ni kiriting"))
# b = int(input("b ni kiriting"))
# c = int(input("bni kiriting"))

# count = 0
# count += (a % 2 == 0)
# count += (b % 2 == 0)
# count += (c % 2 == 0)
# print(f"juft sonlar: {count}")

# a = int(input("a ni kiriting"))
# b = int(input("b ni kiriting"))
# c = int(input("bni kiriting"))
# if a < b< a:
#     print(f"eng kichik son {a}")
# elif b<a<c:
#     print(f"eng kichik son {b}")
# elif c<a<b:
#     print(f"eng kichik son: {c}")

#####13####
a = int(input("a ni kiriting"))
if a > 0 and a %2==0:
    print("A")
elif a > 0 and a %2!=0:
    print("B")
elif a<0:
    print("manfiy")

#####14####
age = int(input("inter your age please"))
salary = int(input("inter your salary please"))
if age> 18 and salary>2000:
    print("u can get credit")
else: 
    print("u can't get credit sorry")
#####15####

a = int(input("a ni kiriting"))
b = int(input("b ni kiriting"))
c = int(input("bni kiriting"))

if a<b<c:
    print("o'sish tartibi")
elif c<b<a:
    print("kamayish tartibi")
else:
    print("aralash")