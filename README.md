# Sistema de vendas - app.pedidos

Sistema criado para controle financeiro e de estoque de uma empresa de comercio de roupas fitness

# Tecnologias:
python
MySQL
mysql connector-python

# Funcionalidades
- Adicionar pedidos
- editar pedidos
- remover pedidos
- listar pedidos

# Como rodar
1. instale as dependencias - pip install mysql-connector-python

2. Cria um bando de dados no MySQL e sua tabela
CREATE DATABASE sistema_vendas;
USE sistema_vendas;

CREATE TABLE pedidos (
    id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    produto VARCHAR(100) NOT NULL,
    quantidade INT NOT NULL,
    preco DECIMAL(10,2) NOT NULL
);

3. Configurar a conexão em database.py com seu usuario e senha do mysql

4. Executar o programa:
python projeto.py