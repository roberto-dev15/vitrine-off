# Vitrine Off — Sistema de Gerenciamento de Loja de Roupas

Sistema web desenvolvido como projeto final da unidade curricular de Programação Web do Curso Técnico em Informática do Instituto Federal de Santa Catarina (IFSC).

O **Vitrine Off** é uma aplicação para gerenciamento de uma loja de roupas, desenvolvida utilizando Python, Django, HTML, CSS e MySQL.

## 1. Tecnologias utilizadas

- **Python:** linguagem utilizada no desenvolvimento da aplicação.
- **Django 4.2:** framework responsável pela estrutura e funcionamento do sistema.
- **MySQL:** sistema gerenciador do banco de dados.
- **HTML5:** estruturação das páginas.
- **CSS3:** estilização e organização da interface.
- **Pillow:** processamento e armazenamento de imagens dos produtos.
- **PyMySQL:** biblioteca utilizada na conexão com o banco de dados MySQL.

## 2. Funcionamento do sistema

O sistema possui uma página inicial que funciona como painel de controle, apresentando informações gerais da loja, como quantidade de clientes cadastrados, produtos disponíveis, vendas registradas e produtos com estoque baixo.

A navegação é organizada por meio de um menu lateral, que permite acessar os cadastros e as consultas disponíveis.

### 2.1 Cadastros

O sistema disponibiliza quatro funcionalidades principais de cadastro:

- **Clientes:** permite cadastrar informações pessoais, endereço e dados de contato. Ao cadastrar um cliente, um usuário de acesso é criado automaticamente e associado a ele.
- **Produtos:** permite cadastrar nome, categoria, preço, quantidade em estoque e imagem do produto.
- **Vendas:** permite registrar uma venda, selecionando um cliente previamente cadastrado, data, valor total, forma de pagamento e desconto.
- **Itens de venda:** permite associar produtos a vendas existentes, informando quantidade e preço unitário.

Os cadastros são realizados por meio de formulários próprios da aplicação, com validação dos campos e armazenamento das informações no banco de dados.

### 2.2 Consultas

O sistema disponibiliza dez funcionalidades de consulta:

1. **Todos os clientes:** apresenta nome, CPF, telefone e e-mail dos clientes cadastrados.
2. **Cliente por nome:** permite pesquisar clientes utilizando seu nome.
3. **Todos os produtos:** apresenta nome, categoria, valor e quantidade em estoque.
4. **Produtos por categoria:** permite filtrar os produtos de acordo com a categoria selecionada.
5. **Produtos por faixa de preço:** permite consultar produtos utilizando valores mínimo e máximo.
6. **Todas as vendas:** apresenta código, cliente, data, valor total e forma de pagamento.
7. **Vendas por cliente:** apresenta as vendas realizadas por um cliente específico.
8. **Vendas por período:** permite consultar vendas realizadas entre duas datas.
9. **Itens de uma venda:** apresenta os produtos, quantidades e preços unitários associados a uma venda.
10. **Produtos com estoque baixo:** apresenta produtos cuja quantidade em estoque é inferior a cinco unidades.

As consultas utilizam o Django ORM para realizar operações de filtragem, ordenação e recuperação dos registros diretamente do banco de dados.

## 3. Estrutura do projeto

O projeto está organizado da seguinte maneira:

- `vitrineoff/`: contém as configurações gerais do projeto Django, incluindo configurações do banco de dados e rotas principais.
- `venda/`: aplicação responsável pelas funcionalidades do sistema.
  - `models.py`: definição dos modelos e relacionamentos do banco de dados.
  - `forms.py`: definição dos formulários de cadastro e pesquisa.
  - `views.py`: implementação da lógica de funcionamento, cadastros e consultas.
  - `templates/`: páginas HTML utilizadas pela aplicação.
  - `static/css/style.css`: arquivo de estilização compartilhado pelas páginas.
  - `management/commands/seed_demo.py`: comando para geração de registros demonstrativos.
  - `migrations/`: arquivos de migração responsáveis pela criação e atualização das tabelas.
- `manage.py`: ferramenta de gerenciamento do projeto Django.
- `requirements.txt`: lista de dependências necessárias para execução.
- `.env.example`: exemplo das variáveis de ambiente utilizadas na configuração do banco de dados.

## 4. Banco de dados

O sistema utiliza MySQL como banco de dados principal.

Foram definidos cinco modelos:

- **Usuario:** representa os usuários do sistema.
- **Cliente:** armazena os dados dos clientes e possui relacionamento individual com Usuario.
- **Produto:** armazena as informações dos produtos disponíveis na loja.
- **Venda:** registra as vendas e possui relacionamento com Cliente.
- **Item_Venda:** relaciona os produtos às vendas, armazenando quantidade e preço unitário.

Os relacionamentos entre os modelos permitem manter a integridade das informações e associar corretamente clientes, vendas e produtos.

## 5. Instalação e execução

Para executar o projeto em um ambiente local, siga as etapas abaixo.

### 5.1 Pré-requisitos

Antes de iniciar, é necessário possuir:

- Python instalado.
- MySQL Server instalado e em execução.
- Git (opcional).
- Um editor de código, como Visual Studio Code.

### 5.2 Preparação do ambiente

Abra o terminal na pasta principal do projeto, onde está localizado o arquivo `manage.py`.

Crie um ambiente virtual:

```bash
python -m venv venv
```

Ative o ambiente virtual:

**Windows:**

```bash
venv\Scripts\activate
```

**Linux/macOS:**

```bash
source venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

### 5.3 Configuração do banco de dados

No MySQL, crie o banco de dados utilizado pela aplicação:

```sql
CREATE DATABASE vitrineoff;
```

Configure as credenciais de acesso ao banco de dados de acordo com as variáveis disponíveis no arquivo `.env.example` e com as configurações do projeto em `settings.py`.

Certifique-se de que o usuário configurado possua permissões para acessar e modificar o banco de dados.

### 5.4 Criação das tabelas

Com o banco de dados configurado, execute as migrações do Django:

```bash
python manage.py migrate
```

Esse comando cria as tabelas necessárias para o funcionamento do sistema.

### 5.5 Inicialização do servidor

Para iniciar a aplicação, execute:

```bash
python manage.py runserver
```

Após a inicialização, acesse o sistema pelo navegador:

`http://127.0.0.1:8000/`

## 6. Dados demonstrativos (seed_demo)

O projeto possui um comando personalizado chamado `seed_demo`, desenvolvido para facilitar a demonstração e os testes das funcionalidades do sistema.

Esse comando realiza automaticamente a inserção de dados fictícios no banco de dados, criando:

- 10 clientes;
- 10 produtos;
- 10 vendas;
- 10 itens de venda.

Também são geradas imagens demonstrativas para os produtos, utilizando a biblioteca Pillow.

### Como executar

Com o ambiente virtual ativado, as dependências instaladas e o banco de dados configurado, execute:

```bash
python manage.py seed_demo
```

Após a execução, os registros estarão disponíveis no sistema e poderão ser visualizados por meio das consultas e do painel inicial.

### Usuários demonstrativos

O comando também cria usuários para os clientes demonstrativos, seguindo o padrão:

- **Usuários:** `demo_cliente_1` até `demo_cliente_10`.
- **Senha inicial:** `demo12345`.

### Observações

- A execução do comando é opcional.
- Os dados também podem ser inseridos manualmente pelos formulários da aplicação.
- O comando utiliza verificações para evitar a duplicação dos registros demonstrativos em execuções posteriores.
- As imagens geradas ficam armazenadas localmente na pasta `media/`.
- A pasta `media/` deve ser incluída na entrega do projeto para preservar as imagens dos produtos já cadastrados.

## 7. Considerações finais

O Vitrine Off foi desenvolvido com o objetivo de aplicar os conhecimentos adquiridos durante a unidade curricular de Programação Web, utilizando o framework Django para desenvolver uma aplicação web integrada a um banco de dados relacional.

O sistema reúne funcionalidades de cadastro, gerenciamento e consulta de informações, proporcionando uma estrutura organizada para o gerenciamento de uma loja de roupas.