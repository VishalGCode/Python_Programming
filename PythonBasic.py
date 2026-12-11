# Q1. TAKE 2 VARIABLES AND SWAP THEM WITHOUT THE USE OF THIRD VARIABLE
a=int (input("Enter the first number =  "))
b=int (input("Enter the second number =  "))
a=a+b
b=a-b
a=a-b
print(a)
print(b)


# Q2. CHECK IF THE NUMBER IS EVEN OR POSITIVE
a=int (input("Enter the Num =  "))
if(a%2==0 and a>=0):
    print("EVEN AND +VE")
else:
    print("IT MAYBE ODD NUMBER OR -VE NUMBER")


# Q3. TAKE A NUMBER AND PRINT VALID IF IT IS BETWEEN 1 AND 10
a=int (input("Enter the number =  "))
if(a>1 and a<10):
    print("VALID")
else:
    print("NOT VALID")


# Q4. CHECK IF THE NUMBER IS DIVISIBLE BY 2 OR 5 BY USING OR OPERATOR
a=int (input("enter the num.=  "))
if(a%2==0 or a%5==0):
    print("YES DIVISIBLE")
else:
    print("NOT DIVISIBLE")


# Q5. CHECK IF THE PERSON IS ELIGIBLE TO VOTE OR NOT 
a=int (input("Enter the age =  "))
b= input("Is your country is India (y/n): ")
if(a>17 and b=='y'):
    print("YES ELIGIBLE")
else:
    print("NOT ELIGIBLE")


# Q6. CHECK IF THE NUMBER IS GREATER THAN 50 OR NOT
a=int (input("Enter the Num =  "))
if(a>50):
    print("GREATER THAN 50")
else:
    print("NOT GREATER THAN 50")


# Q7. CHECK IF THE EMAIL HAS @ SYMBOL
a = input("Enter the Email: ")
if('@' in a):
    print("ITS THERE")
else:
    print("NOT THERE")


# Q8. TAKE 2 NUMBERS AND PRINT THE GREATER ONE
a= int (input("Enter the num1: "))
b= int (input("Enter the num2: "))
if(a>b):
    print("A IS GREATER: ")
else:
    print("B IS GREATER: ")


# Q9. CHECK IF THE stirng HAS MORE THAN 5 CHARACTERS
a= input("Enter the num.: ")
if (len(a) > 5):
    print("yes")
else:
    print("no")


# Q10. CHECK ALL THE LOGICAL OPERATORS
a= int(input("Enter the num: "))
b= int(input("Enter the num: "))

print(a == b)
print(a!= b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)

# Q11. PRINT THE NAME AND AGE OF YOUR FRIEND USING F-STRING
name = "radhika"
age = 25
print(f"My friend name is {name} and she is {age} years old.")


# Q12. PRINT THE ID OF A VARIABLE
b = (10,20,30)
a=10
print(id(b))
print(id(b))


# Q13. CHECK IF THE CHARACTER IS VOWEL OR NOT
ch=(input("ENTER THE CHARACTER"))
if(ch=='a' or ch=='e' or ch=='i' or ch=='o' or ch=='u' or ch=='A' or ch=='E' or ch=='U' or ch=='I'):
    print("VOWEL")
else:
    print("NOT VOWEL")
    

# Q14. CHECK IF THE STRING CONTAINS AI
str=input("ENTER THE STRING")
if("AI" in str):
    print("VALID")
else:
    print("NOT VALID")


# Q15. FIND THE AVERAGE OF THE THREE NUMBERS
a=10
b=14
c=34
print((a+b+c)/2)


# Q16. FIND THE LOGICAL BIT OPERATORS
a=10
b=4
print(a & b)
print(a | b)
print(a ^ b)


# Q17. CONVERT THE CELSIUS INTO FARENHEIGHT
a=float(input("ENTER THE CELSIUS"))
print(((9*a)/5)+32)


# Q18. ENTER THE PASSWORD
password=(input("Enter the password:"))
if(len(password)>=6 and any(ch.isdigit() for ch in password) and not(" " in password)):
    print("Valid Password")
else:
    print("Invalid Password")


# Q19. CHECK IF THE LOAN IS APPROVED OR NOT
a=int(input("Enter the loan amount:"))
b=int(input("Enter the annual salery:"))
if(a>=2000000):
    if(b>=500000):
        print("The loan is approved")
    else:
        print("The loan is not approved")
else:
    print("Try next time")   


# Q20. CHECK IF THE YEAR IS LEAP YEAR OR NOT
year=int(input("Enter the year:"))
if(year%4==0 and year%100!=0 or year%400==0):
    print("LEAP YEAR")
else:
    print("NOT A LEAP YEAR")


# Q21. PRINT THE GRADE OF THE STUDENT
a=int(input("Enter the marks: "))
if(a>90):
    print("GRADE A")
elif(a>80):
    print("GRADE B")
elif(a>70):
    print("GRADE C")
elif(a>60):
    print(" GRADE D")
elif(a>50):
    print("GRADE E")
else:
    print("Fail")


# Q22. PRINT THE TRAFFIC LIGHT RULE
a= (input("Enter the traffic light color: "))
if(a=="Red"):
    print("STOP")
elif(a=="Yellow"):
    print("READY")
elif(a=="Green"):
    print("GO")
else:
    print("INVALID INPUT")


# Q23. CHECK IF THE LOAN IS APPROVED OR NOT
a=int(input("Enter the age:"))
b=int(input("Enter the annual salery:"))
c=int(input("Enter the credit score:"))
if(a>=21):
    if(b>=75000):
        if(c>=700):
            print("The loan is approved")
        else:
            print("The loan is not approved: credit score too low")
    else:
        print("The loan is not approved: salery too low")
else:
    print("The loan is not approved: age less than 21")


# Q24.CHECK IF THE STUDENT IS ELIGIBLE FOR JOB OR NOT
a=int(input("Enter the age:"))
b=int(input("Enter the experience:"))
c=(input("Enter the degree:"))
if(a>=21):
    if(b>=2):
        if(c>=1):
            print("The student is eligible for job")
            if(c==b):
                print("The student is eligible for job: Btech degree")
            else:
                print("The student is eligible for job: Mtech degree")
        else:
            print("The student is not eligible for job: degree not valid")
    else:
        print("The student is not eligible for job: experience too low")


# Q25. CALCULATE THE MOVIE TICKET PRICE BASED ON THE FOLLOWING COMDITIONS:
# 1. IF THE SHOW TIME IS IS IN THE MORNING THE BASE ORICE IS 100 OTHERWISE IT IS 150
# 2. IF THE PERSON IS A PSIT STUDENT THEN HE GETS A 20% DISCOUNT
a=input("Enter the show time (morning/evening): ")
b=input("Are you a PSIT student? (yes/no): ")
if(a=="morning"):
    if(b=="yes"):
        print("The ticket price is: 100 and you got a 20% discount")
    else:
        print("The ticket price is: 100")
else:
    if(b=="yes"):
        print("The ticket price is: 150 and you got a 20% discount")
    else:
        print("The ticket price is: 150")

# Q26. PRINT THE STAR PATTERN PYRAMIND
n=5
for i in range(n):
    for j in range(i+1):
        print("*",end="")
    print()

# Q27. PRINT THE REVERSE STAR PATTERN
n=5
for i in range(n,0,-1):
    for j in range(i):
        print("*",end="")
    print()

# Q28. PRINT THE NUMBER PATTERN
n=5
for i in range(n):
    for j in range(i+1):
        print(j+1,end="")
    print()


# Q29. COUNT THE NUMBER OF VOWELS IN A STRING
a=input("Enter the string: ")
count=0
print((a.count("a"))+(a.count("e"))+(a.count("i"))+(a.count("o"))+(a.count("u"))+(a.count("A"))+(a.count("E"))+(a.count("I"))+(a.count("O"))+(a.count("U")))


# Q30. REVERSE A STRING WITHOUT USING THE REVERSE FUNCTION
a=input("Enter the string: ")
b=""
for i in a:
    b=i+b
print("The reverse string is: ",b)


# Q31. REPLACE ALL SPACES IN A STRING WITH UNDERSCORE
a=input("Enter the string: ")
b=""
for i in a:
    if(i==" "):
        b=b+"_"
    else:
        b=b+i
print("The string with underscores is: ",b)


# Q32. CONVERT FIRST LETTER OF EACH WORD IN A STRING TO UPPERCASE
a=input("Enter the string: ")
b=a.split(" ")
c=""
for i in b:
    c=c+i.capitalize()+" "
print("The string with capitalized words is: ",c)

# Q33. FIND ALL THE SUBSTRINGS OF A GIVEN STRING
a=input("Enter the string: ")
b=len(a)
for i in range(b):
    for j in range(i+1,b+1):
        print(a[i:j])


# Q34. FIND THE LONGEST WORD IN A STRING
a=input("Enter the string: ")
b=a.split(" ")
c=""
d=0
for i in b:
    if(len(i)>d):
        d=len(i)
        c=i
print("The longest word in the string is: ",c)


# Q35. COUNT THE NUMBER OF UPPERCASES AND LOWERCASES AND DIGITS AND SPECIAL CHARACTERS IN A STRING
a=input("Enter the string: ")
upper=0
lower=0
digit=0
special=0
for i in a:
    if(i.isupper()):
        upper=upper+1
    elif(i.islower()):
        lower=lower+1
    elif(i.isdigit()):
        digit=digit+1
    else:
        special=special+1
print("The number of uppercases in the string is: ",upper)
print("The number of lowercases in the string is: ",lower)
print("The number of digits in the string is: ",digit)
print("The number of special characters in the string is: ",special)


# Q36. PROGRAM THAT REMOVE LEADING AND TRAILING SPACES FROM THE USERS INPUT STRING
a=input("Enter the string: ")
b=a.strip()
print("The string after removing leading and trailing spaces is: ", b)


# Q37. REVERSE A LIST WITHOUT USING THE REVERSE FUNCTION
a = [1, 2, 3, 4, 5]
b = []
for i in a:
    b.insert(0, i)
print("The reversed list is: ", b)

# Q38. CREATE A LIST TO REMOVE LAST ELEMENT
a = [1, 2, 3, 4, 5]
if len(a) > 0:
    a.pop()
print("The list after removing the last element is: ", a)

# Q39. WAP TO SORT THE LIST IN DESCENDING ORDER
a = [5, 3, 1, 4, 2]
a.sort()
b = []
for i in a:
    b.insert(0, i)
print("The descending list is: ", b)
      

# Q40. COUNT THE NUMBER OF TIMES THE ELEMENT OCCURS IN A LIST
a = [1, 2, 3, 1, 2, 1]
print(a.count(1))


# Q41. REMOVE DUPLICATE ELEMENTS FROM A LIST AND PRINT NEW ONE
a = [1, 2, 3, 1, 2, 1]
b = []
for i in a:
    if i not in b:
        b.append(i)
print("The list after removing duplicates is: ", b)


# Q42. YOU HAVE A LIST ("BANANA", "APPLE", "ORANGE", "GRAPES") AND SORT BY EACH WORD LENGTH
a = ["BANANA", "APPLE", "ORANGE", "GRAPES"]
a.sort(key=len)
print("The list sorted by word length is: ", a)


# Q43. FLATTEN A NESTED LIST [[1,2], [3,4], [5]]
a = [[1,2], [3,4], [5]]
b = []
for i in a:
    for j in i:
        b.append(j)
print("The flattened list is: ", b)


# Q44. POP A ELEMENT ONE BY ONE FROM A LIST AND PRINT THEM IN REVERSE ORDER
a = [1, 2, 3, 4, 5]
b = []
while len(a) > 0:
    b.append(a.pop())
print("The list in reverse order is: ", b)


# Q45. TAKE TWO LIST FROM USER AND COMBINE USING EXTEND FUNCTION
a = int(input("Enter the number of elements in list 1: "))
list1 = []
b = int(input("Enter the number of elements in list 2: "))
list2 = []
c.extend(list1, list2)
print("The combined list is: ", c)


# Q46. TO REMOVE ALL DUPLICATE FROM A LIST USING A LOOP WITH REMOVE
a = [1, 2, 3, 1, 2, 1]
print(a.count(1))
while a.count(1) > 1:
    a.remove(1)
print("The list after removing duplicates is: ", a)


# Q47. UNPACK A TUPLE INTO SEVERAL VARIABLES (10,20,30)
n1= (10,20,30)
a,b,c = n1
print(a)
print(b)
print(c)

# Q48. SWAP TWO TUPLES T1-(1,2,3) AND T2-(4,5,6)
t1 = (1,2,3)
t2 = (4,5,6)
t1, t2 = t2, t1
print("t1: ", t1)
print("t2: ", t2)

# Q49. CREATE A TUPLE WITH DIFFERENT DATA TYPES
t = (1, "hello", 3.4, True)
print(t)

# Q50. UNPACK A TUPLE INTO THREE VARIABLES AND PRINT THEM
f= ("apple", "banana", "cherry")


# Q51. CREATE AN EMPTY TUPLE
t = ()
print(t)

# Q52. CREAETE A TUPLE WITH NUMBERS FROM 1 TO 10
t = (1,2,3,4,5,6,7,8,9,10)
print(t)

# Q53. WRITE THE PROGRAM STATEMENT TO ACCESS THE FIRST AND LAST ELEMENT OF A TUPLE 
t = (10,20,30,40,50)
print(t[0])
print(t[-1])

# Q54. COUNT HOW MANY TIMES 2 APPEARS IN A TUPLE
t = (1,2,2,3,4,2,5)
print(t.count(2))

# Q55. CHECK WHETHER THE NUMBER 15 EXISTS IN THE TUPLE (5,10,15,20,25)
t = (5,10,15,20,25)
if "15" in t:
    print(" Yes, 15 exists in the tuple")
else:
    print("No")

# Q56. GIVEN A TUPLE (10,20,30,40,50)-->SLICE IT TO GET (20,30,40)
t = (10,20,30,40,50)
print(t[1:4])


# Q57. CONCATENATE TWO TUPLES (1,2,3) AND (4,5,6) AND STORE THE RESULT IN A NEW TUPLE
t1 = (1,2,3)
t2 = (4,5,6)
t3 = t1 + t2
print(t3)

# Q58. REPEAT THE TUPLE (7,8) FOUR TIMES USING THE * OPERATOR
t = (7,8)
print(t * 4)

# Q59. CONVERT THE LIST (100,200,300) INTO A TUPLE
l = [100,200,300]
t = tuple(l)
print(t)

# Q60. CONVERT THE TUPLE (1,2,3) INTO A LIST AND THEN BACK INTO A TUPLE
t = (1,2,3)
l = list(t)
t1 = tuple(l)
print(l)
print(t1)

# Q61. YOU HAVE A DICTIONARY: COURSE=("PYTHON":"BEGINNER","JAVA":"INTERMEDIATE","C++":"ADVANDCED")MAKE A COPY OF THIS DICTIONARY AND UPDATE THE COPY BY CHANGING THE LEVEL 

import matplotlib.pyplot as plt
import numpy as np
y = np.array([30, 25, 20, 15, 10])
mylabels = ["Samsung:30%", "Apple:25%", "Xiomi:20%", "OnePLus:15%", "Others:10%"]
plt.pie(y, labels = mylabels, startangle = 0)
plt.show()
# plot a histogram to generate the 15 students between 0 and 100... plot a histogram with a bin size of 10.. add proper labels and title "exam score distribtion"
import matplotlib.pyplot as plt
import numpy as np
plt.title("Exam Score Distribution")
x = np.random.normal(28, 10, 100)

plt.hist(x)
#plt.show() RED YELLOW, 75-8090 GREEN AND PURPLE

import matplotlib.pyplot as plt
import numpy as np
plt.title("STUDENT ATTENDANCE REPORT")
y = np.array([40,35,20,15])
mylabels = ["Math:40", "Science:35", "English:25", "Compter:15"]
mycolors = ["red", "pink", "yellow", "green"]
plt.pie(y, labels = mylabels, colors = mycolors, startangle = 0)
plt.legend(title = "Subjects")  
plt.show()

#company expense breakdown
import matplotlib.pyplot as plt
import numpy as np
plt.title("Company Expense Breakdown")
y = np.array([500000, 200000, 150000, 150000])
mylabels = ["Salaries:500000", "Rent:200000", "Infratructure:150000", "R&D:150000"]
mycolors = ["blue", "orange", "green", "red", "purple"]
plt.pie(y, labels=mylabels, colors=mycolors, startangle=0)
plt.legend(title="Expense Categories")
plt.show()



#nmber of students playing different sports
import matplotlib.pyplot as plt
import numpy as np
plt.title("Number of Students Playing Different Sports")
y = np.array([50, 30, 20, 25, 15, 15])
mylabels = ["Cricket:50", "Football:30", "Hockey:20", "Badminton:25", "Tennis:15","Basketball:15"]
mycolors = ["blue", "orange", "green", "red"]
myexplode = (0.1, 0.2, 0.3, 0.2, 0.2, 0.3)
plt.pie(y, labels=mylabels, colors=mycolors, startangle=0, explode=myexplode, shadow=True)
plt.legend(title="Sports")
plt.show()

#mobile usage time hours per day
import matplotlib.pyplot as plt
import numpy as np
plt.title("Mobile Usage Time (Hours per Day)")
y = np.array([4,2,5,3,2])
mylabels = ["Social Media:4hrs", "YouTube:2hrs", "Study:5hrs", "Games:3hrs", "Others:2hrs"]
mycolors = ["blue", "orange", "green", "red", "purple"]
plt.pie(y, labels=mylabels, colors=mycolors, startangle=90)
plt.legend(title="Usage Categories")
plt.show()

# bar graph of monthly sales comparison
import matplotlib.pyplot as plt
import numpy as np
x = np.array(["Jan", "Feb", "Mar", "Apr", "May"])
y = np.array([1000,12000,18000,15000,17000])
plt.bar(x,y,width=0.3)
plt.show()

#website trafiic 
import matplotlib.pyplot as plt
import numpy as np
x = np.array(["Mon", "Tue", "Wed", "Thu", "Fri"])
y = np.array([200, 300, 400, 500, 600])
plt.bar(x,y,width=0.3, color="green")
plt.grid()
plt.show()

#book sales by genre
import matplotlib.pyplot as plt
import numpy as np
x = np.array(["Fiction", "Non-Fiction", "Sci", "Mystery"])
y = np.array([1120,90,70,110])
plt.barh(x,y,width=0.4, color="purple")
plt.title("Book Sales by Genre")
plt.xlabel("Genre")
plt.ylabel("Number of Books Sold")
plt.show()

#weight distribution
import matplotlib.pyplot as plt
import numpy as np
plt.title("Weight Distribution")
x = np.random.normal(40,100, 100)
plt.hist(x,bins=10)
plt.ylabellabel("Weight")
plt.xlabel("Number of People")
plt.grid()
plt.show()

#random heights
import matplotlib.pyplot as plt
import numpy as np
plt.title("Weight Distribution")
x = np.random.normal(140,200, 200)
plt.hist(x,bins=5)
plt.grid()
plt.show()

#students study hiurs 
import matplotlib.pyplot as plt
import numpy as np
plt.title("Students Study Hours")
x = np.random.normal(1,40, 10)
plt.hist(x,bins=5)
plt.grid()
plt.xlabel("Hours")
plt.ylabel("Number of Students")
plt.bar()
plt.show()