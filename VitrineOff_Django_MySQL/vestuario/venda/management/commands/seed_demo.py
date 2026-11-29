from decimal import Decimal
from io import BytesIO
from datetime import date, timedelta
from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from django.contrib.auth import get_user_model
from PIL import Image, ImageDraw
from venda.models import Cliente, Produto, Venda, Item_Venda

Usuario = get_user_model()

class Command(BaseCommand):
    help = 'Cria pelo menos 10 registros demonstrativos em cada cadastro.'

    def handle(self, *args, **options):
        nomes = [
            'Ana Souza','Bruno Lima','Carla Mendes','Daniel Costa','Eduarda Alves',
            'Felipe Rocha','Giovana Martins','Henrique Dias','Isabela Ribeiro','João Pedro'
        ]
        clientes = []
        for i, nome in enumerate(nomes, 1):
            cpf = f'{10000000000+i:011d}'
            username = f'demo_cliente_{i}'
            usuario, _ = Usuario.objects.get_or_create(username=username, defaults={'tipo_usuario':'CLIENTE'})
            if not usuario.password or not usuario.has_usable_password():
                usuario.set_password('demo12345')
                usuario.save()
            cliente, _ = Cliente.objects.get_or_create(cpf=cpf, defaults={
                'usuario': usuario, 'nome': nome, 'telefone': f'4999000{i:04d}',
                'email': f'cliente{i}@exemplo.com', 'logradouro': f'Rua das Flores, {i}',
                'numero': i*10, 'sexo': 'F' if i % 2 else 'M'
            })
            clientes.append(cliente)

        nomes_produtos = [
            ('Camiseta Essencial','CAMISETA','59.90',12),('Camiseta Básica','CAMISETA','39.90',4),
            ('Calça Jeans Reta','CALCA','129.90',8),('Calça Wide Leg','CALCA','149.90',3),
            ('Vestido Floral','VESTIDO','119.90',7),('Vestido Midi','VESTIDO','139.90',2),
            ('Saia Plissada','SAIA','89.90',15),('Saia Jeans','SAIA','99.90',4),
            ('Camiseta Urban','CAMISETA','69.90',9),('Calça Alfaiataria','CALCA','159.90',1)
        ]
        produtos = []
        for i, (nome, categoria, valor, qtd) in enumerate(nomes_produtos, 1):
            produto, created = Produto.objects.get_or_create(nome=nome, defaults={
                'valor': Decimal(valor), 'quantidade': qtd, 'cat_produto': categoria
            })
            if created or not produto.imagem:
                image = Image.new('RGB', (700, 850), (232 + (i*2)%20, 235, 226 + (i*2)%20))
                draw = ImageDraw.Draw(image)
                draw.rounded_rectangle((170, 130, 530, 720), radius=40, fill=(70+i*7, 91+i*5, 72+i*4))
                draw.text((245, 755), 'VITRINE OFF', fill=(50, 55, 48))
                output = BytesIO(); image.save(output, format='PNG')
                produto.imagem.save(f'produto_demo_{i}.png', ContentFile(output.getvalue()), save=True)
            produtos.append(produto)

        pagamentos = ['C','P','D','CQ']
        vendas = []
        for i in range(10):
            valor = produtos[i].valor * (i % 3 + 1)
            venda, _ = Venda.objects.get_or_create(
                cliente_cpf=clientes[i], data=date.today()-timedelta(days=i*2),
                valor_total=valor, forma_pagamento=pagamentos[i % len(pagamentos)],
                desconto=0
            )
            vendas.append(venda)
            if not Item_Venda.objects.filter(venda=venda).exists():
                Item_Venda.objects.create(venda=venda, produto=produtos[i],
                    quantidade_Item=i % 3 + 1, preco_unitario=produtos[i].valor)

        self.stdout.write(self.style.SUCCESS(
            f'Dados demonstrativos prontos: {Cliente.objects.count()} clientes, '
            f'{Produto.objects.count()} produtos, {Venda.objects.count()} vendas e '
            f'{Item_Venda.objects.count()} itens. Senha dos usuários demo: demo12345'
        ))
