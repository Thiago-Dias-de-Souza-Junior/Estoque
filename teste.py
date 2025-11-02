#----------------------------------------------[Cabeçalho]--------------------------------------------------------
# Aluno: Thiago Dias de Souza Junior 
# RGM: 11232101682 
# Instituição: UMC
# Curso: ADS
#---------------------------------------------[Bibliotecas]-------------------------------------------------------
from pyfiglet import Figlet
from colorama import init, Fore, Style
import pandas as pd
from tabulate import tabulate
import os

init(autoreset=True)
f = Figlet(font='slant')

#------------------------------------------[Criação de Linhas]----------------------------------------------------
LinhaSimples = ("-")*120
LinhaDupla   = ("=")*120

#-----------------------------------------------[Titulo]----------------------------------------------------------
print(Fore.GREEN + LinhaDupla + Style.RESET_ALL)
Titulo = f.renderText("Estoque")
print(Fore.CYAN + Titulo + Style.RESET_ALL)
print(Fore.GREEN + LinhaDupla + Style.RESET_ALL)

#----------------------------------------[Cadastrados Funcionarios]-----------------------------------------------
usuarios = {
    "thiago@umc.com": "1234",
    "ana@umc.com": "abcd"
}

#--------------------------------------------[Itens do estoque]---------------------------------------------------
itens_estoque = [
    {"Nome": "Placa de Vídeo RTX 4060", "Quantidade": 10, "Preço (R$)": 2499.90},
    {"Nome": "Processador Ryzen 5 5600", "Quantidade": 8, "Preço (R$)": 999.90},
    {"Nome": "SSD NVMe 1TB", "Quantidade": 15, "Preço (R$)": 379.90}
]

#--------------------------------------------[Funções CRUD]-------------------------------------------------------
def exibir_estoque():
    """Mostra os itens atuais do estoque."""
    print(Fore.GREEN + LinhaDupla + Style.RESET_ALL)
    print(Fore.CYAN + "\n--- Estoque Atual ---" + Style.RESET_ALL)
    if len(itens_estoque) == 0:
        print(Fore.RED + "O estoque está vazio.\n")
    else:
        print(tabulate(itens_estoque, headers="keys", tablefmt="pipe", floatfmt=".2f"))
    print(Fore.GREEN + LinhaDupla + Style.RESET_ALL)

def adicionar_item():
    """Adiciona um novo item ao estoque."""
    print(Fore.GREEN + LinhaDupla + Style.RESET_ALL)
    print(Fore.CYAN + "\n--- Adicionar Item ---" + Style.RESET_ALL)
    nome = input("Nome do item: ").strip()
    quantidade = int(input("Quantidade: "))
    preco = float(input("Preço (R$): "))
    itens_estoque.append({"Nome": nome, "Quantidade": quantidade, "Preço (R$)": preco})
    print(Fore.GREEN + f"\nItem '{nome}' adicionado com sucesso!\n")
    print(Fore.GREEN + LinhaDupla + Style.RESET_ALL)

def atualizar_item():
    """Atualiza um item existente no estoque."""
    print(Fore.GREEN + LinhaDupla + Style.RESET_ALL)
    print(Fore.CYAN + "\n--- Atualizar Item ---" + Style.RESET_ALL)
    exibir_estoque()
    nome = input("\nDigite o nome do item que deseja atualizar: ").strip()

    for item in itens_estoque:
        if item["Nome"].lower() == nome.lower():
            print(Fore.YELLOW + f"\nItem encontrado: {item['Nome']}")
            item["Quantidade"] = int(input("Nova quantidade: "))
            item["Preço (R$)"] = float(input("Novo preço (R$): "))
            print(Fore.GREEN + f"\nItem '{item['Nome']}' atualizado com sucesso!\n")
            print(Fore.GREEN + LinhaDupla + Style.RESET_ALL)
            return
    print(Fore.RED + "\nItem não encontrado.\n")
    print(Fore.GREEN + LinhaDupla + Style.RESET_ALL)

def remover_item():
    """Remove um item do estoque."""
    print(Fore.GREEN + LinhaDupla + Style.RESET_ALL)
    print(Fore.CYAN + "\n--- Remover Item ---" + Style.RESET_ALL)
    exibir_estoque()
    nome = input("\nDigite o nome do item que deseja remover: ").strip()

    for item in itens_estoque:
        if item["Nome"].lower() == nome.lower():
            itens_estoque.remove(item)
            print(Fore.GREEN + f"\nItem '{item['Nome']}' removido com sucesso!\n")
            print(Fore.GREEN + LinhaDupla + Style.RESET_ALL)
            return
    print(Fore.RED + "\nItem não encontrado.\n")
    print(Fore.GREEN + LinhaDupla + Style.RESET_ALL)

#--------------------------------------------[Login do Estoque]---------------------------------------------------
print(Fore.CYAN + "\n--- Login do Estoque ---" + Style.RESET_ALL)

email = input(Fore.YELLOW + "E-mail: " + Style.RESET_ALL).strip().lower()
senha = input(Fore.YELLOW + "Senha: " + Style.RESET_ALL).strip()

if email in usuarios and usuarios[email] == senha:
    print(Fore.GREEN + f"\nLogin bem-sucedido! Bem-vindo, {email}.\n" + Style.RESET_ALL)
else:
    print(Fore.RED + "\nE-mail ou senha incorretos! Tente novamente.\n" + Style.RESET_ALL)
    exit()

#-----------------------------------------------[Nome User]-------------------------------------------------------
nome_usuario = input(Fore.YELLOW + "Digite o seu nome: " + Style.RESET_ALL).strip()
print(Fore.CYAN + f"\nBem-vindo ao estoque, {nome_usuario}! O que você gostaria de fazer?" + Style.RESET_ALL)
print(Fore.GREEN + LinhaDupla + Style.RESET_ALL)

#---------------------------------------------[Ações Usuario]-----------------------------------------------------
while True:
    print(Fore.MAGENTA + """
[1] Ver estoque
[2] Adicionar item
[3] Atualizar item
[4] Remover item
[5] Sair
""" + Style.RESET_ALL)

    opcao = input(Fore.YELLOW + "Escolha uma opção: " + Style.RESET_ALL)
    

    if opcao == "1":
        exibir_estoque()
    elif opcao == "2":
        adicionar_item()
    elif opcao == "3":
        atualizar_item()
    elif opcao == "4":
        remover_item()
    elif opcao == "5":
        print(Fore.CYAN + "\nSaindo do sistema... Até logo!" + Style.RESET_ALL)
        print(Fore.GREEN + LinhaDupla + Style.RESET_ALL)
        break
    else:
        print(Fore.RED + "\nOpção inválida. Tente novamente.\n")
        