import random
numero = random.randint(1, 100000)
palpite =int(input("digite um numero entre 1 e 100000: "))
if palpite == numero:
    print ("voce acertou!")
else:
    print("voce errou! o numero era", numero)