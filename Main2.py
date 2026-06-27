from db import get_connection
from functools import wraps

def log_opration(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        print(f"\n Executing : {func.__name__}")
        result = func(*args,**kwargs)
        print(f"Finished : {func.__name__}")
        return result
    return wrapper


class CustomerManager:
    
    
    @log_opration
    def add_customer(self):
        conn = get_connection()
        cur = conn.cursor()
        
        name = input("Enter name : ")
        email = input("Enter Email : ")
        
        cur.execute (""" INSERT INTO CUSTOMERS (name,email) values (%s,%s)""",(name,email))
        
        conn.commit()
        cur.close()
        conn.close()
        
        print("Customer Added Successfully")
        
    
    def customer_generator(self,rows):
        for row in rows:
            yield row
        
    @log_opration
    def view_customer(self):
        conn = get_connection()
        cur = conn.cursor()
        
        cur.execute(""" SELECT * FROM CUSTOMERS """)
        
        rows = cur.fetchall()
        
        print("---CUSTOMERS---")
        
        for customer in self.customer_generator(rows):
            print(customer)
            
        cur.close()    
        conn.close()
        
class ProductManager:
    
    @log_opration
    def add_product(self):
        conn = get_connection()
        cur = conn.cursor()
        
        product_name = input("Enter Product name : ")
        price = float(input("Enter price : "))
        stock = int(input("Enter Stock : "))
        
        cur.execute(""" INSERT INTO Products (product_name,price,stock) VALUES (%s,%s,%s) """,(product_name,price,stock))
        conn.commit()
        print("Product Added Successfully")
        
        cur.close()
        conn.close()
        
    def product_generator(self,rows):
        for row in rows:
            yield row
        
    @log_opration
    def view_products(self):
        conn = get_connection()
        cur = conn.cursor()
        
        cur.execute("SELECT * FROM Products")
        
        rows = cur.fetchall()
        
        print("---PRODUCTS---")
        
        for Product in self.product_generator(rows):
            print(Product)
            
        cur.close()    
        conn.close()
        
    @log_opration
    def update_stock(self):
        conn = get_connection()
        cur = conn.cursor()
        
        product_id = int(input("Enter Product id : "))
        new_stock = int(input("Enter new stock : "))
        
        cur.execute("""UPDATE PRODUCTS SET stock = %s WHERE product_id = %s""",(new_stock,product_id))
        conn.commit()
        print("Stock Update Successfully")
        
        cur.close()
        conn.close()
    
    @log_opration
    def delet_product(self):
        conn = get_connection()
        cur = conn.cursor()
        
        product_id = int(input("Enter Product id : "))
        
        cur.execute("""DELETE FROM PRODUCTS WHERE product_id = %s""",(product_id,))
        
        conn.commit()
        print("Product Deleted Successfully")
        
        cur.close()
        conn.close()
        
class Orders:
    @log_opration
    def place_order(self):
        conn = get_connection()
        cur = conn.cursor()
        
        customer_id = int(input("Enter Customer Id : "))
        product_id = int(input("Enter Product Id : "))
        quantity = int(input("Enter Quantity : "))
        
        cur.execute("""SELECT PRICE ,STOCK FROM PRODUCTS WHERE product_id = %s""",(product_id,))
        
        product = cur.fetchone()
        
        if not product:
            print("Product Not Found ")
            cur.close()
            conn.close()
            return
        
        price,stock = product
        
        if quantity > stock:
            print("Insufficent Stock")
            cur.close()
            conn.close()
            return
        
        cur.execute(""" INSERT INTO ORDERS(customer_id)VALUES(%s)RETURNING order_id """,(customer_id,))
        
        order_id = cur.fetchone()[0]
        
        cur.execute("""INSERT INTO order_items(order_id,product_id,quantity)VALUES(%s,%s,%s)""",(order_id,product_id,quantity))
        
        cur.execute("""UPDATE PRODUCTS SET stock = stock - %s WHERE product_id = %s""",(quantity,product_id))
        
        conn.commit()
        
        print("Order Placed Successfully")
        print("Order ID : ",order_id)
        print("Total Amount : ",quantity*price)
        
        cur.close()
        conn.close()
        
    def order_generator(self,rows):
        for row in rows:
            yield(
                f"Order ID : {row[0]},"
                f"Customer: {row[1]}, "
                f"Product: {row[2]}, "
                f"Qty: {row[3]}, "
                f"Price: {row[4]}, "
                f"Total: {row[5]}"
            )
        
    @log_opration
    def view_order(self):
        conn = get_connection()
        cur = conn.cursor()
        
        cur.execute("""SELECT o.order_id,c.name,p.product_name,oi.quantity,p.price,(oi.quantity * p.price)AS total FROM orders o JOIN customers c ON o.customer_id = c.customer_id JOIN order_items oi ON o.order_id = oi.order_id JOIN products p ON oi.product_id = p.product_id ORDER BY o.order_id""")
        
        rows = cur.fetchall()
        
        print("\n ----ORDERS----")
        
        for order in self.order_generator(rows):
            print( order)
            
        cur.close()
        conn.close()

customer = CustomerManager()
product = ProductManager()
order = Orders()
        
while True:
    print("\n1. Add Customer")
    print("2. View Customers")
    print("3. Add Product")
    print("4. View Products")
    print("5. Update Stock")
    print("6. Delete Product")
    print("7. Place Order")
    print("8. View Orders")
    print("9. Exit")

    choice = input("Enter Choice: ") 

    if choice == "1":
        customer.add_customer()
    elif choice == "2":
        customer.view_customer()
    elif choice == "3":
        product.add_product()
    elif choice == "4":
        product.view_products()
    elif choice == "5":
        product.update_stock()
    elif choice == "6":
        product.delet_product()
    elif choice == "7":
        order.place_order()
    elif choice == "8":
        order.view_order()
    elif choice == "9":
        break
    else:
        print("Invalid Choice")
            