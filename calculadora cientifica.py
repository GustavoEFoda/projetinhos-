import math


print ("=== CALCULADORA CIENTIFICA ===")

print ("""
1 soma
2 subtração
3 multipilicaçao
4 divisão
5 potencia
6 raiz quadrada
""")

op =int(input("escolha uma operacao: "))

if op == 6:
    n=float(input("digite um numero: "))
    print("resultado", math.sqrt(n))
elif op==7:
    n =float (input("digite um numero:"))
    print("resultado", n / 100)
    
else:
    n1 = float(input("digite o primeiro numero:"))
    n2 = float(input("digite o segundo numero:"))
    
    if op ==1:
        print ("resultado", n1 + n2)
        
    elif op ==2:
        print ("resultado", n1 -n2)
        
    elif op == 3:
        print ("resultado", n1 * n2)
        
    elif op == 4: 
        print ("resultado", n1 / n2)
        
    elif op == 5:
        print ("resultado", n1 ** n2)
        
    else:
        print ("operação invalida")