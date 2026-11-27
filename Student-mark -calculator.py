x=int(input("ENTER THE MARK OF MATHEMATICS :"))
y=int(input("ENTER THE MARK OF ENGLISH :"))
z=int(input("ENTER THE MARK OF PHYSICS :"))
sum =x+y+z
avg= sum/3
print("sum is :",sum)
print("average is :",avg)

if avg>=80 :
    print("GRADE A")
elif avg>=60 and avg<80 :
	print("GRADE B")
else :
	print("GRADE C")
