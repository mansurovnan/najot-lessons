# for i in range(1, 21):
#     print(i)    

###2###
# for i in range(1, 30):
#     if i % 2==0:
#         print(f"toq sonlar: {i}")
###3###

# for i in range(1, 30):
#     if i %2!=0:
#         print(f"toq sonlar: {i}")


# ###4###
# for i in range(1,10):
#     sum = i+    1
#     print(f"yig'indi = {sum}")

# ###5###
# a = int(input("son kiriting"))
# for i in range(1, a+1):
#     print (i)


###6###
# nums = []

# for i in range(1, 100):
#     if i % 3 ==0:
#         nums.append(str(i))
# print(f"faqat 3 ga bo'linadiganlari =", "," .join(nums))

###7###


# a = int(input("son kiriting"))
# total = 0
# for i in range(1, a+1):
#     total += i**2

# print("lvadratlar yig'indisi = ", total)



###8###

# for i in range(1,20):
#     if i %2==0:
#         print(f"{i} =  juft son")
#     elif i %2!=0:
#         print(f"{i} = toq son")    



###9###
#

# a = int(input("son kiriting"))
# total = 1
# for i in range(1, a+1):
#     total *= i 

# print(f"barcha sonlar ko'paytmasi = {total}")


###10###
# nums = []
# for i in range(1,100):

#     if i %3==0 and i %5==0:
#         nums.append(str(i))
# print(f"faqat 3 ga va 5ga bo'linadiganlari =", "," .join(nums))

###11###
a = input("so'z kiriting")
for i in a:
    print(i)


###12###

a = input("istalgan so'zizni kiriting:")
count  = 0

for i in a:
    if i.isalpha():
       count += 1
print(f"siz kiritgan so'zda {count} ta harf  bor")


###13###

word = input("please inter new word")
count = 0
vowels = 'aiueo'
for letter in word.lower():
    if letter in vowels:
        count+=1
print(f"there are {count} of vovels")



###14###


word = input("enter a word:")
for i in word:
    if i.isupper():
     print(i)


###15###

word = input("enter a word please")
print(word[::-1])
   

###16###
text = input("Matn kiriting: ")

count = 0

for i in text:
    if i == " ":
        count += 1

print("Bo'sh joylar soni =", count)





###17###
text = input("Matn kiriting: ")
print(sum(i.isdigit() for i in text))


text = input("text kiting:")
count = 0
for i in text:
    if i.isdigit():
        count+=1
print(count)
        
###18###

text = input("text kiting:")
count = 0
for i in text:
    if i.isupper():
        count+=1
print(count)

###19###

text = input("Matn kiriting: ")

vowels = "aeiou"

for i in text.lower():
    if i in vowels:
        print(i)
##20###
text = input("Matn kiriting: ")

vowels = "AUIOE"

for i in text:
    if i in vowels:
        print(i)

