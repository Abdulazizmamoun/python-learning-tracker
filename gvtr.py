
class member():
 def __init__(self,name,age,Learning_field,Python_confidence,Topics):
      self.name=name
      self.age=age
      self.Learning_field=Learning_field
      self.Python_confidence=Python_confidence
      self.Topics=Topics
 def toString(self):
    return f"name : {self.name},age : {self.age} ,Learning_field : {self.Learning_field},python_confidence:{self.Python_confidence},Topics:{self.Topics}"     
while True :
 print("PYTHON LEARNING TRACKER")
 print("1. Add member\t2. View members")
 print("3. Save report\t 4. Exit")

 choose = input("Choose an option: ")
 if choose =="1":
  name =input("name: ")   
  age =input("age: ")
  Learning_field =input("Learning_field: ")
  Python_confidence =int(input("Python_confidence (0 - 100): "))
  Topic1=input("Topic 1:")
  Topic2=input("Topic 2:")
  Topic3=input("Topic 3:")
  Topics = [Topic1,Topic2,Topic3]
  student=member(name,age,Learning_field,Python_confidence,Topics)
  if Python_confidence >= 80:
   print("Great progress! ")
  elif Python_confidence <= 79 and Python_confidence >=50:
     print("Good start, keep practicing!")
  elif Python_confidence <= 49 and Python_confidence >=0:
     print("Keep learning, you will improve!")
  else:
     print("The data you entered is incorrect. Please enter the correct data.")   
  print("Member added successfully.") 

 elif choose=="2":
   print("---Member 1---")
   print(student.toString())
   pass
 elif choose =="3":
    if not student:
      print("Cannot save report: no members registered yet.")
    else:
      print("Report saved: learning_report.txt")  
 elif choose =="4":
   print("Goodbye!")
   break
 else:
   print("Invalid option. Please choose 1, 2, 3, or 4.")