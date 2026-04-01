import random
import unicodedata

MAX_TENTATIVAS = 6
TAMANHO_PALAVRA = 5

VERDE = "\033[92m"
AMARELO = "\033[93m"
CINZA = "\033[90m"
RESET = "\033[0m"


def remover_acentos(texto):
    return ''.join(
        c for c in unicodedata.normalize('NFD', texto)
        if unicodedata.category(c) != 'Mn'
    )


def carregar_palavras():
    palavras = []
    with open("palavras.txt", "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            palavra = remover_acentos(linha.strip().upper())
            if len(palavra) == 5 and palavra.isalpha():
                palavras.append(palavra)
    return palavras


PALAVRAS = carregar_palavras()


def avaliar_tentativa(tentativa, palavra_secreta):
    resultado = [""] * TAMANHO_PALAVRA
    palavra_temp = list(palavra_secreta)

    for i in range(TAMANHO_PALAVRA):
        if tentativa[i] == palavra_secreta[i]:
            resultado[i] = VERDE + tentativa[i] + RESET
            palavra_temp[i] = None

    for i in range(TAMANHO_PALAVRA):
        if resultado[i] == "":
            if tentativa[i] in palavra_temp:
                resultado[i] = AMARELO + tentativa[i] + RESET
                palavra_temp[palavra_temp.index(tentativa[i])] = None
            else:
                resultado[i] = CINZA + tentativa[i] + RESET

    return " ".join(resultado)


def validar_palavra(palavra):
    palavra = remover_acentos(palavra.strip().upper())
    return len(palavra) == TAMANHO_PALAVRA and palavra.isalpha()


def jogar():
    palavra_secreta = remover_acentos(random.choice(PALAVRAS).upper())

    print("\nTERMO PYTHON")
    print(f"VOCÊ TEM {MAX_TENTATIVAS} TENTATIVAS.\n")

    historico = []

    for rodada in range(MAX_TENTATIVAS):
        while True:
            tentativa = remover_acentos(input("> ").strip().upper())
            if validar_palavra(tentativa):
                break
            print("DIGITE UMA PALAVRA VÁLIDA COM 5 LETRAS!")

        resultado = avaliar_tentativa(tentativa, palavra_secreta)
        historico.append(f"{resultado}   {rodada+1}/{MAX_TENTATIVAS}")

        print()
        for linha in historico:
            print(linha)
        print()

        if tentativa == palavra_secreta:
            print("VOCÊ ACERTOU!")
            return

    print(f"VOCÊ PERDEU! A PALAVRA ERA: {palavra_secreta}")


def menu():
    while True:
        print("\n==== TERMO ====")
        print("1 - JOGAR")
        print("2 - SAIR")

        opcao = input("ESCOLHA: ")

        if opcao == "1":
            jogar()
        elif opcao == "2":
            break
        else:
            print("OPÇÃO INVÁLIDA!")


menu()