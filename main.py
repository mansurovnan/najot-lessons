from collections import Counter
import statistics
# list = [1,1,2,3]
# m = statistics.mode(list)
# print(m)



# list = [1,1,2,3]
# n= Counter(list)
# most = n.most_common(1)[0][0]
# print(most)


# list1 = [1,2,3,4,5]
# list2 = [1,2,3,4,5,6,7]
# result = list(set(list1).intersection(set(list2)))
# print(result)


# my_list = [1,2,3,4,4,4,5,6,6,6,6,7]
# new_list = []
# for i in range(1,len(my_list)):
#     prev = my_list[i-1]
#     next = my_list[i]

#     if prev == next:
#         new_list.append(next)
# print(new_list)



# my_list = [(10, 20, 40), (40, 50, 60), (70, 80, 90)] 
# new_list = []

# for i in my_list:
#     temp_list= list(i)
#     temp_list[-1]=100
#     new_list.append(tuple(temp_list))
# print(new_list)

# my_list = [(), (), ('',), ('a', 'b'), ('a', 'b', 'c'), ('d')] 

# new_list = []
# for i in my_list:
#     temp_list = list(i)
#     if len(temp_list)!=0:
#         new_list.append(tuple(temp_list))
# print(new_list)

# my_list = [('item1', '12.20'), ('item2', '15.10'), ('item3', '24.5')] 
# sorted_list = sorted(my_list, key = lambda x: float(x[1]), reverse=True),
# print(sorted_list)



# set1 ={1,2,3,4,5,6,7,8,9}
# set2 = {1,2,3,4,5}
# temp_set= set(set1).intersection(set(set2))
# r2 =set( set(set1) - temp_set)
# print(r2)

# set1 = {-1,-3, 1,2,3,4,5,6,7,8,9}
# set2 = {1,2,3,4,5}

# temp_set = list(set(set1).intersection(set(set2)))
# print(min(temp_set))


# dic1 = {"a": 1, "b": 2}
# aas = input("key?")
# b = dic1.pop(aas)
# print(b)


# dic1={1:10, 2:20}
# dic2={3:30, 4:40}
# dic3={5:50,6:60}
# print(dic1 | dic2| dic3)


# my_dic = {}
# for i in range (1, 15):
#     my_dic[i] = i*i

# print(my_dic)


# my_dic = {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}
# print(sum(my_dic.values()))


# d1 = {'a': 100, 'b': 200, 'c':300}
# d2 = {'a': 300, 'b': 200, 'd':400}
# print(Counter(d1) + Counter(d2))

# a = input("so'z kiritng")
# print(max(Counter(a)))










