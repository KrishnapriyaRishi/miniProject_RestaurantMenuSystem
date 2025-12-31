
import sqlite3
from tabulate import tabulate

conn = sqlite3.connect("menu_system_mgmt.db")
cursor = conn.cursor()

# ----------------------------------------------------------------------------------
# Added Categories table details [ Veg / Non-Veg / Beverage / Dessert]

# cursor.execute('''INSERT INTO Categories(category_name) VALUES('Veg')''')
# conn.commit()

# cursor.execute('''INSERT INTO Categories(category_name) VALUES('Non-Veg')''')
# conn.commit()

# cursor.execute('''INSERT INTO Categories(category_name) VALUES('Beverage')''')
# conn.commit()

# cursor.execute('''INSERT INTO Categories(category_name) VALUES('Dessert')''')
# conn.commit()


# -----------------------------------------------------------------------------------------

class CategoryRelated:
	def __init__(self):
		pass

# ------------------------------------------------------------------------------------------

	# Method displays all category related operations

	def categoryRelated_operations(self,userId):
		conn = sqlite3.connect("menu_system_mgmt.db")
		cursor = conn.cursor()
		self.userId = userId

		try:
			while True:
				print("\n------------- Category Related Operations -----------")
				print("\n\n 1.Show Categories\n 2.Add SubCategory\n 3.Show SubCategories\n 4.Delete SubCategory\n 5.Back to Admin\n 6.Exit")
				choice = int(input("\nEnter your choice : "))
				cat_obj = CategoryRelated()
				if choice == 1:
					cat_obj.display_mainCategories()
				elif choice == 2:
					name = input("\nEnter the sub category name : ").strip().capitalize()
					main_cat_id = int(input("\nEnter the id [1-Veg/2-Non-Veg/3-Beverage/4-Dessert] : "))
					if main_cat_id in [1,2,3,4]:
						cat_obj.add_subCategory(name,main_cat_id)
					else:
						print("\nInvalid main category id")
				elif choice == 3:
					cat_obj.display_subCategories()
				elif choice == 4:
					sub_catId = int(input("\nEnter the sub category id to delete : "))
					ch = input("\nAre you sure about deleting? y/n : ").lower()
					if ch == 'y':
						cat_obj.delete_subCategory(sub_catId)
					elif ch == 'n':
						print("\nSub category not deleted.")
				elif choice == 5:
					admin_odj = Admin_Operations()
					admin_odj.adminOperations(self.userId)
					break
				elif choice == 6:
					print("\nExited successfully 👍")
					exit()
					

				
		except Exception as e:
			print(f"\nError category related- {repr(e)}")



# -------------------------------------------------------------------------------------------

	# Method to display Categories [ Veg / Non-Veg / Beverage / Dessert]

	def display_mainCategories(self):
		conn = sqlite3.connect("menu_system_mgmt.db")
		cursor = conn.cursor()
		try:
			cursor.execute('''SELECT * FROM Categories''')
			result = cursor.fetchall()
			header = ["Category_ID","Category_Name"]
			if result:
				
				print("\n The Categories are : \n")
				print(tabulate(result,headers=header,tablefmt='psql',numalign='center'))
				print("\n")

		except Exception as e:
			print(f"\nError at displaying subcategory - {repr(e)}")
		

# -----------------------------------------------------------------------------------

	# Method to add sub category [ soup , starter , main_course_rice , hot drinks ]

	def add_subCategory(self,name,main_cat):
		self.subCat_name = name
		self.main_cat_id = main_cat
		conn = sqlite3.connect("menu_system_mgmt.db")
		cursor = conn.cursor()
		cursor.execute('''INSERT INTO SubCategories(subcategory_name,maincategory_id)
				  VALUES(?,?)''',(self.subCat_name,self.main_cat_id))
		conn.commit()
		print(f"\n {self.subCat_name} added successfully.")


# -------------------------------------------------------------------------------------

	# Method to display sub categories

	def display_subCategories(self):
		conn = sqlite3.connect("menu_system_mgmt.db")
		cursor = conn.cursor()
		try:
			cursor.execute('''SELECT subcategory_name,subcategory_id FROM SubCategories ORDER BY subcategory_id''')
			result = cursor.fetchall()
			header = ["SubCategory_Name","SubCategory_ID"]
			if result:
				
				print("\n The subcategories are \n")
				print(tabulate(result,headers=header,tablefmt='psql'))
				print("\n")
				
		except Exception as e:
			print(f"\nError at displaying subcategory - {repr(e)}")



# ---------------------------------------------------------------------------------------

	# Method to delete sub category with specific id

	def delete_subCategory(self,subCat_id):
		self.subCat_id = subCat_id
		conn = sqlite3.connect("menu_system_mgmt.db")
		cursor = conn.cursor()

		try:
			cursor.execute('''SELECT subcategory_name FROM SubCategories 
				  WHERE subcategory_id=?''',(self.subCat_id,))
			result = cursor.fetchone()
			if result:
				self.subCat_name = result[0]
				cursor.execute('''DELETE FROM SubCategories WHERE subcategory_id=?''',(self.subCat_id,))
				conn.commit()
				print(f"\n Subcategory {self.subCat_name} got deleted.")
			else:
				print(f"\nSorry! No subcategory found with given id-{self.subCat_id}")

		except Exception as e:
			print(f"\n Error while deleting subcategory : {repr(e)}")

# ----------------------------------------------------------------------------------------------
# ----------------------------------------------------------------------------------------------


class MenuRelated:
	def __init__(self):
		pass

	# Method displays all category related operations.

	def menuRelated_operations(self,userId):
		conn = sqlite3.connect("menu_system_mgmt.db")
		cursor = conn.cursor()
		self.userId = userId
		

		try:
			while True:
				print("\n------------- Menu Related Operations -----------")
				print("\n\n 1.Add new dish \n 2.Show menu details\n 3.Update menu details \n 4.Delete menu item\n 5.Back to Admin\n 6.Exit")
				choice = int(input("\nEnter your choice : "))
				menu_obj = MenuRelated()

				if choice == 1:
					menu_name = input("\nEnter menu dish name : ").strip().capitalize()
					menu_price = int(input("\nEnter the menu price : "))
					main_catId = int(input("\nChoose category [1-Veg/2-Non-Veg/3-Beverage/4-Dessert] : "))

					if main_catId in [1,2,3,4]:
						menu_obj.display_subCat_options(main_catId)
						sub_catId = int(input("\nEnter sub category id : "))
						menu_obj.add_newDish_Menu(menu_name,menu_price,sub_catId,self.userId)

					else:
						print("\nIncorrect category selection")
				elif choice == 2:
					ch='y'
					role = menu_obj.identify_my_role(self.userId)

					if role==0 or role==1:
						
						while ch=='y':
							print("\n ------ Menu display Options ------")
							print("\n 1.Display full menu \n 2.Display special dishes\n 3.Display menu based on category\n 4.Display out of stock dish details")
							opt = int(input("\nEnter your choice : "))
						
							if opt==1:
								menu_obj.display_full_menuDetails(role)
							elif opt==2:
								menu_obj.display_special_menuDishes(role)
							elif opt==3:
								cat_Id = int(input("Choose category [1-Veg/2-Non-Veg/3-Beverage/4-Dessert]: "))
								menu_obj.display_menuDishes_CategoryWise(cat_Id,role)
							elif opt==4:
								menu_obj.display_outOfStock_menuDishes()


							ch = input("\nDo you want to see menu details? y/n : ").lower()
							if ch!='y':
								break
						
				elif choice == 3:

					ch='y'
					while ch=='y':
						print("\n ------ Options ------")
						print("\n 1.Update price \n 2.Make a dish special\n 3.Update stock available\n 4.Reset special dish")
						opt = int(input("\nEnter your choice : "))
					
						if opt==1:
							menu_id = int(input("\nEnter the menu id : "))
							new_price = int(input("\nEnter the new price : "))
							menu_obj.update_menuPrice(menu_id,new_price)
							
						elif opt==2:
							menu_id = int(input("\nEnter the menu id : "))
							menu_obj.update_menuSpecial(menu_id)
							
						elif opt==3:
							menu_id = int(input("\nEnter the menu id : "))
							new_stock = int(input("\nEnter the new stock available : "))
							menu_obj.update_menuStock_available(menu_id,new_stock)

						elif opt==4:
							menu_id = int(input("\nEnter the menu id : "))
							menu_obj.update_menuNotSpecial(menu_id)


						ch = input("\nDo you want to update menu details? y/n : ").lower()
						if ch!='y':
							break
					
				elif choice == 4:

					menu_id = int(input("\nEnter the menu id : "))
					decide = input("Do you want to delete the dish?[y/n] : ").lower()
					if decide=='y':
						menu_obj.delete_menuDetails(menu_id)
					else:
						print("Deletion not done.😃")

				elif choice == 5:
					admin_odj = Admin_Operations()
					admin_odj.adminOperations(self.userId)
					break
				
				elif choice == 6:
					print("\nExited successfully👍")
					exit()
				else:
					print("\nInvalid choice.")

		except Exception as e:
			print(f"Error at menuRelated - {repr(e)}")




# ---------------------------------------------------------------------------------------------

	# Method to identify role of a user
	
	def identify_my_role(self,userId):
		conn = sqlite3.connect("menu_system_mgmt.db")
		cursor = conn.cursor()
		self.userId = userId

		try:
			cursor.execute('''SELECT role FROM Users WHERE user_id=?''',(self.userId,))
			result = cursor.fetchone()
			if result:
				self.role = result[0]
				if self.role=='admin':
					return 0
				elif self.role=='customer':
					return 1
			else:
				print("\n No role found.")

		except Exception as e:
			print(f"Error at identify_my_role - {repr(e)}")
	 

# --------------------------------------------------------------------------------------------


	# Method to add new menu item

	def add_newDish_Menu(self,menu_name,menu_price,sub_catId,userId):
		conn = sqlite3.connect("menu_system_mgmt.db")
		cursor = conn.cursor()
		self.menu_name = menu_name
		self.menu_price = menu_price
		self.sub_catId = sub_catId
		self.user_id = userId

		try:
			cursor.execute('''INSERT INTO MenuDetails(menu_name,price,category_id,user_id) 
			VALUES(?,?,?,?)''',(self.menu_name,self.menu_price,self.sub_catId,self.user_id))

			conn.commit()
			print(f"\n{menu_name} added successfully. ✔")

		except Exception as e:	
			print(f"\nError at adding menu- {repr(e)}")

# --------------------------------------------------------------------------------------------------

	# Method to display all dishes details.

	def display_full_menuDetails(self,role):
		conn = sqlite3.connect("menu_system_mgmt.db")
		cursor = conn.cursor()
		self.role_val = role
		

		try:
			# Admin can view all details
			if self.role_val==0:

				cursor.execute('''SELECT M.menu_name, M.menu_id, M.price,M.stock_available,
					S.subcategory_name FROM MenuDetails AS M INNER JOIN SubCategories AS S 
					ON M.category_id = S.subcategory_id AND M.stock_available>0''')
				
				header = ["Menu_Name","Menu_ID","Price","Stock_Available","SubCategory_Name"]

				result = cursor.fetchall()

				

				if result:
					print(tabulate(result,headers=header,tablefmt='psql',numalign='center'))
				else:
					print("No dishes found.")

				
			# Customer can view limited information.
			elif self.role_val==1:

				cursor.execute('''SELECT M.menu_name, M.menu_id, M.price,
					S.subcategory_name FROM MenuDetails AS M INNER JOIN SubCategories AS S 
					ON M.category_id = S.subcategory_id AND M.stock_available>0''')
				
				header = ["Menu_Name","Menu_ID","Price","SubCategory_Name"]

				result = cursor.fetchall()

				

				if result:
					print(tabulate(result,headers=header,tablefmt='psql',numalign='center'))
				else:
					print("No dishes found.")
			
		except Exception as e:
			print(f"Error at display_full_menuDetails - {repr(e)}")

# -------------------------------------------------------------------------------------------

	# Method to display menu dishes based on category [veg/non-veg/beverage/dessert]

	def display_menuDishes_CategoryWise(self,cat_id,role):
		conn = sqlite3.connect("menu_system_mgmt.db")
		cursor = conn.cursor()
		self.cat_id = cat_id
		self.role_val = role

		try:
			# Admin can view all details
			if self.role_val==0:

				cursor.execute('''SELECT M.menu_name, M.menu_id,M.price ,M.stock_available,
				S.subcategory_name FROM MenuDetails AS M INNER JOIN SubCategories AS S 
				ON M.category_id = S.subcategory_id AND M.stock_available>0 WHERE S.maincategory_id=?''',(self.cat_id,))
				
				result = cursor.fetchall()
				header = ["Menu_Name","Menu_ID","Price","Stock_Available","SubCategory_Name"]

				

				if result :
					print(tabulate(result,headers=header,tablefmt='psql',numalign='center'))
				else:
					print("No dish found.")
				
			# Customer can view limited information.
			elif self.role_val==1:
				cursor.execute('''SELECT M.menu_name, M.menu_id,M.price,
				S.subcategory_name FROM MenuDetails AS M INNER JOIN SubCategories AS S 
				ON M.category_id = S.subcategory_id AND M.stock_available>0 WHERE S.maincategory_id=?''',(self.cat_id,))
				
				result = cursor.fetchall()
				header = ["Menu_Name","Menu_ID","Price","SubCategory_Name"]

				

				if result :
					print(tabulate(result,headers=header,tablefmt='psql',numalign='center'))
				else:
					print("No dish found.")

			
		except Exception as e:
			print(f"Error at display_full_menuDetails - {repr(e)}")

# -------------------------------------------------------------------------------------------

	# Method to display special dishes

	def display_special_menuDishes(self,role):
		conn = sqlite3.connect("menu_system_mgmt.db")
		cursor = conn.cursor()
		self.role_val = role

		try:
			# Admin can view all details
			if self.role_val==0:

				cursor.execute('''SELECT M.menu_name, M.menu_id, M.price,M.stock_available,S.subcategory_name
					FROM MenuDetails AS M INNER JOIN SubCategories AS S 
					ON M.category_id = S.subcategory_id AND M.stock_available>0 WHERE M.is_special=1''')
				
				result = cursor.fetchall()
				header = ["Menu_Name","Menu_ID","Price","Stock_Available","SubCategory_Name"]

				
				if result:
					print(tabulate(result,headers=header,tablefmt='psql',numalign='center'))
				else:
					print("No special dish found.")

			# Customer can view limited information.
			elif self.role_val==1:	

				cursor.execute('''SELECT M.menu_name, M.menu_id, M.price,S.subcategory_name
					FROM MenuDetails AS M INNER JOIN SubCategories AS S 
					ON M.category_id = S.subcategory_id AND M.stock_available>0 WHERE M.is_special=1''')
				
				result = cursor.fetchall()
				header = ["Menu_Name","Menu_ID","Price","SubCategory_Name"]

				
				if result:
					print(tabulate(result,headers=header,tablefmt='psql',numalign='center'))
				else:
					print("No special dish found.")

			

		except Exception as e:
			print(f"Error at display_special_menuDishes - {repr(e)}")


# ----------------------------------------------------------------------------------------------

	# Method to display menu details those are out of stock [stock_available value is 0]

	def display_outOfStock_menuDishes(self):
		conn = sqlite3.connect("menu_system_mgmt.db")
		cursor = conn.cursor()
		try:
			cursor.execute('''SELECT M.menu_name, M.menu_id, M.price,M.stock_available,
			S.subcategory_name FROM MenuDetails AS M INNER JOIN SubCategories AS S 
			ON M.category_id = S.subcategory_id AND M.stock_available=0''')

			
			result = cursor.fetchall()
			header = ["Menu_Name","Menu_ID","Price","Stock_Available","SubCategory_Name"]

			if result:
				print(tabulate(result,headers=header,tablefmt='psql',numalign='center'))
			else:
				print("No dish found.")
		except Exception as e:
			print(f"Error at display_outOfStock_menuDishes - {repr(e)}")







# ----------------------------------------------------------------------------------------------

	# Method used to update price

	def update_menuPrice(self,menu_id,new_price):
		conn = sqlite3.connect("menu_system_mgmt.db")
		cursor = conn.cursor()
		self.menu_id = menu_id
		self.new_price = new_price
		try:
			cursor.execute('''UPDATE MenuDetails SET price =? WHERE menu_id=?''',(self.new_price,self.menu_id))
			conn.commit()
			print('\nPrice updated.✔')
			cursor.close()
		except Exception as e:
			print(f"Error at updating menuPrice - {repr(e)}")


# ---------------------------------------------------------------------------------------------

	# Method used to make a dish special

	def update_menuSpecial(self,menu_id):
		conn = sqlite3.connect("menu_system_mgmt.db")
		cursor = conn.cursor()
		self.menu_id = menu_id
		
		try:
			cursor.execute('''UPDATE MenuDetails SET is_special =1 WHERE menu_id=?''',(self.menu_id,))
			conn.commit()
			print('\nMade a dish special.✔')
		
		except Exception as e:
			print(f"Error at updating menuSpecial - {repr(e)}")

# ---------------------------------------------------------------------------------------------

	# Method used to reset a special dish to normal.

	def update_menuNotSpecial(self,menu_id):
		conn = sqlite3.connect("menu_system_mgmt.db")
		cursor = conn.cursor()
		self.menu_id = menu_id
		
		try:
			cursor.execute('''UPDATE MenuDetails SET is_special =0 WHERE menu_id=?''',(self.menu_id,))
			conn.commit()
			print('\nMade a dish Normal. ✔')
		
		except Exception as e:
			print(f"Error at updating menuSpecial - {repr(e)}")



# ----------------------------------------------------------------------------------------------

	# Method to update stock availability

	def update_menuStock_available(self,menu_id,new_stock):
		conn = sqlite3.connect("menu_system_mgmt.db")
		cursor = conn.cursor()
		self.menu_id = menu_id
		self.new_stock = new_stock
		try:
			cursor.execute('''UPDATE MenuDetails SET stock_available =? WHERE menu_id=?''',(self.new_stock,self.menu_id))
			conn.commit()
			print('\nStock updated.✔')
		
		except Exception as e:
			print(f"Error at updating menuStock - {repr(e)}")



# ----------------------------------------------------------------------------------------------

	# Method used to delete a dish from the menu


	def delete_menuDetails(self,menu_id):
		conn = sqlite3.connect("menu_system_mgmt.db")
		cursor = conn.cursor()
		self.menu_id = menu_id
		try:
			cursor.execute('''DELETE FROM MenuDetails WHERE menu_id=?''',(self.menu_id,))
			conn.commit()
			print("Deleted dish successfully. ✔")

		except Exception as e:
			print(f"Error at delete menuDetails - {repr(e)}")




# ---------------------------------------------------------------------------------------------


	
	# Method used to display sub categories available for a specific main category

	def display_subCat_options(self,mainCatId):
		conn = sqlite3.connect("menu_system_mgmt.db")
		cursor = conn.cursor()
		self.mainCatId = mainCatId
		try:
			cursor.execute('''SELECT subcategory_name,subcategory_id FROM SubCategories WHERE maincategory_id=?''',(self.mainCatId,))
			result = cursor.fetchall()
			header = ["Subcategory_Name","Subcategory_ID"]
			if result:
				print(tabulate(result,headers=header,tablefmt='psql',numalign='center'))
			else:
				print("No subcategory found.")

		except Exception as e:
			print(f"Error at display_subCat_options - {repr(e)}")

# ----------------------------------------------------------------------------------------------

class OrderRelated:
	def __init__(self):
		pass

	# Method used to show completed order details.

	def display_completedOrderDetails(self):
		conn = sqlite3.connect("menu_system_mgmt.db")
		cursor = conn.cursor()
		
		try:
			cursor.execute('''SELECT order_id,order_date,order_amount,customer_id FROM OrderDetails 
				   WHERE order_status=1 ORDER BY  order_date DESC''')
			result = cursor.fetchall()
			header = ["Order_ID","Order_Date","Order_Amount","Customer_ID"]

			if result:
				print(tabulate(result,headers=header,tablefmt='psql',numalign='center'))
			else:
				print("Completed order details not found.")

		except Exception as e:
			print(f"Error at display_completedOrderDetails : {repr(e)} ")

# -------------------------------------------------------------------------------------------------

	# Method used to display cancelled order details.

	def display_cancelledOrderDetails(self):
		conn = sqlite3.connect("menu_system_mgmt.db")
		cursor = conn.cursor()
		

		try:
			cursor.execute('''SELECT order_id,order_date,customer_id FROM OrderDetails 
				   WHERE order_status=2 ORDER BY  order_date DESC''')
			result = cursor.fetchall()
			header = ["Order_ID","Order_Date","Customer_ID"]

			if result:
				print(tabulate(result,headers=header,tablefmt='psql',numalign='center'))
			else:
				print("Cancelled order details not found.")
				

		except Exception as e:
			print(f"Error at display_cancelledOrderDetails : {repr(e)} ")

# ------------------------------------------------------------------------------------------------

	# Method used to display ordered menu details.

	def display_orderedMenuDetails(self):
		conn = sqlite3.connect("menu_system_mgmt.db")
		cursor = conn.cursor()

		try:
			cursor.execute('''SELECT M.menu_name, M.menu_id,M.price ,SUM(O.item_qty) as Total_Ordered_Qty
				FROM MenuDetails AS M INNER JOIN OrderItems AS O ON M.menu_id = O.item_id 
				GROUP BY O.item_id ORDER BY Total_Ordered_Qty DESC''')
			
			result = cursor.fetchall()
			header = ["Menu Name","Menu ID ","Price(Rs)","Total_Ordered_Qty"]

			if result:
				print(tabulate(result,headers=header,tablefmt='psql',numalign='center'))
			else:
				print("No ordererd menu details not found.")

			ch = input("\nDo you want to generate a report? [y/n] : ").strip().lower()
			if ch=='y':
				with open("orderedMenu_Details.txt","w") as file:
					file.write(f"\n-------------------------- Ordered Menu Details ------------------------------\n\n")
					file.write(tabulate(result, headers=header, tablefmt="psql",numalign='center'))
					
				print("Report generated successfully\n")
			
		except Exception as e:
			print(f"Error at display_orderedMenuDetails : {repr(e)}")


# ---------------------------------------------------------------------------------------------

    # Method displays all order related operations that admin can perform.

	def orderRelated_operations(self,userId):
		conn = sqlite3.connect("menu_system_mgmt.db")
		cursor = conn.cursor()
		self.userId = userId
		
		try:
			while True:
				print("\n------------- Order Related Operations -----------")
				print("\n\n 1.Show completed Order details\n 2.Show cancelled order details \n 3.Show ordered Menu details\n 4.Back to Admin\n 5.Exit")
				choice = int(input("\nEnter your choice : "))
				order_obj = OrderRelated()
				if choice == 1:
					order_obj.display_completedOrderDetails()

				elif choice == 2:
					order_obj.display_cancelledOrderDetails()
				elif choice == 3:
					order_obj.display_orderedMenuDetails()
				elif choice == 4:
					admin_odj = Admin_Operations()
					admin_odj.adminOperations(self.userId)
					break
				elif choice == 5:
					print("\nExited successfully 👍")
					exit()
					

				
		except Exception as e:
			print(f"\nError at orderRelated_operations - {repr(e)}")


# ----------------------------------------------------------------------------------------------

# ----------------------------------------------------------------------------------------------

class Admin_Operations:
	def __init__(self):
		pass

	# Method which allows admin to access different area of operations.

	def adminOperations(self,userId):
		conn = sqlite3.connect("menu_system_mgmt.db")
		cursor = conn.cursor()
		self.userId = userId
		
		try:
			print("\n----------- Area of Operations -----------")
			print("\n\n 1.Category related \n 2.Menu related \n 3.Order related\n 4.Exit")
			choice = int(input("\nEnter your choice : "))
			if choice == 1:
				cat_object = CategoryRelated()
				cat_object.categoryRelated_operations(userId)

			elif choice == 2:
				menu_object = MenuRelated()
				menu_object.menuRelated_operations(userId)
			elif choice == 3:
				order_obj = OrderRelated()
				order_obj.orderRelated_operations(userId)

				
			elif choice == 4:
				print("Exited successfully")
				exit()
			else:
				print("Invalid choice.")
		except Exception as e:
			print(f"Error at adminOperations - {repr(e)}")