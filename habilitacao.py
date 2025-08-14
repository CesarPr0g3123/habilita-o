nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
possui_carteira = input("Possui carteira de motorista? 1-sim | 2-nao: ")

print("--------------------------")

if idade >= 18:
    print("Você é maior de idade !!!")
    if possui_carteira == "sim":
        print ("Pode DIRIGIR")

    else:
        print("NÃO PODE DIRIGIR!")
else:
    print("Menor de idade!")
    print("NÃO PODE DIRIGIR!")
    