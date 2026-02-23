class Pais:
    def __init__(self, sigla: str, nome: str, conexao):
        conexao.run(
            'MERGE (:Pais {sigla: $sigla, nome: $nome})',
            sigla=sigla, nome=nome, 
        )
        self.sigla, self.nome = sigla, nome
        self.conexao = conexao

    def bandeira(self, cores: list):
        comando = ''' MATCH(p:Pais)WHERE p.sigla=$sigla
                      MATCH(c:Cor)WHERE c.nome=$nome
                      CREATE (p)-[: bandeira]->(c)'''
        for cor in cores:
            self.conexao.run(
                comando, sigla=self.sigla, nome=cor.nome                
            )
