# Vitrine Off — Sistema de gerenciamento de loja de roupas

Projeto acadêmico desenvolvido com Django, Python, templates HTML, CSS e MySQL.

## Requisitos
- Python 3.10 ou superior
- MySQL Server em execução
- Dependências de `requirements.txt` (o PyMySQL evita a necessidade de compilar o driver MySQL no Windows)

## 1. Preparar o ambiente
No terminal, dentro da pasta que contém `manage.py`:

```bash
python -m venv venv
```

Windows:
```bash
venv\Scripts\activate
```

Linux/macOS:
```bash
source venv/bin/activate
```

Instale as dependências:
```bash
pip install -r requirements.txt
```

## 2. Criar o banco MySQL
Entre no MySQL e execute:

```sql
CREATE DATABASE vitrineoff CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

As configurações padrão do projeto são banco `vitrineoff`, usuário `root`, senha `1234`, host `localhost` e porta `3306`. Se forem diferentes no seu computador, defina as variáveis `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST` e `DB_PORT` antes de iniciar o Django.

## 3. Criar as tabelas
```bash
python manage.py migrate
```

## 4. Criar dados demonstrativos
```bash
python manage.py seed_demo
```

O comando cria pelo menos 10 clientes, produtos, vendas e itens de venda, com imagens demonstrativas para os produtos. Os usuários de demonstração seguem o padrão `demo_cliente_1` até `demo_cliente_10`; a senha inicial é `demo12345`.

## 5. Executar
```bash
python manage.py runserver
```
Abra http://127.0.0.1:8000/.

## Funcionalidades
### Cadastros
- Cliente (o usuário de acesso é criado junto com o cliente)
- Produto com imagem
- Venda
- Item de venda

### Consultas exigidas
1. Todos os clientes
2. Cliente por nome
3. Todos os produtos
4. Produtos por categoria
5. Produtos por faixa de preço
6. Todas as vendas
7. Vendas por cliente
8. Vendas por período
9. Itens de uma venda
10. Produtos com estoque inferior a 5 unidades

Todas as consultas usam o Django ORM (`all`, `filter`, `select_related`, `order_by`, entre outros).

## Observações
- O cadastro de cliente cria também o usuário relacionado e armazena a senha com hash usando `create_user`.
- O arquivo SQLite que veio no projeto original foi mantido apenas como cópia; a configuração ativa utiliza MySQL.
- Para ambiente de produção, altere `SECRET_KEY`, desative `DEBUG` e restrinja `ALLOWED_HOSTS`.
