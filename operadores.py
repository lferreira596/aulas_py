x= 10
x*=5
distancia_do_trabalho = 9

if distancia_do_trabalho > 9:
    x+=1
elif distancia_do_trabalho == 9:
    x-=1
else:
    x=0

##print(x)


revista = 50
match revista:
    case 10:
        print("Revista 10")
    case 20:
        print("Revista 20")
    case _:
        print("Revista desconhecida")