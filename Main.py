from db import get_connection

def add_customer():
    conn = get_connection()
    cur = conn.cursor()
    
    name = input("Enter Customer name : ")
    email = input ("Enter Email : ")
    
    cur.execute(
    """
    insert into customers(name,email)
    values(%s,%s)
    """,
    (name,email)
    )
    
    conn.commit()
    print("Customer Added Successfully")
    
    cur.close()
    conn.close()
    
def view_customer():
    conn = get_connection()
    cur = conn.cursor()
    
    cur.execute("Select * from customers")
    
    rows = cur.fetchall()
    
    print("\n ----Customers----")
    
    for row in rows:
        print(row)
        
    cur.close()
    conn.close()
    
def add_product():
    conn = get_connection()
    cur = conn.cursor()

    product_name = input("Enter Product Name: ")
    price = float(input("Enter Price: "))
    stock = int(input("Enter Stock: "))

    cur.execute(
        """
        INSERT INTO products(product_name, price, stock)
        VALUES(%s, %s, %s)
        """,
        (product_name, price, stock)
    )
    conn.commit()
    print("Product Added Successfully")

    cur.close()
    conn.close()
    
def view_products():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM products")

    rows = cur.fetchall()

    print("\n===== PRODUCTS =====")
    for row in rows:
        print(row)

    cur.close()
    conn.close()
    
def update_stock():
    conn = get_connection()
    cur = conn.cursor()
    
    product_id = int(input("Enter product id : "))
    new_stock = int(input("Enter new Stock : "))
    
    cur.execute(
    """
    update products 
    SET stock = %s
    where product_id = %s
    """,
    (new_stock,product_id)
    )
    conn.commit()
    print("Stock updated Successfully")
    
    cur.close()
    conn.close()

def place_order():
    conn = get_connection()
    cur = conn.cursor()

    customer_id = int(input("Enter Customer ID: "))
    product_id = int(input("Enter Product ID: "))
    quantity = int(input("Enter Quantity: "))

    cur.execute(
        "SELECT price, stock FROM products WHERE product_id = %s",
        (product_id,)
    )
    product = cur.fetchone()

    if not product:
        print("Product Not Found")
        cur.close()
        conn.close()
        return

    price, stock = product

    if quantity > stock:
        print("Insufficient Stock")
        cur.close()
        conn.close()
        return

    cur.execute(
        """
        INSERT INTO orders(customer_id)
        VALUES(%s)
        RETURNING order_id
        """,
        (customer_id,)
    )

    order_id = cur.fetchone()[0]

    cur.execute(
        """
        INSERT INTO order_items(order_id, product_id, quantity)
        VALUES(%s,%s,%s)
        """,
        (order_id, product_id, quantity)
    )

    cur.execute(
        """
        UPDATE products
        SET stock = stock - %s
        WHERE product_id = %s
        """,
        (quantity, product_id)
    )

    conn.commit()

    print("Order Placed Successfully")
    print("Order ID:", order_id)
    print("Total Amount:", quantity * price)

    cur.close()
    conn.close()
    
def view_orders():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            o.order_id,
            c.name,
            p.product_name,
            oi.quantity,
            p.price,
            (oi.quantity * p.price) AS total
        FROM orders o
        JOIN customers c
            ON o.customer_id = c.customer_id
        JOIN order_items oi
            ON o.order_id = oi.order_id
        JOIN products p
            ON oi.product_id = p.product_id
        ORDER BY o.order_id
    """)

    rows = cur.fetchall()

    print("\n===== ORDERS =====")

    for row in rows:
        print(
            f"Order ID: {row[0]}, "
            f"Customer: {row[1]}, "
            f"Product: {row[2]}, "
            f"Qty: {row[3]}, "
            f"Price: {row[4]}, "
            f"Total: {row[5]}"
        )

    cur.close()
    conn.close()
def delet_product():
    conn = get_connection()
    cur = conn.cursor()
    
    product_id = int(input("Enter Product id : "))
    
    cur.execute(
    """
    DELETE FROM products
    WHERE product_id = %s
    """,
    (product_id,)
    )
    
    conn.commit()
    print("product Deleted Successfully")
    
    cur.close()
    conn.close()
    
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
        add_customer()
    elif choice == "2":
        view_customer()
    elif choice == "3":
        add_product()
    elif choice == "4":
        view_products()
    elif choice == "5":
        update_stock()
    elif choice == "6":
        delet_product()
    elif choice == "7":
        place_order()
    elif choice == "8":
        view_orders()
    elif choice == "9":
        break
    else:
        print("Invalid Choice")
            
        
    