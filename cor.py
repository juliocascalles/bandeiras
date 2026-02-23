class Cor:
    def __init__(self, nome: str, hexadecimal: str, conexao):
        conexao.run(
            'MERGE (:Cor {nome: $nome, hexadecimal: $hexadecimal})',
            nome=nome, hexadecimal=hexadecimal
        )
        self.conexao, self.nome, self.hexadecimal = conexao, nome, hexadecimal

    def paises(self) -> list:
        records = self.conexao.run('''
            MATCH(p:Pais)-->(c:Cor) WHERE c.nome = $nome RETURN p
        ''', nome=self.nome)
        return [R.data()['p']['nome'] for R in records]
