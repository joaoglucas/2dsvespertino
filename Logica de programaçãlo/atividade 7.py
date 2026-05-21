import os

def limpar_tela():

    os.system('cls' if os.name == 'nt' else 'clear')

def exercicio_1():
    limpar_tela()
    print("--- Exercício 1: Controle de Estoque ---")
    
    nomes = []
    valores = []
    total = 0
    
   
    for i in range(3):
        nome = input(f"Digite o nome da mercadoria {i+1}: ")
        valor = float(input(f"Digite o valor de {nome}: R$ "))
        
        nomes.append(nome)
        valores.append(valor)
        total += valor
    
    media = total / 3
    
    print("\n--- Relatório Final ---")
    for i in range(3):
        print(f"Mercadoria: {nomes[i]} | Valor: R$ {valores[i]:.2f}")
    
    print("-" * 25)
    print(f"Valor Total em Estoque: R$ {total:.2f}")
    print(f"Média de Valor: R$ {media:.2f}")
    input("\nPressione Enter para voltar ao menu...")

def exercicio_2():
    limpar_tela()
    print("--- Exercício 2: Vetor Inverso ---")
    
    vetor = []
    
    # Leitura de 10 números
    for i in range(10):
        num = float(input(f"Digite o {i+1}º número: "))
        vetor.append(num)
    
    # Escrever de forma inversa
    print("\nNúmeros na ordem inversa:")
   
    print(vetor[::-1])
    
    input("\nPressione Enter para voltar ao menu...")

# --- MENU PRINCIPAL ---
while True:
    limpar_tela()
    print("      MENU DE ATIVIDADES")
    print("=" * 30)
    print("[1] Atividade das Mercadorias")
    print("[2] Atividade do Vetor Inverso")
    print("[0] Sair do Programa")
    print("=" * 30)
    
    opcao = input("Escolha uma opção: ")
    
    if opcao == '1':
        exercicio_1()
    elif opcao == '2':
        exercicio_2()
    elif opcao == '0':
        print("Saindo... Até logo!")
        break
    else:
        print("Opção inválida! Tente novamente.")
        input("Pressione Enter...")