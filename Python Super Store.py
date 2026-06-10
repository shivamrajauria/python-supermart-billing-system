#Python Super Store program:
while True:

    total_bill = 0
    item_count = 0
    customer_name=input("customer name = ")
    customer_id = int(input("Enter customer phone number= "))
    print("---- ",customer_name," ----")
    #MySQL:
    import mysql.connector
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="9548372155",
        database="Python_Super_store")
    cursor = conn.cursor()
    while True:
        item=input("enter item name=")
#for break the shopping:
        if item == "done":
            print("Your Total Bill =", total_bill)
            print("Total items Purchased =", item_count) 
            print("""Thank you for visiting Python Super Mart. Have a nice day. Thank you.""")
            break
#apple:
        elif item=="apple":
            quantity = float(input("Enter quantity in kg: "))
            item_count = item_count +1
            item_price=100
            discount=10
    
#banana:
        elif item=="banana":
            quantity = float(input("Enter quantity in kg: "))
            item_count = item_count +1
            item_price=40
            discount=12
#mango:
        elif item=="mango":
            quantity = float(input("Enter quantity in kg: "))
            item_count = item_count +1
            item_price=50
            discount=5
#grapes:
        elif item=="grapes":
            quantity = float(input("Enter quantity in kg: "))
            item_count = item_count +1
            item_price=80
            discount=12
#orange:
        elif item=="orange":
            quantity = float(input("Enter quantity in kg: "))
            item_count = item_count +1
            item_price=120
            discount=5
#watermelon:
        elif item=="watermelon":
            quantity = float(input("Enter quantity in kg: "))
            item_count = item_count +1
            item_price=30
            discount=5
#papaya:
        elif item=="papaya":
            quantity = float(input("Enter quantity in kg: "))
            item_count = item_count +1
            item_price=70
            discount=10
#Onion:
        elif item=="onion":
            quantity = float(input("Enter quantity in kg: "))
            item_count = item_count +1
            item_price=50
            discount=10
    
#patato:
        elif item=="patato":
            quantity = float(input("Enter quantity in kg: "))
            item_count = item_count +1
            item_price=20
            discount=10
#leafy green:
        elif item=="leafy green":
            quantity = float(input("Enter quantity in kg: "))
            item_count = item_count +1
            item_price=60
            discount=5
#carrot:
        elif item=="carrot":
            quantity = float(input("Enter quantity in kg: "))
            item_count = item_count +1
            item_price=40
            discount=10
#garlic:
        elif item=="garlic":
            quantity = float(input("Enter quantity in kg: "))
            item_count = item_count +1
            item_price=45
            discount=12
#capsicum:
        elif item=="capsicum":
            quantity = float(input("Enter quantity in kg: "))
            item_count = item_count +1
            item_price=50
            discount=6
#wheat flour:
        elif item=="pomegrante":
            quantity = float(input("Enter quantity in kg: "))
            item_count = item_count +1
            item_price=45
            discount=12
#rice:
        elif item=="rice":
            quantity = float(input("Enter quantity in kg: "))
            item_count = item_count +1
            item_price=95
            discount=5
#toor dal:
        elif item=="toor dal":
            quantity = float(input("Enter quantity in kg: "))
            item_count = item_count +1
            item_price=150
            discount=10
#sunflower oil:
        elif item=="cherry":
            quantity = float(input("Enter quantity in kg: "))
            item_count = item_count +1
            item_price=200
            discount=20
#sugar:
        elif item=="sugar":
            quantity = float(input("Enter quantity in kg: "))
            item_count = item_count +1
            item_price=60
            discount=15
#milk:
        elif item=="milk":
            quantity = float(input("Enter quantity in litter: "))
            item_count = item_count +1
            item_price=75
            discount=20
#egg:
        elif item=="egg":
            quantity = float(input("Enter quantity in pics: "))
            item_count = item_count +1
            item_price=10
            discount=30
#out of stock:
        else:
            print("sorry This item is not found")
            print("----------------------")
            continue
        # Discount Calculation
        final_price = quantity * (item_price - (item_price * discount / 100)) 
        # Bill Print
        print("----------------------")
        print("Rate :", "\u20B9",item_price)
        print("Discount :", discount, "%")
        print("Final Price :", final_price)
        print("----------------------")
        sql = """
INSERT INTO customer_detail
(customer_id, customer_name, item_name, item_price, bill_date)
VALUES (%s, %s, %s, %s, NOW())
"""
        values = (
            customer_id,
            customer_name,
            item,
            final_price)
        cursor.execute(sql, values)
        conn.commit()

        total_bill = total_bill + final_price
        total_item = (item + item)
    
