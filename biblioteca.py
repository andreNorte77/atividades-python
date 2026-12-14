from tqdm import tqdm
from rich.console import Console
from rich.panel import Panel
from rich.box import DOUBLE
import time
import os

console = Console()

livro = [
    {'chave': '001', 'titulo': 'O Senhor dos Anéis', 'autor': 'J.R.R. Tolkien', 'ano': 1954},
    {'chave': '002', 'titulo': '1984', 'autor': 'George Orwell', 'ano': 1949},
    {'chave': '003', 'titulo': 'O Pequeno Príncipe', 'autor': 'Antoine de Saint-Exupéry', 'ano': 1943},
    {'chave': '004', 'titulo': 'Dom Quixote', 'autor': 'Miguel de Cervantes', 'ano': 1605},
    {'chave': '005', 'titulo': 'A Revolução dos Bichos', 'autor': 'George Orwell', 'ano': 1945},
    {'chave': '006', 'titulo': 'O Hobbit', 'autor': 'J.R.R. Tolkien', 'ano': 1937},
    {'chave': '007', 'titulo': 'O Código Da Vinci', 'autor': 'Dan Brown', 'ano': 2003},
    {'chave': '008', 'titulo': 'O Alquimista', 'autor': 'Paulo Coelho', 'ano': 1988},
    {'chave': '009', 'titulo': 'A Menina que Roubava Livros', 'autor': 'Markus Zusak', 'ano': 2005},
    {'chave': '010', 'titulo': 'O Diário de Anne Frank', 'autor': 'Anne Frank', 'ano': 1947}
]

while True:

    print("╔════════════════════════════════╗")
    print("║           BIBLIOTECA           ║")
    print("║                                ║")
    print("║       1. Cadastro              ║")
    print("║       2. Consultar             ║")
    print("║       3. Listar livros         ║")
    print("║       4. Sair                  ║")
    print("╚════════════════════════════════╝")

    opcoes = int(input("Escolha uma opção: "))

    os.system('cls' if os.name == 'nt' else 'clear')

    match opcoes:

        case 1:
            print("Qual o nome do livro?", end=" ")
            titulo = input()

            print("Qual o autor do livro?", end=" ")
            autor = input()

            print("Qual o ano de publicação do livro?", end=" ")
            ano = int(input())

            chave = f"{len(livro) + 1:03d}"
            novo_livro = {
                'chave': chave,
                'titulo': titulo,
                'autor': autor,
                'ano': ano
            }

            livro.append(novo_livro)

            for i in tqdm(
                range(100),
                desc="Cadastrando livro",
                ncols=100,
                bar_format="{l_bar}{bar}| {n_fmt}/{total_fmt}"
            ):
                time.sleep(0.01)

            print(f"\nLivro '{titulo}' cadastrado com sucesso!")
            print(f"ID do livro: {chave}")

            input("\nPressione Enter para continuar...")

        case 2:
            print("Qual o ID do Livro?", end=" ")
            chave = input()

            encontrado = None

            for item in livro:
                if item['chave'] == chave:
                    encontrado = item
                    break

            if encontrado is None:
                print("\nLivro não encontrado!")
            else:
                conteudo = (
                    f"Título: {encontrado['titulo']}\n"
                    f"Autor: {encontrado['autor']}\n"
                    f"Ano: {encontrado['ano']}"
                )

                painel = Panel(
                    conteudo,
                    title="CONSULTA",
                    title_align="center",
                    box=DOUBLE,
                    width=50
                )

                console.print(painel)

            input("\nPressione Enter para continuar...")

        case 3:
            print("╔══════════════════════════════════════════════════╗")
            print("║                 LIVROS CADASTRADOS              ║")
            print("╚══════════════════════════════════════════════════╝")

            for item in livro:
                print(
                    f"{item['chave']} - "
                    f"{item['titulo']} | "
                    f"{item['autor']} | "
                    f"{item['ano']}"
                )

            input("\nPressione Enter para continuar...")

        case 4:
            print("Saindo da biblioteca...")
            break

        case _:
            print("Opção inválida!")
            input("\nPressione Enter para continuar...")