X = 5
Y = 'john'
z = 20.5
a = 1j
b = ["apple", "banana", "cherry"]
print(b[1]) 
c = ("apple", "banana", "cherry")
print(c[2])
d = range(6)
print(d[2])
e = {"name" : "John", "age" : 36}
print(e["name"] + " is " + str(e["age"]) + " years old.")
f = {"apple", "banana", "cherry"}   
print(f)     
g = frozenset({"apple", "banana", "cherry"})   
h = True
i = b"Hello"
j = bytearray(5)
k = memoryview(bytes(5))
l = None    

print(type(X))
print(type(Y))
print(type(z))
print(type(a))
print(type(b))
print(type(c))
print(type(d))
print(type(e))
print(type(f))
print(type(g))   
print(type(h))
print(type(i)) 
print(type(j))  
print(type(k))
print(type(l))