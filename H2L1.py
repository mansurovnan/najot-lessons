names = ["Ali", "Vali", "Anvar", "Sardor", "Asad"]

a_names = []
def filter_names(names):
    for i in names:
        if i.startwith("A"):
            a_names.append(i)


r_tuple = tuple(a_names)
r_set = set()

