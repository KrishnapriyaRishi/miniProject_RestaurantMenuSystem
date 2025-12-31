
# Customer Operations
# ----------------------------------

import sqlite3
from admin_operations import MenuRelated
from tabulate import tabulate


class Customer_Operations:
	def __init__(self):
		pass

# Method to generate an order id
	def customer_ready_toOrder(self,userId):
		conn = sqlite3.connect("menu_system_mgmt.db")
		cursor = conn.cursor()
		self.userId = userId

		try:
			cursor.execute('''INSERT INTO OrderDetails(order_amount,customer_id)
				  			 VALUES(0,?)''',(self.userId,))
			conn.commit()

			cursor.execute('''SELECT order_id FROM OrderDetails 
				  WHERE order_status=0 AND customer_id=?''',(self.userId,))
			result = cursor.fetchone()
			if result:
				order_Id = result[0]
				return order_Id
			else:
				return 0
			

		except Exception as e:
			print(f"Error at customer_ready_toOrder : {repr(e)}")



# ---------------------------------------------------------------------------------------------------
# Method to update order status - 1 (completed)

	def order_confirmation(self,userId):
		conn = sqlite3.connect("menu_system_mgmt.db")
		cursor = conn.cursor()
		self.userId = userId
		try:
			cursor.execute('''UPDATE OrderDetails SET order_status=?
			  WHERE order_status=0 AND customer_id =?''',(1,self.userId))
			conn.commit()
			print("Thanks for ordering...😃")
			print("Your order is on the way..👍")
			

		except Exception as e:
			print(f"Error at order_confirmation: {repr(e)}")


# -------------------------------------------------------------------------------------------------
# Method to update order status - 2 (cancelled)

	def order_cancellation(self,userId):
		conn = sqlite3.connect("menu_system_mgmt.db")
		cursor = conn.cursor()
		self.userId = userId
		try:
			cursor.execute('''UPDATE OrderDetails SET order_status=?
			  WHERE order_status=0 AND customer_id =?''',(2,self.userId))
			conn.commit()
			print("Order cancelled.\n")
			print("Hope to see you soon....Thanks for visiting..😊")
			exit()

		except Exception as e:
			print(f"Error at order_cancellation: {repr(e)}")

# -----------------------------------------------------------------------------------------------

#  Method to update stock after order confirmation

	def updateStock_after_orderConfirmation(self,orderItems,userId,orderId):
		conn = sqlite3.connect("menu_system_mgmt.db")
		cursor = conn.cursor()
		self.userId = userId
		self.order_items = orderItems
		self.orderId = orderId

		try:
			
			for key,val in self.order_items.items():
				cursor.execute('''SELECT stock_available FROM MenuDetails WHERE menu_id =?''',(int(key),))
				result = cursor.fetchone()
				if result:
					stock = result[0]
					new_stock = stock - int(val)
					if new_stock>=0:
						cursor.execute('''UPDATE MenuDetails SET stock_available=? 
					 WHERE menu_id=?''',(new_stock,int(key)))
						conn.commit()
					elif new_stock<0:
						cursor.execute('''UPDATE MenuDetails SET stock_available=? 
					 WHERE menu_id=?''',(0,int(key)))
						conn.commit()
		except Exception as e:
			print(f"Error at updateStock_after_orderConfirmation: {repr(e)}")



# -------------------------------------------------------------------------------------------------------------------------

	# Method to update order_amount to 0 after order cancellation

	def updateOrder_amount_afterOrderCancellation(self,userId,orderId):
		conn = sqlite3.connect("menu_system_mgmt.db")
		cursor = conn.cursor()
		self.userId = userId
		self.orderId = orderId
		try:
			cursor.execute('''UPDATE OrderDetails SET order_amount=? 
					 WHERE order_id=? AND customer_id=?''',(0,self.orderId,self.userId))
			conn.commit()

		except Exception as e:
			print(f"Error at updateOrder_amount_afterOrderCancellation : {repr(e)}")

# -----------------------------------------------------------------------------------------------

	# Delete the item details of cancelled order

	def deleteItems_CancelledOrder(self,orderId):
		conn = sqlite3.connect("menu_system_mgmt.db")
		cursor = conn.cursor()
		self.orderId = orderId

		try:
			cursor.execute('''DELETE FROM OrderItems WHERE order_id=?''',(self.orderId,))
			print(f"\nNo menu item exit for cancelled order.")
			conn.commit()
			
		except Exception as e:
			print(f"Error at deleteItems_CancelledOrder : {repr(e)}")

# ----------------------------------------------------------------------------------------------------------------

	# Method to generate invoice
	def generate_invoice(self,orderItems,total,orderId,userId):
		conn = sqlite3.connect("menu_system_mgmt.db")
		cursor = conn.cursor()
		self.order_items = orderItems
		self.total_amount = total
		self.orderId = orderId
		self.customerId = userId
		all_rows = []

		try:

			header = ["Menu_Name","Menu_ID","Price","Quantity","SubTotal"]
			
			for key in self.order_items:
					cursor.execute('''SELECT M.menu_name, M.menu_id,M.price ,O.item_qty,
				   (M.price * O.item_qty) AS SubTotal FROM MenuDetails AS M 
				   INNER JOIN OrderItems AS O ON M.menu_id = O.item_id 
				   WHERE O.item_id=? AND O.order_id=?''',(int(key),self.orderId))
					result = cursor.fetchone()
					all_rows.append(result)


			cursor.execute('''SELECT user_name FROM Users WHERE user_id=?''',(self.customerId,)) 
			output = cursor.fetchone()
			if output:
				userName = output[0]
			else:
				print("No user found")

			cursor.close()
			conn.close()	

			with open("invoice.txt", "w") as file:
				file.write(f"\n---------------------------------- INVOICE ----------------------------------\n")
				file.write(f"\n\n Order ID - {self.orderId} \t\t Customer ID - {self.customerId} \t Customer Name - {userName}\n\n")
				file.write(tabulate(all_rows, headers=header, tablefmt="psql",numalign='center'))
				file.write(f"\n\n\t The total amount is Rs.{self.total_amount}\n")
				file.write(f"\n\n----------------- Thank You, We are happy to have you. -------------------\n\n")

				print("Invoice generated successfully\n")

		except Exception as e:
			print(f"Error at generate_invoice : {repr(e)}")

# ---------------------------------------------------------------------------------------------------

	# Method used to print the invoice. 

	def print_invoice(self):
		try:
			print("\nHere is your invoice.\n")

			with open("invoice.txt", "r") as file:
				content = file.read()
				print(content)
		
			exit()

		except Exception as e:
			print(f"Error at printing invoice : {repr(e)}")
		

# ---------------------------------------------------------------------------------------------------------

	# Method to retrive available stock details from MenuDetails

	def get_stockAvailable(self,itemId):
		conn = sqlite3.connect("menu_system_mgmt.db")
		cursor = conn.cursor()
		self.itemId = itemId
		try:
			cursor.execute('''SELECT stock_available FROM MenuDetails WHERE menu_id=?''',(self.itemId,))
			output = cursor.fetchone()
			if output:
				stock_available = int(output[0])
				return stock_available
			else:
				return 0

		except Exception as e:
			print(f"Error at get_stockAvailable : {repr(e)} ")


	

# ----------------------------------------------------------------------------------------------------------------

	# Method to place order

	def customer_place_order(self,userId,orderId):
		conn = sqlite3.connect("menu_system_mgmt.db")
		cursor = conn.cursor()
		self.userId = userId
		self.orderId = orderId
		allRows=[]

		try:
			customer_obj = Customer_Operations()
			order_items = {}
			sub_total =[]
			ch=1
			while ch>0:

				item_id = int(input("Enter the menu id : "))
				item_qty = int(input("Enter the quantity : "))

				stock = customer_obj.get_stockAvailable(item_id)

				if (int(stock)-item_qty) < 0:
					print(f"\nRequired quantity is not available")

				else:
					order_items.update({item_id:item_qty})
					cursor.execute('''INSERT INTO OrderItems(item_id,item_qty,order_id)
							VALUES(?,?,?)''',(item_id,item_qty,self.orderId))
					conn.commit()
				

				view_menu = input("\nDo you want to see menu again? [y/n] : ").strip().lower()
				if view_menu=='y':
					menu_object = MenuRelated()
					cat_Id = int(input("Choose category [1-Veg/2-Non-Veg/3-Beverage/4-Dessert]: "))
					menu_object.display_menuDishes_CategoryWise(cat_Id,1)


				option = input("Do you want to order something else? [y/n] : ").strip().lower()
				if option!='y':
					ch=0
					break
							
			print("The ordered items are : \n")

			header = ["Menu_Name","Menu_ID","Price (Rs.)","Quantity","SubTotal"]

			for key in order_items:
				cursor.execute('''SELECT M.menu_name, M.menu_id,M.price ,O.item_qty,
				   (M.price * O.item_qty) AS SubTotal FROM MenuDetails AS M 
				   INNER JOIN OrderItems AS O ON M.menu_id = O.item_id 
				   WHERE O.item_id=? AND O.order_id=?''',(int(key),self.orderId))
				result = cursor.fetchone()
				sub_total.append(result[4])
				allRows.append(result)

			print(tabulate(allRows,headers=header,tablefmt='psql',numalign='center'))
			# To find the total cost
			total_amt = sum(sub_total)
			
			conn.commit()
			print(f"\n\tThe total cost is : Rs.{total_amt}")
			changes = input("\nDo you want to make any changes? [y/n] : ")

			if changes=='y':
				sub_total=[]
				allRows=[]
				loop=1
				while loop>0:

					item_id = int(input("Enter the menu id : "))
					
					if item_id in order_items:

							opt = int(input("\n Choose - [ 1.Delete item / 2.Change quantity ] : "))
							if opt==1:

								del order_items[item_id]
								print(f"\nDish got removed from your order list.")

							elif opt == 2:

								item_qty = int(input("Enter the quantity you want to change : "))
								stock = customer_obj.get_stockAvailable(item_id)

								if (int(stock)-item_qty) < 0:
									print(f"\nRequired quantity is not available")
								else:

									order_items.update({item_id:item_qty})
									cursor.execute('''UPDATE OrderItems SET item_qty=? WHERE item_id=? AND order_id=?
										''',(item_qty,item_id,self.orderId))
									conn.commit()
							else:
								print("Invalid choice.")

					elif item_id not in order_items:
								item_qty = int(input("Enter the quantity : "))

								stock = customer_obj.get_stockAvailable(item_id)

								if (int(stock)-item_qty) < 0:
									print(f"\nRequired quantity is not available")
								else:
									order_items.update({item_id:item_qty})
									cursor.execute('''INSERT INTO OrderItems(item_id,item_qty,order_id)
									VALUES(?,?,?)''',(item_id,item_qty,self.orderId))
									conn.commit()

					view_menu_again = input("\nDo you want to see menu again? [y/n] : ").strip().lower()

					if view_menu_again =='y':
						menu_obj = MenuRelated()
						category_Id = int(input("Choose category [1-Veg/2-Non-Veg/3-Beverage/4-Dessert]: "))
						menu_obj.display_menuDishes_CategoryWise(category_Id,1)


					option = input("Do you want to change anything ? [y/n] : ").strip().lower()
					if option!='y':
						loop=0
						break


				print("The ordered items are : \n")

				for key in order_items:
					cursor.execute('''SELECT M.menu_name, M.menu_id,M.price ,O.item_qty,
				   (M.price * O.item_qty) AS SubTotal FROM MenuDetails AS M 
				   INNER JOIN OrderItems AS O ON M.menu_id = O.item_id 
				   WHERE O.item_id=? AND O.order_id=?''',(int(key),self.orderId))
					result = cursor.fetchone()
					sub_total.append(result[4])
					allRows.append(result)

				print(tabulate(allRows,headers=header,tablefmt='psql',numalign='center'))	
				# To find the total cost
				total_amt = sum(sub_total)
				conn.commit()
				print(f"\n\tThe total cost is : Rs.{total_amt}")

			# Update order_amount. 
			cursor.execute('''UPDATE OrderDetails SET order_amount=? 
						WHERE order_id=?''',(total_amt,self.orderId))
			
			
			conn.commit()

			cursor.close()
				

			confirm = int(input("\nMake the payment & Confirm the order [1 -ok/0-cancel] : "))

			if confirm==1:
				customer_obj.updateStock_after_orderConfirmation(order_items,self.userId,self.orderId)
				customer_obj.generate_invoice(order_items,total_amt,self.orderId,self.userId)
				customer_obj.order_confirmation(self.userId)
				customer_obj.print_invoice()

			elif confirm==0:
				customer_obj.updateOrder_amount_afterOrderCancellation(self.userId,self.orderId)
				customer_obj.deleteItems_CancelledOrder(self.orderId)
				customer_obj.order_cancellation(self.userId)
			else:
				print("Invalid option.")
				exit()
			
		except Exception as e:
			print(f"Error at customer_place_order: {repr(e)}")
		
							






# -------------------------------------------------------------------------------------------------------------------

	# Method to access customer operations.

	def customerOperations(self,userId):
		conn = sqlite3.connect("menu_system_mgmt.db")
		cursor = conn.cursor()
		self.userId = userId
		
		try:
			cus_obj = Customer_Operations()

			while True:
				print("\n------------- Customer Related Operations -----------")
				print("\n\n 1.View menu \n 2.Place Order \n 3.Exit")
				choice = int(input("\nEnter your choice : "))
				if choice == 1:
					menu_obj = MenuRelated()

					role = menu_obj.identify_my_role(self.userId)

					ch='y'
					if role==1:

						while ch=='y':
							print("\n ------ Menu display Options ------")
							print("\n 1.Display full menu \n 2.Display special dishes\n 3.Display menu based on category\n 4.Back to Customer Operations\n")
							opt = int(input("\nEnter your choice : "))
							
							if opt==1:
								menu_obj.display_full_menuDetails(role)
							elif opt==2:
								menu_obj.display_special_menuDishes(role)
							elif opt==3:
								cat_Id = int(input("Choose category [1-Veg/2-Non-Veg/3-Beverage/4-Dessert]: "))
								menu_obj.display_menuDishes_CategoryWise(cat_Id,role)

								ch = input("\nDo you want to see menu details? y/n : ").lower()
								if ch!='y':
									break
							elif opt==4:
								
								cus_obj.customerOperations(self.userId)
								break
								
					

				elif choice == 2:
					ready_to_order = input("Are you ready to order? [y/n] : ").strip().lower()
					

					if ready_to_order=='y':
						
						order_id = cus_obj.customer_ready_toOrder(self.userId)

						if order_id!=0:
							cus_obj.customer_place_order(self.userId,order_id)
						else:
							print(f"Application out of order.")		
					
				elif choice == 3:
					print("Exited successfully")
					exit()
				else:
					print("Invalid choice.")

		except Exception as e:
			print(f"Error at customerOperations - {repr(e)}")
