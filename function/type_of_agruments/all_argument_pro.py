def studentDetails(name,rollno,course="Data Engineering",*subjects,city,**otherdetails):
    print("Name:",name)
    print("RollNo:",rollno)
    print("Course:",course)
    print("City:",city)
    print("Subjects:",subjects)
    print("OtherDetails:",otherdetails)
studentDetails("Nikita",101,"Data Engineering","Python","SQL","Linux","AWS","Git",city="Jaipur",Age=22,College="MLSU",Exprience="Fresher",Qualification="BCA")
studentDetails("Suhani",102,"Data Science","Python","SQL","Linux","Machine Learning","Generative AI",city="Udaipur",Age=23,College="MLSU",Experience="Fresher",Qualification="BCA")