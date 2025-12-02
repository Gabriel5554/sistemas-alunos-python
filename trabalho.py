import os
import time

# --- ESTRUTURA DE DADOS ---
# Lista que vai armazenar os dicionários (cada dicionário é um aluno)
# Atende ao critério 2: Manipulação de Listas e Dicionários
banco_de_alunos = []

# --- FUNÇÕES (MODULARIZAÇÃO) ---

def limpar_tela():
    """Função auxiliar para limpar o console e deixar o menu organizado."""
    os.system('cls' if os.name == 'nt' else 'clear')

def mostrar_menu():
    print("="*30)
    print("   SISTEMA DE ALUNOS V1.0")
    print("="*30)
    print("1. Cadastrar Aluno (Create)")
    print("2. Listar Alunos (Read)")
    print("3. Atualizar Dados (Update)")
    print("4. Excluir Aluno (Delete)")
    print("5. Sair")
    print("="*30)

def cadastrar_aluno():
    """Cria um novo dicionário de aluno e adiciona na lista."""
    print("\n--- NOVO CADASTRO ---")
    try:
        matricula = int(input("Digite o nº da Matrícula (apenas números): "))
        
        # Verificação simples para não duplicar ID
        for aluno in banco_de_alunos:
            if aluno['matricula'] == matricula:
                print("Erro: Já existe um aluno com essa matrícula!")
                input("Pressione Enter para voltar...")
                return

        nome = input("Nome do Aluno: ")
        curso = input("Nome do Curso: ")
        media = float(input("Média Geral (0-10): "))

        # Criando o dicionário do aluno
        novo_aluno = {
            'matricula': matricula,
            'nome': nome,
            'curso': curso,
            'media': media
        }
        
        banco_de_alunos.append(novo_aluno)
        print("\n✅ Aluno cadastrado com sucesso!")
        
    except ValueError:
        print("\n❌ Erro: Digite valores numéricos válidos para Matrícula e Média.")
    
    input("Pressione Enter para continuar...")

def listar_alunos():
    """Percorre a lista e imprime os dicionários."""
    limpar_tela()
    print("\n--- LISTA DE ALUNOS ---")
    
    if len(banco_de_alunos) == 0:
        print("Nenhum aluno cadastrado ainda.")
    else:
        for aluno in banco_de_alunos:
            print(f"Matrícula: {aluno['matricula']} | Nome: {aluno['nome']} | Curso: {aluno['curso']} | Média: {aluno['media']:.1f}")
            print("-" * 50)
            
    input("\nPressione Enter para voltar...")

def atualizar_aluno():
    """Busca aluno pela matrícula e altera dados."""
    listar_alunos() # Mostra a lista antes para facilitar
    print("\n--- ATUALIZAR CADASTRO ---")
    
    try:
        busca_matricula = int(input("Digite a matrícula do aluno que deseja alterar: "))
        encontrado = False

        for aluno in banco_de_alunos:
            if aluno['matricula'] == busca_matricula:
                encontrado = True
                print(f"Editando aluno: {aluno['nome']}")
                
                # Atualizando os campos
                aluno['curso'] = input("Novo Curso: ")
                aluno['media'] = float(input("Nova Média: "))
                
                print("\n✅ Dados atualizados com sucesso!")
                break
        
        if not encontrado:
            print("\n❌ Aluno não encontrado.")

    except ValueError:
        print("\n❌ Erro: Digite um valor válido.")
        
    input("Pressione Enter para continuar...")

def excluir_aluno():
    """Remove o dicionário da lista baseada na matrícula."""
    listar_alunos()
    print("\n--- EXCLUIR ALUNOS ---")
    
    try:
        busca_matricula = int(input("Digite a matrícula do aluno para EXCLUIR: "))
        encontrado = False
        
        for aluno in banco_de_alunos:
            if aluno['matricula'] == busca_matricula:
                banco_de_alunos.remove(aluno)
                encontrado = True
                print("\n🗑️ Aluno removido com sucesso!")
                break
        
        if not encontrado:
            print("\n❌ Aluno não encontrado.")
            
    except ValueError:
        print("\n❌ Erro de digitação.")
        
    input("Pressione Enter para continuar...")

# --- PROGRAMA PRINCIPAL (MAIN LOOP) ---
# Atende ao critério 1: Lógica e Estrutura do Algoritmo

while True:
    limpar_tela()
    mostrar_menu()
    
    opcao = input("Escolha uma opção: ")

    if opcao == '1':
        cadastrar_aluno()
    elif opcao == '2':
        listar_alunos()
    elif opcao == '3':
        atualizar_aluno()
    elif opcao == '4':
        excluir_aluno()
    elif opcao == '5':
        print("Saindo do sistema...")
        break
    else:
        print("Opção inválida!")
        time.sleep(1)
