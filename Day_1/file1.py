#Method 1
#Using Seperator
name = "Vamsi"
age = 20
print("Name =",name,", Age =",age)

#If you Want to seperate using your own seperator
print("Name =",name,", Age =",age ,sep = "-")

#Method 2
#using Concatination
print("Name ="+name+" Age ="+str(age))

#Method 3
#Using Format Speciifiers
print("Name =%s , Age = %d"%(name,age))

#Method 4
#Using Format Speciifiers
print("Name = {} , Age = {} ".format(name,age))

#Method 4.1
#Using Format Indexing Speciifiers
print("Name = {0} , Age = {0} ".format(name,age))

#Method 5
#Using f String
print(f"Name = {name} , Age = {age} ")
