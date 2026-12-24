def employee_management(Name,Emp_id,Salary=20000,Department="IT",*Skills,**Details):
    print("\n--------Employee Details--------")
    # Employee Information
    print(f"Name:{Name} Emp_id:{Emp_id} Salary:{Salary} Department:{Department}")
    print(Skills)
    print(Details)

    #Salary Condition
    bonus=0
    if(Salary>=5000):
        bonus=Salary*0.20
    elif(Salary>=3000):
        bonus=Salary*0.10
    else:
        bonus=Salary*0.05
    Final_Salary=Salary+bonus
    print("Bonus:",bonus)
    print("Final_Salary:",Final_Salary)

    # Skills Analysis
    print("------Skills Analysis------")
    skill_list=list(Skills)
    print("All Skills:",skill_list)
    print("total Skills:",len(skill_list))

    if("Python" in skill_list):
        print("Python Developer")
    else:
        print("Other Developer")


    #Additional Details
    print("-------Additional Details-------")
    for key,value in Details.items():
        print(key,":",value)
        experience=Details.get("experience",0)

        if(experience>=2):
            print("Experience Employee")
        else:
            print("Fresher")

    #List Logic
    marks=[85,67,92,45,76,30,95]
    print("---Marks Analysis----")

    print("Marks:",marks)
    print("Highest Marks:",max(marks))
    print("Lowest Marks:",min(marks))

    # List comprhension
    greater_marks=[i for i in marks if i > 60]
    print("Marks Greater Than 60:",greater_marks)
    print("sum:",sum(marks))
    print("Average Marks:",sum(marks)/len(marks))

employee_management("Nikita",105,60000,"Data Engineering","Python","SQL","AWS","Linux",experience=3,city="Jaipur",Qualification="BCA")