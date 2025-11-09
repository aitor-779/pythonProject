print("Ejercicio 6")
dinero=float(input("Dime cuanto dinero : "))
b500=dinero // 500
dinero=dinero % 500
b200=dinero // 200
dinero=dinero % 200
b100=dinero // 100
dinero=dinero % 100
b50=dinero // 50
dinero=dinero % 50
b20=dinero // 20
dinero=dinero % 20
b10=dinero // 10
dinero=dinero % 10
b5=dinero // 5
dinero=dinero % 5
m2=dinero // 2
dinero=dinero % 2
m1=dinero // 1
print("Billetes de 500: ",b500)
print("Billetes de 200: ",b200)
print("Billetes de 100: ",b100)
print("Billetes de 50: ",b50)
print("Billetes de 20: ",b20)
print("Billetes de 10: ",b10)
print("Billetes de 5: ",b5)
print("Monedas de 2: ",m2)
print("Monedas de 1: ",m1)


print("Ejercicio 5")
segundos=float(input("Ingresa la cantidad de segundos: "))
minutos=segundos // 60
segundos %= 60
horas=minutos // 60
minutos %= 60
print ("Hay ", horas, " horas, ", minutos, " minutos y ", segundos, " segudos")



print("Ejercicio 4")
grados=float(input("ingrese un numero"))
vueltas= grados // 360 #el doble // para que la division salgasin decimales
grados= grados%360 #como lo de java para sacar el resto de las divisiones
print("Hay ", vueltas, " vueltas completas y ", grados, " grados sobrantes")



print("Ejercicio 1")
x = float(input("ingrese un numero"))
print("has apretado el")
print(x)
y=30
x= int(x//y)
print(x)



print("Ejercicio 2")
precio=float(input("dime el precio"))
descuento=float(input("dame el descuento"))
descuento=descuento/100
precio=precio-(precio*descuento)
print(precio)



print("Ejercicio 3")
x= float(input("ingrese un numero"))
resultado= ((x**3)/((3+x)**2)+(5*(1/(9*x))))
print(resultado)

