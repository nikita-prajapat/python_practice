"""
# 1st case
def studentdetails(id,name,fee,*marks):
    print( f"ID:{id} name:{name} fee{fee}")          
    print(marks)
studentdetails(10,20,30,id=199,name="nikita",fee=900)
 #here id=10,name=20,fee=30 so rest of value assign again

# This program gives error because we pass values to the same arguments
# in both positional and keyword forms.
# Here, id, name and fee get values twice.
# Python does not allow multiple values for the same argument.
"""

#2nd case here the solution of 1st case
def studentdetails(*marks,id,name,fee):
    print(f"ID:{id} NAME:{name} FEE:{fee}")
    print(marks)
studentdetails(10,20,30,id=101,name="nikita",fee=900)
"""
so this is the solution of 1st case 
here variable-lenght(*args) argument will always
place at the first,so it stores all multiple arguments in tuple
"""
