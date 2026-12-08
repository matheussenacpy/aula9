candidatos = []

for i in range (3):
    nome = input("Digite o nome do candidato: ")
    nascimento = input("Digite a data de nascimento do candidato(AAAA/MM/DD): ")
    telefone = int(input("Digite o telefone do candidato (somente os numeros): "))
    formacao = input("Digite a formação do candidato: ")
    idade = int(input("Digite a idade do candidato: "))
    if idade >= 18:
        candidatos.append({"nome": nome, "nascimento": nascimento, "telefone" : telefone,
                           "formacao": formacao, "idade": idade})
    else:
        print("Candidato menor de dezoito anos e não elegivel")
        print("\n")

contador = 1
for participante in candidatos:
    print(f"Candidato {contador}:")
    print("nome: ",participante["nome"])
    print("Data de nascimento: ",participante["nascimento"])
    print("telefone: ",participante["telefone"])
    print("formacao: ",participante["formacao"])
    print("idade: ",participante["idade"])
    contador =+ 1