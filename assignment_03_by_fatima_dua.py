# Assignment Question 01

print("Assignment Answer 01")

favourite_fruits = {"apple","banana","mango","peach","strawberry",}
favourite_fruits.remove("apple")
favourite_fruits.add("grapes")
print(favourite_fruits)

# Assignment Question 02

print("Assignment Answer 02")

set1 = {1,2,3,4}
set2 = {3,4,5,6}
print("Union of set1 and set2 = ",set1.union(set2))
print("Intersection of set1 and set2 = ",set1.intersection(set2))

# Assignment Question 03

print("Assignment Answer 03")

numbers = (2,4,6,8,10)
print("First element of numbers(tuple) is = ",numbers[0])
print("Last element of numbers(tuple) is = ",numbers[4])

# Assignment Question 04

print("Assignment Answer 04")

sum = (10,20,30,40,50)
print("Sum of all elements of sum(tuple) = ",sum[0]+sum[1]+sum[2]+sum[3]+sum[4])

# Assignment Question 05

print("Assignment Answer 05")

tup = (1,2,3,4,5)
print("tup[1] = 6 , TypeError: 'tuple' object does not support item assignment")
print("If we try to change the elements of tuples it will show error because tuples are immutable(unchangeable)")

# Assignment Question 06

print("Assignment Answer 06")

cities = ["Mardan","Karachi","Rawalpindi","Kohat","Peshawar"]
cities.append("Noshera")
cities.insert(2,"Lahore")
print(cities)

# Assignment Question 07

print("Assignment Answer 07")

list = [2,4,6,8,10]
print("original list = ",list)
for i in range(0,5,1):
    list[i]*= 2
print("After doubling the values of list = ",list)

# Assignment Question 08

print("Assignment Answer 08")

student_marks = {
    "physics" : 95,
    "Chemistry" : 94,
    "Maths" : 97
}
print(student_marks)

# Assignment Question 09

print("Assignment Answer 09")

dict = {
    "physics" : 96,
    "chemistry" :95,
    "maths" : 97
}
dict["chemistry"] = 90
dict["biology"] = 93
print(dict)

# Assignment Question 10

print("Assignment Answer 10")

subjects = {
    "English" : 80,
    "Pak-study" :91,
    "Biology" : 86,
    "Arts" : 70 
}

for subject,marks in subjects.items():
    print(subject,":",marks)

# Assignment Mini Project

print("Assignment Mini Project")

a = int(input("Enter Physics marks = "))
b = int(input("Enter Chemistry marks = "))
c = int(input("Enter Maths marks = "))
dict = {}
dict["Physics"] = a
dict["Chemistry"] = b
dict["Maths"] = c
print(dict)

total = a+b+c
print("Total =",total)
avg = total/3
print("Average = ",avg)

if avg>=80:
    print("Grade A")
elif avg>=60 and avg<=79:
    print("Grade B")
else:
    print("Grade C")

