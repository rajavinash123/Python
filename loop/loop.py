

for i in range( 1,5):
    print(i)
i=0
while i<=5:
    print(i)
    i=i+1


# range(start,stop,step of code inc)

name="avina"
for ch in name:
    print(ch)


friend=["raj","kumar","rani"]
for ch in friend:
    print(ch)


for i in range(6):
    if i==3:
        break
#     print(i)

name="avinsah"
for ch in name:
    if ch=="n":
        break
    print(ch)

for i in range(2):
    for j in range(3):
        print(i,j)


age=int(input("enter the age:"))

if age>20:
    print("you are give vote")
else:
    print("not give the vote")


for i in range(3):
    if i==3:
        print("inner function")
print("outer block")

