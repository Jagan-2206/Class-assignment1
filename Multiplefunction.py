class Multiplefuctions():
    def oddeven():
        Num=int(input("Enter a number:"))
        if Num%2==0:
            print(Num,"is Even Number")
        else:
            print(Num, "is odd Number")
            
    def weight():
        num=int(input("Enter your BMI inder:"))
        if(num>29.9):
            print("very Over weight")
        elif(num<=29.9 and num>=25.0):
            print("over wight")
        elif(num<24.9 and num>18.5):
            print("Healthy")
        else:
            print("Under weight")
            return weight
    def Addition():
        Num1=int(input("Enter Number 1:"))
        Num2=int(input("Enter Number 2:"))
        print("Num1=",Num1)
        print("Num2=",Num2)
        print("Add=",Num1+Num2)  
   
    def Gendercheck():
        Gender=input("Enter Gender:").strip().lower()
        Age=int(input("Enter your age:"))
        if Gender=="male":
            if Age>=21:
                print("eligible")
            elif Age<21:
                print("not eligible")            
        elif Gender=="female":
            if Age>=18:
                print("eligible")            
            else:
                print("not eligible")           
        else:
            print("Invalid")
    
