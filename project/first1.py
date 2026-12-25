import streamlit as st
import functionorder as fun
st.title("🍽️RESTAURANT BILLING SYSTEM")
st.markdown("<h1 style='text-align: center;'>Restaurant Menu</h1>", unsafe_allow_html=True)
st.subheader("Menu Items")


@st.dialog("Success")
def success_message():
    st.success("Order Added Successfully!")

for item in fun.menuitem.items(): # ==> [ ("burger", 100), ("coffee", 60) ]
        col1, col2 = st.columns(2)

        with col1:
                st.write(f"{item[0]}")

        with col2:
                st.write(f"₹{item[1]}")


customer_name=st.text_input("Enter Your Name")
user_item=st.text_input("Enter the name of the item that you want").lower() 
item_available = user_item in fun.menuitem

if user_item:
        if item_available:
                st.success("Item is Available")
        else:
                st.error("Item is not Available")
       
user_quantity=st.number_input("Enter Quantity:")
if st.button("ADD ORDER"):

        if not item_available:
                st.error("Quantity cannot be entered. Item is not available!")
        elif user_quantity < 0:
                st.error("Please Enter Valid Quantity")
        else:
                if user_item not in fun.orderitem:
                        fun.orderitem[user_item] = user_quantity
                        success_message()
                else:
                        fun.orderitem[user_item] += user_quantity 
                        success_message()
                

with st.container(border=True):
    for item, quantity in fun.orderitem.items():
        st.write(f"🍽️ {item}")
        st.write(f"Quantity: {quantity}")


if st.button("Generate Bill"):
        if not fun.orderitem:
            st.warning("Please Add Item First")
        else:
                total=0
                for item,quantity in fun.orderitem.items():
                        price = fun.menuitem[item]
                        total=price*quantity
                st.success(f"Total Bill: ₹{total}")
if st.button("Refresh"):
        fun.orderitem.clear()#clear current customers order
        st.rerun()


       
                


        


