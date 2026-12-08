#calcule
import math
def addition(a,b):
    return a+b
def division(a,b):
    return a/b
def soustraction(a,b):
    return a-b
def sinus(a):
    return math.sin(a)
def cosinus(a):
    return math.cos(a)
print("-------------------------------------------------------------------------------------")
print("calculatrise version 1.00")
print("-------------------------------------------------------------------------------------")
print("quel est votre operation ? ")
print("---1.addition---" )
print("---2.soustraction---")
print("---3.division---")
print("---4.multiplication---")
print("---5.calcule sinus---")
print("---6.calcule cosinus---")
    
s=int(input("//entre le chiffre de l operation--: "))
if s==1:
    a=int(input("entre le premier chiffre : "))
    b=int(input("entre le deuxieme chiffre : "))
    print(addition(a,b))
if s==2:
    a=int(input("entre le premier chiffre : "))
    b=int(input("entre le deuxieme chiffre : "))
    print(soustraction(a,b))
if s==3:
    a=int(input("entre le premier chiffre : "))
    b=int(input("entre le deuxieme chiffre : "))
    print(division(a,b))
if s==4:
    a=int(input("entre le premier chiffre : "))
    b=int(input("entre le deuxieme chiffre : "))
    print(a*b)
if s==5:
    a=int(input("entre le chiffre : ²"))
    print(sinus(a))
if s==6:
    a=int(input("entre le chiffre : "))
    print(cosinus(a))
def logarithme_neperien(x):
    if x <= 0:
        return "erreur"
    return math.log(x)