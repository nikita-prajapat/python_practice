#variable-length arguments (*args) 
def total_marks(*subject):
    print(subject)
total_marks(10,20,30)
total_marks(20,30)
total_marks()

#this type of variable can only be passed based on position
#args is used for multiple positional arguments