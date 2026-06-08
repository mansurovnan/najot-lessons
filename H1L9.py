#1.input bilan kiritilgan elememtni tuplega qoshing.
# numbers = (1, 2, 3)
# new = input("Element kiriting: ")
# numbers = numbers + (new,)
# print(numbers)

#2. input bilan kiritilgan elementni tupledan ochiring

# numbers = (1, 2, 3)
# new = input("Element kiriting: ")
# numbers = tuple(x for x in numbers if x != new)
# print(numbers)

#3. tuple elementlarini  ni teskari qilib chiqaring
# numbers = (1, 2, 3)
# print(numbers[::-1])

#har bir tuple ichidagi oxirgi element o`rniga 100 ni qo`yib chiqaring.
# list = [(10, 20, 40), (40, 50, 60), (70, 80, 90)] 
# new_list = []
# for i in list:
#     new_list.append(i[:-1]+(100,))
# print(new_list)

#[(), (), ('',), ('a', 'b'), ('a', 'b', 'c'), ('d')] list berilgan bo`sh tuplelarni o`chirish kerak.
# list = [(), (), ('',), ('a', 'b'), ('a', 'b', 'c'), ('d',)]

# result = [i for i in list if i!=()]
# print(result)


# set1 = {1,2,3,4,5,6,11,23}
# set2 = {1,2,3,4,5,6,7,8,9,0}
# new = set1.intersection(set2)
# set1.difference_update(new)
# print(f"ichida yug'i {set1}")

# 8. ikkita sonlardan iborat set berilgan ikkalasida 
# ham bor elementlarning eng kichigini toping. didn't get question.
# set1 = {1, 2, 3, 4, 5}
# set2 = {3, 4, 5, 6, 7}

# new = set1.intersection(set2)
# small = min(new)
# print(small)


#9. input bilan kiritilgan element berilgan setda bor yoki yo`qligini tekshiring.
# set1 = {1, 2, 3, 4, 5}
# a = int(input("number pl"))

# if a in set1:
#     print("mavjud")
# else:
#     print("mavjud emas")


#1-masala:
# data = {"name": "Ali", "age": 20}
# if "age" in data:
#     print(data["age"])
# else:
#     print("topilmadi")

#2-masala:

# dict = {"name": "Ali", "salary": 500}
# if "salary" in dict:
#     print(dict["salary"])
# else:
#     print(0)

#2/1-masala:

# data  = {"name": "Ali", "age": 20}
# for i in data:
#     print(i, end=' ')

#2/2-masala:
# data = {"a": 1, "b": 2}
# print(list(data.keys()))

# #3/1-masala
# dic = {"a": 1, "b": 2}
# for i in dic.values():
#     print(i, end=" ")

#3/2-masala

# dic = {"a": 1, "b": 2}
# print(list(dic.values()))


#4/1-masala

# dic = {"a": 1, "b": 2}

# for i, e in dic.items():
#     print(i,e)


#4/2-masala

# set = {"x": 10}
# for i, e in set.items():
#     print(i, "->", e)




#5/1-masala

# dic = {"a": 1}
# dic["b"] = 2
# print(dic)


#5/2-masala


# dic = {"a": 1}
# dic["a"] = 10
# print(dic)


#7/1-masala

# dic = {"a": 1, "b": 2}
# dic.popitem()
# print(dic)


#7/2-masala

# dic = {"a": 1, "b": 2}
# del1 = dic.popitem()
# print(del1)

#8/1-masala

# dic = {"a": 1, "b": 2}
# dic.clear()
# print(dic)


#8/2-masala

# dic = {"a": 1, "b": 2}

# if dic:
#     print("Bo'sh emas")
# else:
#     print("Bo'sh")

#9/1-masala
dic = {"a": 1, "b": 2}
dict2 = dic.copy()
print(dict2)

#9/2-masala

# original = {"a": 1}

# copy_dic = original.copy()

# copy_dic["a"] = 10

# print("Original:", original)
# print("Copy:", copy_dic)


#10/1-masala


#10/2-masala

#11/1-masala

keys = ["a", "b"]
dic = dict.fromkeys(keys, None)
print(dic)

#11/2-masala

#12/1-masala
#12/2-masala

#13/1-masala
dic = {"a": 1, "b": 2}
print(len(dic.values()))

#13/2-masala

#14/1-masala
#14/2-masala
dic = {"a": 1, "b": 2}

# Sikl yordamida qiymatlarni chiqarish
for value in dic.values():
    print(value)












