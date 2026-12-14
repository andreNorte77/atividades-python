class Aluno:
    def __init__(self, Nome, Idade, Curso):
        self.Nome = Nome
        self.Idade = Idade
        self.Curso = Curso
       

    def exibir_dados(self):
        print("=== DADOS DOS ALUNOS ===")
        print("                        ")
        print("Nome:", self.Nome        )
        print("Nome:", self.Idade       )
        print("Nome:", self.Curso       )
        print("                        ")
        print("Nome:", self.Nome        )
        print("Nome:", self.Idade       )
        print("Nome:", self.Curso       )


        
joao = Aluno("Joao", "18", "Técnico em Informática")
Maria = Aluno("Maria", "20", "Administração")

joao.exibir_dados()
Maria.exibir_dados()