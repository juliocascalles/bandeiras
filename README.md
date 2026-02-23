Programa em Python para manipular grafos no Neo4J
---

### Código-fonte

* O arquivo __main__.py estabelece a conexão com o **Neo4J Desktop** (poderia ser na núvem também);
    * Cria os objetos para as cores
        * Verde
        * Amarelo
        * Branco
        * Vermelho
    * Cria 11 países;
    * Atribui essas cores às bandeiras desses países.
* Em `cor.py`...
    * O objeto é gravado banco de dados;
    * É possível pesquisar quais países tem essa cor em sua bandeira, com o método `paises()`
* Em `pais.py`...
    * O objeto também é gravado banco de dados;
    * Com o método `bandeira`, a lista de cores recebidas é relacionada às cores correspondentes no B.D.
> **ATENÇÃO:** Este programa só deve ser rodado 1 vez para gravar todos os dados de países e cores.

---


### Ativando o banco de dados
* Rode o programa *Neo4J Desktop*;
* Localize o banco de dados bandeiras - Caso não exista, você pode criá-lo;
* Inicie o banco de dados (versão antiga) ou inicie a instância onde o banco está rodando (versão nova);
    * Se for criar o banco, não se esqueça que o nome usado no código fonte é _**bandeiras"**_;
    * Ao definir a senha não se esqueça de atribuí-la à variável de ambiente NEO4J_PASSWORD no seu sistema operacional (O Python irá recuperar esse valor atráves de `environ.get` do módulo **os**);
    * O usuário sugerido é **"neo4j"**; Você pode usar o seu nome ou outro que preferir - Mas não se esqueça de salvar na variável de ambiente NEO4J_USERNAME...
* Você pode fazer as consultas VISUALMENTE no browser, através do endereço http://localhost:7474/browser/
* Na interface, selecione o banco de dados **bandeiras**;
* As consultas devem ser feitas usando a linguagem _Cypher_, similar à SQL, mas ligeriamente diferente:
    * Por exemplo para consultar as cores Brasil, você faria o seguinte:
    ```
    MATCH (p:Pais) -[b:Bandeira]-> (c:Cor)
    WHERE  p.sigla = 'BR' RETURN  p, b, c
    ```
    * Nesta interface, você consegue arrastar os nós (as "tabelas" do banco de dados) de **Países** e **Cores**, além de mudar a formatação para criar uma apresentação visualmente agradável.
---
![](docs/neo4j.png)


> Em _SQL_ ficaria assim...

```sql
            SELECT
                *
            FROM
                Bandeira b
                JOIN Pais p ON (b.pais_id = p.sigla)
                RIGHT JOIN Cor c ON (b.cor_id = c.id)
            WHERE
                p.sigla ='BR'
```


#### A query de grafos é bem simples, né? 😉

---