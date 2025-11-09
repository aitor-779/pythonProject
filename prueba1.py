import random
x = 29
print(type(x))
x = 9.8
print(type(x))
x = "Hola"
print(type(x))
x = True
print(type(x))
x = 12 > 6
print(type(x))

x = [10, 20, 30, "Hola", 7]
print(type(x))
print(x)
print(x[2])

x = {
    "cod_alumno" : 12,
    "nombre": "Antonio",
    10 : "Hola"
}

print(x["cod_alumno"])


x = list(range(1,100000))
print(x)

for i in x:
    print(i)

x = [8,12,34,45,56]

random.randint(1,10)

