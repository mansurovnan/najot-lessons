# numbers = []
# for i in range(5):
#     num = int(input("number please"))
#     numbers.append(num)

# print(numbers)

# 2. Berilgan ro‘yxatga foydalanuvchi kiritgan bitta elementni oxiriga qo‘shing va ro‘yxatni ekranga chiqaring.

# numbers = [2,3,4,5,6,7]

# num = int(input("number please"))
# numbers.append(num)

# print(numbers)


# 2) LISTGA ELEMENT QO‘SHISH (ma’lum joyiga)
# 1. Berilgan ro‘yxatning 2-indexiga yangi element joylashtiring.

# numbers = [2,3,4,5,6,7]

# num = int(input("number please"))
# numbers.insert(2, num)

# print(numbers)

# 2. Foydalanuvchi kiritgan indeks va qiymat asosida ro‘yxatga yangi element qo‘shing.
# numbers = [2,3,4,5,6,7]
# num = int(input("number please"))
# index = int(input("enter index please"))
# numbers.insert(index, num)

# print(numbers)

# 3) OXIRGI ELEMENTNI O‘CHIRISH
# 1. Berilgan ro‘yxatdan oxirgi elementni o‘chiring va o‘chirilgan elementni alohida chiqaring.

# numbers = [2,3,4,5,6,7]
# delete = numbers.pop()
# print("deleted element:", delete)
# print(numbers)


# 2. Ro‘yxatda kamida 1 ta element bor. Oxirgi element o‘chirilgandan keyin ro‘yxatni chiqaring.
# numbers = [2,3,4,5,6,7]
# delete = numbers.pop()
# print("Remaining elements", numbers)


# 4) MA’LUM ELEMENTNI O‘CHIRISH
# 1. Berilgan ro‘yxatdan faqat birinchi uchragan `5` sonini o‘chiring.

# numbers = [2,3,4,5,6,7]
# numbers.remove(5)

# print(numbers)

# 2. Foydalanuvchi kiritgan qiymat ro‘yxatda bo‘lsa, uni o‘chiring.

# numbers = [2,3,4,5,6,7]
# a = int(input("enter number u want to delete:"))
# if a in numbers:

#     numbers.remove(a)
#     print(f"{a} is deleted")
# else:
#     print(f"couldn't find your {a} number")

# print(numbers)


# 5) MA’LUM INDEXDAGI ELEMENTNI O‘CHIRISH
# 1. Ro‘yxatning 0-indexidagi elementni o‘chiring.
# numbers = [2,3,4,5,6,7]
# del numbers[0]
# print("Remaining elements", numbers)


# 2. Foydalanuvchi kiritgan indeksdagi elementni o‘chiring.

# numbers = [2,3,4,5,6,7]
# index = int(input("enter index please"))
# del numbers[index]

# print("Remaining elements", numbers)

# 6) RO‘YXATNI TOZALASH
# 1. Berilgan ro‘yxatdagi barcha elementlarni o‘chiring.

# numbers = [2,3,4,5,6,7]
# numbers.clear()
# print("Remaining elements", numbers)

# 2. Tozalangan ro‘yxat uzunligini ekranga chiqaring.
# numbers = [2,3,4,5,6,7]

# numbers.clear()

# print(len(numbers))
# 7) RO‘YXATNI NUSXALASH
# 1. Berilgan ro‘yxatdan mustaqil nusxa yarating va ikkala ro‘yxatni chiqaring.

# numbers = [2,3,4,5,6,7]

# copy_numbers = numbers.copy()

# print("Original list:", numbers)
# print("Copied list:", copy_numbers)


# 2. Nusxa o‘zgarganda original ro‘yxat o‘zgarmasligini tekshiring.


# numbers = [2,3,4,5,6,7]

# copy_numbers = numbers.copy()
# copy_numbers.append(11)

# print("Original list:", numbers)
# print("Copied list:", copy_numbers)

# 8) RO‘YXATNI BIRLASHTIRISH
# 1. Ikki xil ro‘yxat berilgan. Ularni bitta ro‘yxatga birlashtiring.

# numbers = [2,3,4,5,6,7]
# numbers2 = [4, 5, 6]

# new_list = numbers+numbers2
# print(new_list)


# 2. Birinchi ro‘yxatga ikkinchi ro‘yxatdagi barcha elementlarni qo‘shing.
# numbers = [2,3,4,5,6,7]
# numbers2 = [4, 5, 6]
# numbers.extend(numbers2)
# print(numbers)


# 9) ELEMENT INDEXINI TOPISH
# 1. Berilgan ro‘yxatda `10` soni qaysi indexda joylashganini toping.
# numbers = [2,3,4,5,6,7,10]


# print(numbers.index(10))


# 2. Foydalanuvchi kiritgan element ro‘yxatda qaysi indexda ekanini aniqlang.
# numbers = [2,3,4,5,6,7,10]
# num = int(input("number please"))


# print(numbers.index(num))

# 10) ELEMENTLAR SONINI ANIQLASH
# 1. Berilgan ro‘yxatda `3` soni nechta ekanini toping.
# numbers = [2,3,4,5,6,7,10]

# print(numbers.count(3))
# 2. Foydalanuvchi kiritgan qiymat ro‘yxatda necha marta qatnashganini aniqlang.
# numbers = [2,3,4,5,6,7,10,6,6,6]
# num = int(input("number please"))
# print(numbers.count(num))


# 11) RO‘YXATNI TARTIBLASH (o‘sish bo‘yicha)
# 1. Butun sonlardan iborat ro‘yxatni o‘sish tartibida chiqaring.


numbers = [2,3,4,5,6,7,10,6,6,6]
numbers.sort()
print(numbers)


# 2. Musbat va manfiy sonlardan iborat ro‘yxatni tartiblang.
# numbers = [-2,-3,4,5,6,7,10,-6,6,6]
# numbers.sort()
# print(numbers)


# 12) RO‘YXATNI TARTIBLASH (kamayish bo‘yicha)
# 1. Berilgan ro‘yxatni kamayish tartibida chiqaring.

# numbers = [-2,-3,4,5,6,7,10,-6,6,6]
# numbers.sort(reverse= True)
# print(numbers)

# 2. Tartiblangan ro‘yxatdan eng katta 3 ta sonni chiqaring.

# numbers = [-2,-3,4,5,6,7,10,-6,6,6]
# numbers.sort(reverse= True)
# print(numbers[:3])

# 13) RO‘YXATNI TESKARI QILISH
# 1. Berilgan ro‘yxat elementlarini teskari tartibda chiqaring.


# numbers = [-2,-3,4,5,6,7,10,-6,6,6]
# numbers.sort(reverse= True)
# print(numbers)


# 2. Teskari qilingan ro‘yxatning birinchi elementini chiqaring.

# numbers = [-2,-3,4,5,6,7,10,-6,6,6]
# numbers.sort(reverse= True)
# print(numbers[0])

# 14) RO‘YXAT UZUNLIGINI ANIQLASH
# 1. Berilgan ro‘yxatda nechta element borligini aniqlang.

# numbers = [-2,-3,4,5,6,7,10,-6,6,6,7]
# numbers.sort(reverse= True)
# print(len(numbers))

# 2. Agar ro‘yxat uzunligi 5 dan katta bo‘lsa, “Katta ro‘yxat” deb chiqaring.

# numbers = [-2,-3,4,5]
# if len(numbers)> 5:
#     print("katta ro'yxat")
# else:
#     print(numbers)


# 15) RO‘YXATDAN ELEMENTNI TEKSHIRISH
# 1. Ro‘yxatda `7` soni bor yoki yo‘qligini tekshiring.
# numbers = [-2,-3,4,5]
# a=7
# if a in numbers:
#     print(f"ro'yxatda {a} soni bor")
# else:
#     print(f"ro'yxatda {a} soni yo'q")

# numbers = [-2, -3, 4, 5]

# print(7 in numbers)
# 2. Foydalanuvchi kiritgan element ro‘yxatda mavjudligini aniqlang.

# numbers = [-2,-3,4,5]
# a=int(input("enter number please"))
# if a in numbers:
#     print(f"ro'yxatda {a} soni bor")
# else:
#     print(f"ro'yxatda {a} soni yo'q")


# 1. Berilgan ro‘yxatdan faqat juft sonlardan iborat yangi ro‘yxat yarating.
# numbers = [-2,-3,4,5]
# even = []
# for i in numbers:
#     if i %2==0:
#         even.append(i)

# print(even)


# 2. Ro‘yxatdagi eng katta va eng kichik elementlar ayirmasini toping.
# numbers = [-2,-3,4,5]

# print(max(numbers)-min(numbers))

# 3. Ro‘yxatdagi elementlarni takrorlanmas holatda yangi ro‘yxatga joylang.

# numbers = [-2,-3,4,5,6,7,10,-6,6,6,7]
# new_list = []
# for i in numbers:
#     if i not in new_list:
#         new_list.append(i)
# print(new_list)


# 4. Berilgan ro‘yxatni o‘sish tartibida tartiblab, o‘rtadagi elementni chiqaring.

# numbers = [-2,-3,4,5,6,7,10,-6,6,6,7]

# numbers.sort()

# middle = len(numbers) // 2

# print(numbers[middle])

# 5. Ro‘yxatda eng ko‘p takrorlangan elementni toping.
# numbers = [-2,-3,4,5,6,7,10,-6,6,6,7]

# print(max(numbers, key = numbers.count))

# 6. Ikki ro‘yxat berilgan. Faqat ikkala ro‘yxatda ham bor bo‘lgan elementlardan yangi ro‘yxat tuzing.


# numbers = [-2,-3,4,5,6,7,10,-6,6,6,7,0]

# numbers1 = [-2,-3,4,5,6,7,10]
# new_list = []

# for i in numbers:
#     if i in numbers1:
#         new_list.append(i)
# print(new_list)


# 7. Berilgan ro‘yxatdagi barcha sonlarning o‘rtacha qiymatini toping.

# numbers = [-2,-3,4,5,6,7,10,-6,6,6,7,0]
# avg = sum(numbers)/len(numbers)
# print(avg)

# 8. Ro‘yxatdagi manfiy sonlarni o‘chirib tashlang.

# numbers = [-2,-3, -4,-5,6,7,10,-6,6,6,7,0]
# for i in numbers[:]:
#     if i<0:
#         numbers.remove(i)
# print(numbers)

# 9. Ro‘yxatni teskari qilib, faqat 3 ta birinchi elementni chiqaring.

# numbers = [-2,-3,-4,-5,6,7,10,-6,6,6,7,0]

# numbers.reverse()

# print(numbers[:3])

# 10. Ro‘yxatda ketma-ket kelgan bir xil elementlarni bitta qoldirib, yangi ro‘yxat yarating.

numbers = [-2, -3, -4, -5, 6, 7, 10, -6, 6, 6, 7, 0]
new_list = []
for i in numbers:
    if i not in new_list:
        new_list.append(i)

print(new_list)
