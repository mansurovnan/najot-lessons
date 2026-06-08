class users:
    def __init__(self, username, email, password):
        self.username = username
        self._email = email
        self.__password = password

    def get_username(self):
        return self.username

    def show_password(self):
        return self.__get_password()

    def __get_password(self):
        return self.__password

    def _get_email(self):
        return self._email


class customer(users):
    def __init__(self, username, email, password, address, balance, customer_id):
        users.__init__(self, username, email, password)
        self.address = address
        self._balance = balance
        self.__customer_id = customer_id

    def get_address(self):
        return self.address

    def _get_balance(self):
        return self._balance

    def show_customer_id(self):
        return self.__get_customer_id()

    def __get_customer_id(self):

        return self.__customer_id

    def customer_info(self):
        print(super().get_username())
        print(super()._get_email())
        print(self.get_address())
        print(self.show_customer_id())
        print(self._get_balance())

class seller(users):
    def __init__(self, username, email, password, store_name, rating, seller_id):
        users.__init__(self, username, email, password)
        self.store_name = store_name
        self._rating  = rating
        self.__seller_id = seller_id

    def store_names(self):
        return self.store_name
    def get_rating(self):
        return self._rating
    def show_seller_id(self):
        return self.__get_seller_id()
    def __get_seller_id(self):
        return self.__seller_id
    

class VIPMember(seller, customer):
    def __init__(self, username, email, password, store_name, rating, seller_id, address, balance, customer_id,
                vip_level, cashback, vip_code):
        seller.__init__(self, username, email, password, store_name, rating, seller_id)
        customer.__init__(self,username, email, password, address, balance, customer_id)
        self.vip_level = vip_level
        self._cashback = cashback
        self.__vip_code = vip_code

    def get_vip_level(self):
        return self.vip_level
        
    def _get_cashback(self):
        return self._cashback
    def show_vip_code(self):
        return self.__get_vip_code()
    def __get_vip_code(self):
        return self.__vip_code
        
    def vip_info(self):
        print(self.get_username())
        print(self.show_password())
        print(self._get_email())
        print(self.get_address())
        print(self.get_address())
        print(self.show_customer_id())
        print(self.store_names())
        print(self.get_rating())
        print(self.show_seller_id())
        print(self.get_vip_level())

vip = VIPMember(
    "Ali",                 # username
    "ali@gmail.com",       # email
    "abc123",              # password

    "Ali Store",           # store_name
    4.9,                   # rating
    501,                   # seller_id

    "Tashkent",            # address
    500,                   # balance
    1001,                  # customer_id

    "Diamond",             # vip_level
    20,                    # cashback
    "VIP-999"              # vip_code

)



vip.vip_info()





# class PremiumCustomer(customer):
#     def __init__(self, uname, el, pword, address, balance, customer_id, membership_lvl, discount_lvl, reward_points):
#         super().__init__(uname, el, pword, address, balance, customer_id)
#         self.membership_level = membership_lvl
#         self._discount_level = discount_lvl
#         self.__reward_p = reward_points

#     def get_membership_level(self):
#         return self.membership_level

#     def _get_discount(self):
#         return self._discount_level

#     def show_reward_points(self):
#         return self.__get_reward_points()

#     def __get_reward_points(self):
#         return self.__reward_p


# premium = PremiumCustomer(
#     "Ali",
#     "ali@gmail.com",
#     "abc123",
#     "Tashkent",
#     500,
#     1001,
#     "Gold",
#     15,
#     3000
# )

# premium.customer_info()
