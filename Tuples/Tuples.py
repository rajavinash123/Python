# Tuple ek ordered collection hai jo immutable hota hai, duplicate values allow karta hai, aur indexing support karta hai.

# tuples
t=[2,3,4]

# update but not update
t[2]=4
print(t)


# duplicate allow

t=(2,3,4,5,6,6)
print(t)

# indexing support

t=(10,20,30)
print(t[0])
print(t[-1])
print(t[:-1])



# method of tuples
t=[2,4,5]
print(t.count(2))
print(t.index(2))

