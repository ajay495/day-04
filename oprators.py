'''a=20
b=10
print("add :",a+b)
print("sub :",a-b)
print("mul :",a*b)
print("div :",a/b)
print("flor div :",a//b)
print("squ :",a**b)
print("mod :",a%b)
#---------------------------------------------------
a=float(input("Enter The First Number :"))
b=float(input("Enter The Second Number :" ))
print("add :",a+b)
print("sub :",a-b)
print("mul :",a*b)
print("div :",a/b)
print("flor div :",a//b)
print("squ :",a**b)
print("mod :",a%b)
a=20
b=10
print(a==b)
print(a>b)
print(a<b)
print(a>=b)
print(a<=b)
print(a!=b)'''

#------------------------------------------------------------------------------------------

'''age=int(input("Enter Your Age"))
if(age=>18):
    print("Eligible For Vote")
else:
    print("Not Eligible")'''
#------------------------------------------------------------------------------------------

#logical
#AND
'''print(True and True)
print(True and False)
print(False and False)
#OR
print(True or True)
print(True or False)
print(False or False)
#NOT
print(not True)
print(not False)'''
#------------------------------------------------------------------------------------------
'''age= int(input("Enter Your Age"))
gen= input("Enter Your Gender")
if (gen=='male' or gen=='MALE'):
    if(age>=21):
        print("You Are Eligible To Marrige")
    elif(age<21):
        print("Your Are Not Eligible To Marrige")
    else:
        print('enter valid age')
elif(gen=='female' or gen=='FEMALE'):
    if(age>=18):
        print("You Are Eligible To Marrige")
    elif(age<18):
        print("You Are Not Eligible To Marrige")
    else:
        print('enter valid age')
else:
    print("Enter Valid Gender")'''
#------------------------------------------------------------------------------------

'''marks=int(input("Enter Your Marks"))
if marks>=80 and marks<100 :
    print("passed with A++ grade")
elif marks>=70 and marks<80 :
    print("passed with A grade")
elif marks>=60 and marks<70 :
    print("passed with B++ grade")
elif marks>=45 and marks<60 :
    print("passed with B grade")
elif marks>=35 and marks<45 :
    print("passed with C grade")
else :
    print("failed")'''
#-----------------------------------------------------------------------------------------

num=int(input("Enter A Number :"))
if num%2==0:
    print("This Is Even Number")
else:
    print("This Is The Odd Number")
