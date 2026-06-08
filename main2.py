# import psycopg2
# from psycopg2.errors import InvalidTextRepresentation
# conn = psycopg2.connect(

#     dbname = 'avtosalon',
#     password = 'nozanin2012',
#     user = 'postgres',
#     port = 5432
# )

# conn.commit()

# cur = conn.cursor()
# cur.execute("select * from cars1")

# def desc_func(table):
#     cur.execute(f"SELECT *FROM {table}")

#     try:
#         cur.execute(f"SELECT * FROM {table}")
#     except InvalidTextRepresentation:
#         print("bo:sh tashlab ketmang")
#         return   
    
#     columns = []
#     for i in cur.description:
#         columns.append(i[0])
    
#     columns = columns[1:]
    
#     data = []
#     for i in columns:
#         x = input(f"{i} ni kiriting :")
#         data.append(x)

#     data = tuple(data)
#     columns = ','.join(columns)
    
#     cur.execute(f"INSERT INTO {table}({columns}) VALUES{data}")
#     conn.commit()
    
    
# desc_func('cars1')

# print(cur.fetchone())
# print(cur.fetchone())
# print(cur.fetchmany(5))


# def select_data(table, count = None):
#     query = f'select * from {table}'

#     try:
#         cur.execute(query)
#     except UndefinedTable:
#         print("bunaqa table topilmadi")

    
#     if count is None:
#         return cur.fetchall 
#     return cur.fetchmany(count)
# print(select_data (' '))

# def create_car(table_name, id, brand, model, year, price):
#     query = f"""
#     INSERT INTO {table_name} (id, brand, model, year, price)
#     VALUES (%s, %s, %s, %s, %s)
#     """
#     cur.execute(query, (id, brand, model, year, price))
#     conn.commit()
#     print("qo'shildi")
# # print(create_car("cars1", 31, "tayota", "cobalt", 2026, 10000))


# def select_data(table, count = None):
#     query = f'select * from {table}'

#     try:
#         cur.execute(query)
#     except UndefinedTable:
#         print("bunaqa table topilmadi")

    
#     if count is None:
#         return cur.fetchall 
#     return cur.fetchmany(count)
# # print(select_data ('cars1'))

# def update_car(table_name, id, brand, model, year, price):
#     query = f"""
#     update {table_name} 
#     set brand = %s,
#         model = %s,
#         year = %s,
#         price = %s
#     WHERE id = %s
#     """
#     cur.execute(query, (brand, model, year, price, id))
#     conn.commit()
#     print("o'zgartirildi")

# print(update_car(
#     "cars1", 
#     4, 
#     "BMW",
#     "X5",
#     2024,
#     55000
# ))

    # def delete_row(table_name, id):
    #     cur.execute(f" delete from {table_name} where id = {id}")
    #     conn.commit()
    #     print("o'chirildi")
    # print(delete_row(
    #     "cars1",
    #     4
    # ))

a = int(input("narxni kiriting:"))
result = a-a*0.4 if a>500 else\
    a-a*0.3 if a>300 else\
    a-a*0.1 if a>100 else\
    "sorry u couldn't get bonus" 
print(result)



