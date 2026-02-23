from os import environ
from neo4j import GraphDatabase
from cor import Cor
from pais import Pais

def main():
    AUTH = ( environ.get('NEO4J_USERNAME'), environ.get('NEO4J_PASSWORD') )
    driver = GraphDatabase.driver( 'neo4j://127.0.0.1:7687', auth=AUTH )
    session = driver.session(database='bandeiras')
    verde, amarelo, azul, branco, vermelho = [
        Cor('Verde',    '#00FF00', session),
        Cor('Amarelo',  '#FFFF00', session),
        Cor('Azul',     '#0000FF', session),
        Cor('Branco',   '#FFFFFF', session),
        Cor('Vermelho', '#FF0000', session)
    ]
    Pais('BR',  'Brasil',         session).bandeira([verde, amarelo, azul, branco])
    Pais('EUA', 'Estados Unidos', session).bandeira([vermelho, azul, branco])
    Pais('ITA', 'Italia',         session).bandeira([verde, vermelho, branco])
    Pais('POR', 'Portugal',       session).bandeira([verde, vermelho])
    Pais('FRA', 'França',         session).bandeira([azul, branco, vermelho])
    Pais('JPN', 'Japão',          session).bandeira([branco, vermelho])
    Pais('MEX', 'México',         session).bandeira([verde, vermelho, branco])
    Pais('ARG', 'Argentina',      session).bandeira([azul, branco])
    Pais('CAN', 'Canadá',         session).bandeira([vermelho, branco])
    Pais('VEN', 'Venezuela',      session).bandeira([azul, vermelho, amarelo])
    Pais('COL', 'Colômbia',       session).bandeira([azul, vermelho, amarelo])
    driver.close()

print('--- Gravando dados ---')
main()
print('**** SUCESSO!!! ****')