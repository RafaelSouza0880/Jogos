import numpy as np
import time
import os

AMARELO = '\033[93m'
VERDE = '\033[92m'
VERMELHO = '\033[91m'
AZUL = '\033[96m'
RESET = '\033[0m'

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def loteria():
    tentativas = 0
    vitorias = 0
    jackpot = 0
    saldo = 100.0

    while True:
        limpar_tela()
        print(f"{AZUL}=============================={RESET}")
        print(f"{AZUL}      MÁQUINA DE LOTERIA      {RESET}")
        print(f"{AZUL}=============================={RESET}")
        print(f"Saldo atual: R$ {saldo:.2f}")
        print(f"Custo por jogada: R$ 5.00\n")

        if saldo < 5:
            print(f"{VERMELHO}Seu dinheiro acabou! GAME OVER.{RESET}")
            input("\nPressione Enter para voltar ao menu...")
            break

        escolha = input("Pressione Enter para girar (ou digite '0' para sair): ")
        if escolha.strip() == '0':
            print("Saindo do jogo da loteria...")
            time.sleep(1)
            break

        saldo -= 5
        tentativas += 1

        random1 = np.random.randint(0, 10) 
        random2 = np.random.randint(0, 10)
        random3 = np.random.randint(0, 10)

        print('\n  ', random1, end=" ", flush=True)
        time.sleep(0.5)

        print(random2, end=" ", flush=True)
        time.sleep(0.5)

        print(random3, flush=True)

        print("\n------------------------------")
        if random1 == 7 and random2 == 7 and random3 == 7:
            vitorias += 1
            jackpot += 1
            saldo += 500
            print(f'{AMARELO}★★ JACKPOT! ★★{RESET}')
            print(f'{AMARELO}Incrível! Você ganhou R$ 500.00!{RESET}')
        elif random1 == random2 and random2 == random3:
            vitorias += 1
            saldo += 50
            print(f'{VERDE}★ SORTE! ★{RESET}')
            print(f'{VERDE}Você ganhou R$ 50.00!{RESET}')
        else:
            print(f'{VERMELHO}AZAR!{RESET}')
            print(f'{VERMELHO}Não foi dessa vez. R$ -5.00{RESET}')
        print("------------------------------")

        print('\n[ Estatísticas da Sessão ]')
        print(f'Tentativas: {tentativas}')
        print(f'Vitórias: {vitorias}')
        if jackpot > 0:
            print(f'Jackpots: {jackpot}')
        
        input("\nPressione Enter para continuar...")

def menu():
    while True:
        limpar_tela()
        print("\n==== Menu Principal ====")
        print("1 - JOGAR LOTERIA")
        print("2 - SAIR DO PROGRAMA")

        opcao = input("ESCOLHA: ")

        if opcao == "1":
            loteria()
        elif opcao == "2":
            limpar_tela()
            print("Obrigado por jogar! Até a próxima.")
            break
        else:
            print("OPÇÃO INVÁLIDA!")
            time.sleep(1)

menu()