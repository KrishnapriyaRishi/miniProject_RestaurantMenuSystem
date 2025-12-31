
import sqlite3
import re
import admin_operations
import customer_operations


# Connecting to database
conn = sqlite3.connect("menu_system_mgmt.db")
cursor = conn.cursor()

# Users Table created
# --------------------------

# cursor.execute('''CREATE TABLE IF NOT EXISTS Users(
# 			   user_id INTEGER PRIMARY KEY AUTOINCREMENT,
# 			   user_name TEXT UNIQUE NOT NULL,
# 			   password TEXT NOT NULL,
# 			   role TEXT NOT NULL)''')


# Categories Table created
# --------------------------------

# cursor.execute('''CREATE TABLE IF NOT EXISTS Categories(
# 			   category_id INTEGER PRIMARY KEY AUTOINCREMENT,
# 			   category_name TEXT UNIQUE NOT NULL)''')


# SubCategories Table created.
# ----------------------------------

# cursor.execute('''CREATE TABLE IF NOT EXISTS SubCategories(
# 			   subcategory_id INTEGER PRIMARY KEY AUTOINCREMENT,
# 			   subcategory_name TEXT UNIQUE NOT NULL,
# 			   maincategory_id INTEGER,
# 			   FOREIGN KEY(maincategory_id) REFERENCES Categories(category_id))''')


# MenuDetails Table created.
# ------------------------------------

# cursor.execute('''CREATE TABLE IF NOT EXISTS MenuDetails(
# 			   menu_id INTEGER PRIMARY KEY AUTOINCREMENT,
# 			   menu_name TEXT UNIQUE NOT NULL,
# 			   price INTEGER NOT NULL,
# 			   stock_available INTEGER NOT NULL DEFAULT 5,
# 			   is_special BOOL DEFAULT 0,
# 			   category_id INTEGER,
# 			   user_id INTEGER,
# 			   FOREIGN KEY(category_id) REFERENCES SubCategories(subcategory_id),
# 			   FOREIGN KEY(user_id) REFERENCES Users(user_id))''')



# OrderDetails Table created
# -------------------------------------

# cursor.execute('''CREATE TABLE IF NOT EXISTS OrderDetails(
# 			   order_id INTEGER PRIMARY KEY AUTOINCREMENT,
# 			   order_date TEXT DEFAULT CURRENT_TIMESTAMP ,
# 			   order_amount INTEGER,
# 			   order_status INTEGER DEFAULT 0,
# 			   customer_id INTEGER,
# 			   FOREIGN KEY(customer_id) REFERENCES Users(user_id) )''')



# OrderItems Table created
# --------------------------------------


# cursor.execute('''CREATE TABLE IF NOT EXISTS OrderItems(
# 			   order_items_id INTEGER PRIMARY KEY AUTOINCREMENT,
# 			   item_id INTEGER ,
# 			   item_qty INTEGER NOT NULL DEFAULT 1,
# 			   order_id INTEGER,
# 			   FOREIGN KEY(item_id) REFERENCES MenuDetails(menu_id),
# 			   FOREIGN KEY(order_id) REFERENCES OrderDetails(order_id))''')




# -------------------------------------------------------------------------------------------------
# Adding admin username and password 

# cursor.execute('''INSERT INTO Users(user_name,password,role) VALUES('manager2025','resManager1#','admin')''')

# cursor.execute('''INSERT INTO Users(user_name,password,role) VALUES('headChef2025','resheadChef2#','admin')''')
# conn.commit()


# -------------------------------------------------------------------------------------------------

class User:

	def __init__(self,userName,password,role):
		self.userName = userName
		self.password = password
		self.role = role
# --------------------------------------------------------------------------------------------

	# Method to check whether a username already existed or not.

	def check_user_existed(self):
		conn = sqlite3.connect("menu_system_mgmt.db")
		cursor = conn.cursor()
		cursor.execute('''SELECT COUNT(*) FROM Users WHERE user_name=?''',(self.userName,))
		# result will have information in tuple format.
		result = cursor.fetchone()
		count = result[0]
		
		if count>0:
			print("Username already existed. Please try with another username.")
			# If username already existed, then return 1 else return 0
			return 1
		else:
			return 0


# ---------------------------------------------------------------------------------------------

	# Method to register new user.
	# [ Admin already registered and this method is to register a new customer.]

	def register(self):
		conn = sqlite3.connect("menu_system_mgmt.db")
		cursor = conn.cursor()
		if self.role=='customer':
			cursor.execute('''INSERT INTO Users(user_name,password,role) 
				 		  VALUES(?,?,?)''',(self.userName,self.password,self.role))
			conn.commit()
			print("Registered successfully 👍")
		else:
			print("New admin role not acceptable.")


# --------------------------------------------------------------------------------------------

	# Method to login 
	# [Admin and customer can login and proceed with their specific role operations.]

	def login(self):
		conn = sqlite3.connect("menu_system_mgmt.db")
		cursor = conn.cursor()
		cursor.execute('''SELECT * FROM Users WHERE user_name=? AND password=?''',(self.userName,self.password))
		result = cursor.fetchone()

		# matching record existed in the table - Users
		if result:
			
			print("\n----------- Welcome to Restaurant Menu System ----------")
			print(f"\n\n {result[1]} - Logged In successfully")
			print(f"\n You have {result[3]} access -------- User ID:{result[0]}")
			
			userId = result[0]
			role = result[3]
			if role=='admin':
				admin_ob = admin_operations.Admin_Operations()
				admin_ob.adminOperations(userId)

			elif role=='customer':
				cus_ob = customer_operations.Customer_Operations()
				cus_ob.customerOperations(userId)
		
		else:
			print("\n No user found. Please check your credentials.")


# ------------------------------------------------------------------------------------------------
# -----------------------------------------------------------------------------------------------




# Main method 
def main():

	print("\n\n----------- Welcome to Restaurant Menu System ------------")
	
	while True:

				print("\n 1.Register \n 2.Login \n 3.Exit")
				choice = int(input("\nEnter your choice : "))

				if choice == 1:
					print("\n---------- User Registration ---------")
					username = input("\nEnter the username : ").strip()
					password = input("\nEnter the password : ").strip()
					role = "customer"

					user_obj = User(username,password,role)
					Is_user_exist = user_obj.check_user_existed()

					pattern = r"^(?=.*\d)(?=.*[A-Z])(?=.*[a-z])(?=.*[^A-Za-z0-9\s])(?=.*\S).{8,}$"
					match = re.search(pattern,password)

					if Is_user_exist==0:

						if match:
							user_obj.register()		
						else:
							print("Your password must contain atleast\n - one digit\n - one Upper case letter\n - one lower case letter\n - any special character other than space\n - minimum length of 8 characters\n")
							print("\nTry again with compatible password.")

					else:
						continue

							
				elif choice == 2:
					print("\n------------- Login Form -------------")
					username = input("\nEnter the username : ").strip()
					password = input("\nEnter the password : ").strip()
					role = input("\nEnter your role [admin/customer] : ").strip()
					if role=='admin' or role=='customer':
					
						user_obj = User(username,password,role)
						user_obj.login()	
						break	
					else:
						print("\nSorry,You had given an invalid role")
						print("Try again with valid inputs.")
							
						
				elif choice ==3:
					print("Exited successfully.")
					exit()

				else:
					print("Invalid choice")
					exit()
	
	
	

# -----------------------------------------------------------------------------------------


# Calling main method
main()

# Closing database connection.
conn.close()
