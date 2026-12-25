
menuitem={"burger":100,"coffe":60,"colddrink":20,"pizza":280}
orderitem={} #waiter dictionary to record the order


def menudisplay():
    for item in menuitem.items(): # ==> [ ("burger", 100), ("coffee", 60) ]
        print(f"Menu Item:{item[0]} and Price:{item[1]}")

def order_add():
    user_item=input("Enter the name of the item that you want:").lower()
    print(user_item)  #user ne kya order diya


    
    if user_item in menuitem:
        user_quantity=int(input("Enter Quantity:"))
        print("Quantity:", user_quantity)      #user nah kitna order kia

        if user_quantity > 0: # Quantity can't be zero
            # updating the order list or insert the new order items in dictionary

             if user_item not in orderitem:
                orderitem[ user_item  ] = user_quantity    # order info
             else:
                orderitem[ user_item] += user_quantity
             print(orderitem)
#order_add()
#menudisplay()         