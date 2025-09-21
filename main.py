# -*- coding: utf-8 -*-
# Sistema de Vendas - Cadastro, Consulta, Análise e Visualização
# Usando Python, SQLite, Pandas, Matplotlib e Seaborn

import sqlite3  # Biblioteca para trabalhar com banco de dados SQLite
import pandas as pd  # Biblioteca para manipulação e análise de dados
import matplotlib.pyplot as plt  # Biblioteca para gráficos
import seaborn as sns  # Biblioteca para gráficos mais avançados

# Configurações do Pandas para exibir todas as linhas e colunas
pd.set_option('display.max_rows', None)  # Mostra todas as linhas
pd.set_option('display.max_columns', None)  # Mostra todas as colunas

# ----- Funções -----


def conectar_banco():
    """Conecta ao banco de dados e cria a tabela se não existir"""
    conexao = sqlite3.connect('dados_vendas.db')
    cursor = conexao.cursor()
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS vendas1 (
        id_venda INTEGER PRIMARY KEY AUTOINCREMENT,
        data_venda DATE,
        produto TEXT,
        categoria TEXT,
        valor_venda REAL
    )
    ''')
    conexao.commit()
    return conexao, cursor


def inserir_dados(cursor, conexao):
    """
    Insere dados de exemplo na tabela caso ela esteja vazia.
    Usa lista de tuplas com os produtos, categorias e valores.
    """
    cursor.execute(
        "SELECT COUNT(*) FROM vendas1")  # Verifica quantos registros existem
    total = cursor.fetchone()[0]
    if total == 0:  # Se tabela estiver vazia
        lista_produtos = [
            ('2023-01-01', 'Produto A', 'Eletrônicos', 1500.00),
            ('2023-01-05', 'Produto B', 'Roupas', 350.00),
            ('2023-02-10', 'Produto C', 'Eletrônicos', 1200.00),
            ('2023-03-15', 'Produto D', 'Livros', 200.00),
            ('2023-03-20', 'Produto E', 'Eletrônicos', 800.00),
            ('2023-04-02', 'Produto F', 'Roupas', 400.00),
            ('2023-05-05', 'Produto G', 'Livros', 150.00),
            ('2023-06-10', 'Produto H', 'Eletrônicos', 1000.00),
            ('2023-07-20', 'Produto I', 'Roupas', 600.00),
            ('2023-08-25', 'Produto J', 'Eletrônicos', 700.00),
            ('2023-09-30', 'Produto K', 'Livros', 300.00),
            ('2023-10-05', 'Produto L', 'Roupas', 450.00),
            ('2023-11-15', 'Produto M', 'Eletrônicos', 900.00),
            ('2023-12-20', 'Produto N', 'Livros', 250.00)
        ]
        # Iserir todos os registros de uma vez
        cursor.executemany(
            "INSERT INTO vendas1 (data_venda, produto, categoria, valor_venda) VALUES (?, ?, ?, ?)",
            lista_produtos
        )
        conexao.commit()  # Confirma alterações
        print("Dados inseridos com sucesso!")
    else:
        print("A tabela já possui dados.")


def explorar_dados(conexao):
    """
    Carrega todos os dados da tabela em um DataFrame Pandas.
    Mostra os dados no terminal, linha por linha.
    """
    # Aqui usamos o Pandas para executar uma consulta SQL e pegar todos os dados da tabela 'vendas1'
    # O resultado é armazenado em um DataFrame, que é como uma tabela dentro do Python
    df = pd.read_sql_query("SELECT * FROM vendas1", conexao)
    # df significa "DataFrame" e serve para guardar dados de forma tabular, com linhas e colunas
    # Podemos acessar, filtrar, somar ou mostrar esses dados de várias maneiras usando o df

    print("\n--- Dados carregados ---")
    # to_string(index=False) mostra todas as linhas do DataFrame e não exibe o índice do Pandas
    print(df.to_string(index=False))

    input("\nPressione Enter para voltar ao menu...")

    # Retorna o DataFrame completo para que outras funções possam usar se necessário
    return df


def cadastrar_venda(cursor, conexao):
    """
    Permite cadastrar uma nova venda pelo usuário.
    Aqui a gente pede as informações da venda, salva no banco e mostra o que foi cadastrado.
    """

    # Pede as informações da nova venda para o usuário
    data = input("Data da venda (YYYY-MM-DD): ")  
    produto = input("Nome do produto: ")          
    categoria = input("Categoria: ")              
    valor = float(input("Valor da venda: "))      


    """
O banco lê os marcadores '?'.
Substitui cada ? pelo valor correspondente da tupla (data, produto, categoria, valor).
Cria uma nova linha na tabela com esses dados.
Isso é útil porque evita problemas de segurança (como SQL Injection) e deixa o código mais organizado.
INSERT indica que estamos INSERINDO
"""  
    # Insere os dados no banco de dados
    cursor.execute(
        "INSERT INTO vendas1 (data_venda, produto, categoria, valor_venda) VALUES (?, ?, ?, ?)",
        (data, produto, categoria, valor)
    )
    conexao.commit()  # Confirma a inserção no banco

    # Mensagem de sucesso
    print("\nVenda cadastrada com sucesso!")

    # Recupera a última venda cadastrada para mostrar ao usuário
    cursor.execute("SELECT * FROM vendas1 WHERE id_venda = (SELECT MAX(id_venda) FROM vendas1)")
    ultima_venda = cursor.fetchone()  # Pega a última linha inserida (o curso, apontando)
    print("\n--- Venda cadastrada ---")
    print(f"ID: {ultima_venda[0]}")        # Importante notar que o [i] é a localização da 
    print(f"Data: {ultima_venda[1]}")      # da infomação que queremos
    print(f"Produto: {ultima_venda[2]}")   # ou podemos pensar como a ordem de cadastro
    print(f"Categoria: {ultima_venda[3]}") # de cada coluna
    print(f"Valor: R$ {ultima_venda[4]:.2f}") 

    # Pausa para que o usuário possa ver a venda cadastrada
    input("\nPressione Enter para voltar ao menu...")


def analisar_dados(conexao):
    """
    Analisa os dados das vendas.
    Aqui é feito um exemplo: soma do valor das vendas por categoria.
    """
    df = pd.read_sql_query("SELECT * FROM vendas1", conexao)
    resumo = df.groupby('categoria')['valor_venda'].sum()  # Agrupa e soma
    print("\n--- Total de vendas por categoria ---")
    print(resumo.to_string())  # Exibe o resumo
    input("\nPressione Enter para voltar ao menu...")


def visualizar_dados(conexao):
    """
    Cria um gráfico de barras com Matplotlib puro, mostrando o total de vendas por categoria.
    Segue o estilo: fundo preto, títulos e eixos em branco.
    """
    # Carrega todos os dados da tabela vendas1 em um DataFrame
    df = pd.read_sql_query("SELECT * FROM vendas1", conexao)

    # Agrupa os dados por categoria somando o valor das vendas
    resumo = df.groupby('categoria')['valor_venda'].sum()

    # Cria a figura do gráfico e define o fundo preto
    plt.figure(figsize=(10, 6), facecolor='black')

    # Cria as barras do gráfico
    plt.bar(resumo.index, resumo.values, color='purple')  # barras em roxo

    # Adiciona título e rótulos, todos em branco
    plt.title("Total de vendas por categoria", color='white', fontsize=14)
    plt.xlabel("Categoria", color='white', fontsize=12)
    plt.ylabel("Valor da venda (R$)", color='white', fontsize=12)

    # Define a cor dos números nos eixos
    plt.xticks(color='white')
    plt.yticks(color='white')

    # Exibe o gráfico
    plt.show()

    # Pausa até o usuário pressionar Enter
    input("\nPressione Enter para voltar ao menu...")


def apagar_venda(cursor, conexao):
    """
    Permite apagar uma venda pelo ID.
    O usuário informa o id_venda que deseja remover.
    """
    try:
        # Solicita ao usuário o ID da venda que deseja apagar
        id_venda = int(input("Digite o ID da venda que deseja apagar: "))

        # Verifica se o ID existe no banco
        cursor.execute("SELECT * FROM vendas1 WHERE id_venda = ?", (id_venda,))
        resultado = cursor.fetchone()

        if resultado:
            # Se existir, deleta a venda correspondente
            cursor.execute("DELETE FROM vendas1 WHERE id_venda = ?", (id_venda,))
            conexao.commit()  # Confirma a exclusão no banco
            print(f"Venda com ID {id_venda} apagada com sucesso!")
        else:
            # Caso o ID não exista
            print("ID não encontrado.")

    except ValueError:
        # Caso o usuário digite algo que não seja número
        print("Por favor, digite um número válido.")

    # Pausa a tela para o usuário ver a mensagem
    input("\nPressione Enter para voltar ao menu...")


# ----- Menu -----

def menu():
    """
    Menu principal do sistema.
    Permite ao usuário escolher entre explorar dados,
    cadastrar nova venda, análise, gráficos, apagar venda ou sair.
    """
    conexao, cursor = conectar_banco()
    inserir_dados(cursor, conexao)

    while True:
        print("\n===== MENU PRINCIPAL =====")
        print("1 - Explorar dados")
        print("2 - Cadastrar nova venda")
        print("3 - Análise de vendas")
        print("4 - Visualizar gráficos")
        print("5 - Apagar venda")
        print("6 - Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            explorar_dados(conexao)
        elif opcao == "2":
            cadastrar_venda(cursor, conexao)
        elif opcao == "3":
            analisar_dados(conexao)
        elif opcao == "4":
            visualizar_dados(conexao)
        elif opcao == "5":
            apagar_venda(cursor, conexao)
        elif opcao == "6":
            print("Encerrando o sistema...")
            conexao.close()
            break
        else:
            print("Opção inválida! Tente novamente.")


# ----- Execução -----
if __name__ == "__main__":
    menu()
