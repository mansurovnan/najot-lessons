# a = int(input("number please"))
# result = "juft" if a % 2 == 0 else "toq" if a%2!=0 else 0
# print(result)

# #2-misol
# a = int(input("number please"))
# result = "musbat" if a >0 else "manfiy" if a<0 else 0
# print(result)

#3-misol
# a = int(input("age please"))
# result = "voyaga yetgan" if a >18 else "voyaga yetmagan" 
# print(result)

#4-misol
# a = int(input("a please"))
# b = int(input("b please"))

# result = f"{a} katta" if a>b else f"{b} katta"
# print(result)

#5-misol

# username = input("username please")
# result = "xush kelibsiz" if username == "admin" else "ruxsat yo'q" 
# print(result)

#6-misol
# a = int(input("a please"))
# b = int(input("b please"))
# c = int(input("c please"))
# result = f"{a} katta" if a>b>c else f"{b} katta" if b>a>c else f"{c} katta"
# print(result)

#7-misol
# a = int(input("a please: "))
# result = "passed" if a>60 or a==60 else "failed" 
# print(result)
#8-misol

# a = int(input("a please: "))
# result = a-a*0.10 if a>100000  else a
# print(result)

#9-misol
# a = int(input("a please: "))
# result = "kabisa yili" if a%4==0  else "kabisa yili emas"
# print(result)

#10-misol
# a = input("a please: ")
# result = "strong" if len(a)>8  else "weak"
# print(result)

#11-misol

# b = int(input("b please:"))
# c = int(input("c please:"))
# min_num = c if c<b else b
# max_num = c if c>b else b
# print(min_num)
# print(max_num)

#12-misol
# a = int(input("a please: "))
# result = "A" if a>=90  else\
#     "B" if a>= 80 else\
#     "c" if a>=70 else\
#     "d" if a>=60 else "f"
# print(result)
#13-misol


# a = int(input("number please"))
# result = "musbat" if a >0 else "manfiy" if a<0 else 0
# print(result)

#14-misol
# b = int(input("b please:"))
# a = int(input("a please:"))
# max = a if a>b else b
# result = f"kattasi {max}" if a%2==0 and b%2==0 else "juft son topilmadi"
# print(result)

#15-misol
# a = int(input("a please:"))
# result = a-a*0.20 if a>500000  else a-a*0.10 if a>200000  else "chegirma yo'q"
# print(result)

#list comprehension
#1-misol
# num = [i for i in range(1,21) ]
# print(num)
# #2-misol
# num = [i **2 for i in range(1,11) ]
# print(num)
# #3-misol
# num = [i for i in range(1,31) if i%2==0 ]
# print(num)

#4-misol

# list = ["ali", "vali", "hasan"] 
# ism = [i.upper() for i in list]
# print(ism)

#5-misol

# list = [1, 2, 3, 4, 5] 
# ism = [str(i) for i in list]
# print(ism)

#6-misol

# num = [i**2 for i in range(1,31) if i%2==0 ]
# print(num)
#7-misol

# list = [-5, 10, -3, 7, 0, 12] 
# num = [i for i in list if i%2==0 ]
# print(num)
#8-misol

# list = ["Ali", "Muhammad", "Vali", "Abdulloh"] 
# num = [i for i in list if len(i)>4]
# print(num)
#9-misol
# num = [f"{i} juft " if i%2==0 else f"{i} toq" for i in range(1,11) ]
# print(num)
#10-misol

# list = [100000, 250000, 50000, 300000] 
# num = [i-i * 0.10 if i>200000 else i for i in list ]
# print(num)

#11-misol
# for x in range(1,3):
#     for y in range(1,4):
#         print(x,y)
#12-misol
# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]

# n = [x for y in matrix for x in y]
# print(n)
#13-misol

# text = "Assalomu alaykum"
# n = [x for x in text if x.lower() in "auieo"]
# print(n)
#11-misol
n = [(i, x, i*x) for i in range(1,11) for x in range(1,11)]
print(n)
#11-misol
#11-misol
#11-misol
