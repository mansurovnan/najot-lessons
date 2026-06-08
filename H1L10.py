# So'z kiritish
word = input("So'z kiriting: ")

# Bo'sh dictionary
dic = {}

# Harflarni sanash
for letter in word:

    if letter in dic:
        dic[letter] += 1
    else:
        dic[letter] = 1

# Natija
for key, value in dic.items():
    print(key, value, "ta")



# Dictionarylar
dic1 = {1:10, 2:20}
dic2 = {3:30, 4:40}
dic3 = {5:50, 6:60}

# Birlashtirish
new_dic = {}

new_dic.update(dic1)
new_dic.update(dic2)
new_dic.update(dic3)

# Natija
print(new_dic)


# Dictionary berilgan
dic = {"a": 3, "b": 1, "c": 2}

# Value bo'yicha o'sish tartibida saralash
sorted_dic = dict(sorted(dic.items(), key=lambda item: item[1]))

# Natija
print(sorted_dic)