irmao1 = input("Digite o nome do seu irmão: ")
irmao2 = input("Digite o nome do seu outro irmão: ")
idade1 = int(input("Digite a idade do seu irmão: "))
idade2 = int(input("Digite a idade do seu outro irmão: "))
if idade1 > idade2:
    print(f"{irmao1} é mais velho que {irmao2}")
elif idade2 > idade1:
    print(f"{irmao2} é mais velho que {irmao1}")
else:
    print(f"{irmao1} e {irmao2} têm a mesma idade")