from django.contrib import messages
from django.shortcuts import render, redirect
from .forms import (ClienteForm, ProdutoForm, VendaForm, ItemVendaForm, BuscaNomeForm,
                    CategoriaForm, FaixaPrecoForm, ClienteBuscaForm, PeriodoForm, VendaBuscaForm)
from .models import Cliente, Produto, Venda, Item_Venda


def index(request):
    context = {
        'total_clientes': Cliente.objects.count(),
        'total_produtos': Produto.objects.count(),
        'total_vendas': Venda.objects.count(),
        'estoque_baixo': Produto.objects.filter(quantidade__lt=5).count(),
        'ultimas_vendas': Venda.objects.select_related('cliente_cpf').order_by('-data', '-id')[:5],
    }
    return render(request, 'index.html', context)


def _cadastro(request, form_class, template, success_message, **kwargs):
    if request.method == 'POST':
        form = form_class(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, success_message)
            return redirect(kwargs.get('redirect_name', 'index'))
        messages.error(request, 'Confira os campos destacados e tente novamente.')
    else:
        form = form_class()
    return render(request, template, {'form': form, 'titulo': kwargs.get('titulo', 'Cadastrar'), 'descricao': kwargs.get('descricao', '')})


def cadastra_cliente(request):
    return _cadastro(request, ClienteForm, 'formulario.html', 'Cliente e usuário cadastrados com sucesso!', titulo='Cadastrar cliente', descricao='O acesso do cliente será criado junto com o cadastro.', redirect_name='clientes')


def cadastra_produto(request):
    return _cadastro(request, ProdutoForm, 'formulario.html', 'Produto cadastrado com sucesso!', titulo='Cadastrar produto', descricao='Adicione os dados e uma imagem do produto.', redirect_name='produtos')


def cadastra_venda(request):
    return _cadastro(request, VendaForm, 'formulario.html', 'Venda cadastrada com sucesso!', titulo='Cadastrar venda', descricao='Selecione um cliente já cadastrado.', redirect_name='vendas')


def cadastra_item(request):
    return _cadastro(request, ItemVendaForm, 'formulario.html', 'Item de venda cadastrado com sucesso!', titulo='Cadastrar item de venda', descricao='Vincule o produto a uma venda existente.', redirect_name='itens')


def cadastra_usuario(request):
    # O cadastro de cliente já cria seu usuário vinculado, evitando contas órfãs.
    return redirect('cadastra_cliente')


def consulta(request, tipo):
    titulo = ''
    registros = []
    form = None
    colunas = []
    template = 'consulta.html'

    if tipo == 'clientes':
        titulo, colunas = 'Todos os clientes', ['CPF', 'Nome', 'Telefone', 'E-mail']
        registros = Cliente.objects.select_related('usuario').all().order_by('nome')
        linhas = lambda x: [x.cpf, x.nome, x.telefone, x.email]
    elif tipo == 'cliente_nome':
        titulo, colunas, form = 'Consultar cliente por nome', ['CPF', 'Nome', 'Telefone', 'E-mail'], BuscaNomeForm(request.GET or None)
        registros = Cliente.objects.all().order_by('nome')
        if form.is_valid() and form.cleaned_data.get('nome'):
            registros = registros.filter(nome__icontains=form.cleaned_data['nome'])
        linhas = lambda x: [x.cpf, x.nome, x.telefone, x.email]
    elif tipo == 'produtos':
        titulo, colunas = 'Todos os produtos', ['Nome', 'Categoria', 'Valor', 'Estoque']
        registros = Produto.objects.all().order_by('nome')
        linhas = lambda x: [x.nome, x.get_cat_produto_display(), f'R$ {x.valor:.2f}', x.quantidade]
    elif tipo == 'categoria':
        titulo, colunas, form = 'Produtos por categoria', ['Nome', 'Categoria', 'Valor', 'Estoque'], CategoriaForm(request.GET or None)
        registros = Produto.objects.all().order_by('nome')
        if form.is_valid() and form.cleaned_data.get('categoria'):
            registros = registros.filter(cat_produto=form.cleaned_data['categoria'])
        linhas = lambda x: [x.nome, x.get_cat_produto_display(), f'R$ {x.valor:.2f}', x.quantidade]
    elif tipo == 'preco':
        titulo, colunas, form = 'Produtos por faixa de preço', ['Nome', 'Categoria', 'Valor', 'Estoque'], FaixaPrecoForm(request.GET or None)
        registros = Produto.objects.all().order_by('valor')
        if form.is_valid():
            if form.cleaned_data.get('minimo') is not None: registros = registros.filter(valor__gte=form.cleaned_data['minimo'])
            if form.cleaned_data.get('maximo') is not None: registros = registros.filter(valor__lte=form.cleaned_data['maximo'])
        linhas = lambda x: [x.nome, x.get_cat_produto_display(), f'R$ {x.valor:.2f}', x.quantidade]
    elif tipo == 'vendas':
        titulo, colunas = 'Todas as vendas', ['Código', 'Cliente', 'Data', 'Valor total', 'Pagamento']
        registros = Venda.objects.select_related('cliente_cpf').all().order_by('-data', '-id')
        linhas = lambda x: [x.id, x.cliente_cpf.nome, x.data.strftime('%d/%m/%Y'), f'R$ {x.valor_total:.2f}', x.get_forma_pagamento_display()]
    elif tipo == 'vendas_cliente':
        titulo, colunas, form = 'Vendas por cliente', ['Código', 'Cliente', 'Data', 'Valor total', 'Pagamento'], ClienteBuscaForm(request.GET or None)
        registros = Venda.objects.select_related('cliente_cpf').none()
        if form.is_valid() and form.cleaned_data.get('cliente'):
            registros = Venda.objects.select_related('cliente_cpf').filter(cliente_cpf=form.cleaned_data['cliente']).order_by('-data')
        linhas = lambda x: [x.id, x.cliente_cpf.nome, x.data.strftime('%d/%m/%Y'), f'R$ {x.valor_total:.2f}', x.get_forma_pagamento_display()]
    elif tipo == 'periodo':
        titulo, colunas, form = 'Vendas por período', ['Código', 'Cliente', 'Data', 'Valor total', 'Pagamento'], PeriodoForm(request.GET or None)
        registros = Venda.objects.select_related('cliente_cpf').all().order_by('-data')
        if form.is_valid():
            if form.cleaned_data.get('inicio'): registros = registros.filter(data__gte=form.cleaned_data['inicio'])
            if form.cleaned_data.get('fim'): registros = registros.filter(data__lte=form.cleaned_data['fim'])
        linhas = lambda x: [x.id, x.cliente_cpf.nome, x.data.strftime('%d/%m/%Y'), f'R$ {x.valor_total:.2f}', x.get_forma_pagamento_display()]
    elif tipo == 'itens':
        titulo, colunas, form = 'Itens de uma venda', ['Venda', 'Produto', 'Quantidade', 'Preço unitário'], VendaBuscaForm(request.GET or None)
        registros = Item_Venda.objects.select_related('venda', 'produto').none()
        if form.is_valid() and form.cleaned_data.get('venda'):
            registros = Item_Venda.objects.select_related('venda', 'produto').filter(venda=form.cleaned_data['venda'])
        linhas = lambda x: [f'#{x.venda_id}', x.produto.nome, x.quantidade_Item, f'R$ {x.preco_unitario:.2f}']
    elif tipo == 'estoque':
        titulo, colunas = 'Produtos com estoque baixo (menos de 5)', ['Nome', 'Categoria', 'Valor', 'Estoque']
        registros = Produto.objects.filter(quantidade__lt=5).order_by('quantidade', 'nome')
        linhas = lambda x: [x.nome, x.get_cat_produto_display(), f'R$ {x.valor:.2f}', x.quantidade]
    else:
        return redirect('index')

    dados = [linhas(item) for item in registros]
    return render(request, template, {'titulo': titulo, 'colunas': colunas, 'linhas': dados, 'form': form, 'total': len(dados)})
