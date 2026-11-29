from django import forms
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.db import transaction
from .models import Cliente, Produto, Venda, Item_Venda

Usuario = get_user_model()

class ClienteForm(forms.Form):
    username = forms.CharField(label='Usuário de acesso', max_length=150)
    senha = forms.CharField(label='Senha', widget=forms.PasswordInput, min_length=6)
    cpf = forms.CharField(label='CPF (somente números)', max_length=11, min_length=11)
    nome = forms.CharField(label='Nome completo', max_length=60)
    telefone = forms.CharField(label='Telefone', max_length=13)
    email = forms.EmailField(label='E-mail')
    logradouro = forms.CharField(label='Logradouro', max_length=60)
    numero = forms.IntegerField(label='Número', min_value=0)
    sexo = forms.ChoiceField(label='Sexo', choices=Cliente.SEXO_CHOICES)

    def clean_cpf(self):
        cpf = self.cleaned_data['cpf'].strip()
        if not cpf.isdigit():
            raise ValidationError('Informe o CPF usando somente números.')
        if Cliente.objects.filter(cpf=cpf).exists():
            raise ValidationError('Já existe um cliente com esse CPF.')
        return cpf

    def clean_username(self):
        username = self.cleaned_data['username'].strip()
        if Usuario.objects.filter(username=username).exists():
            raise ValidationError('Esse nome de usuário já está em uso.')
        return username

    def clean_email(self):
        email = self.cleaned_data['email'].lower().strip()
        if Cliente.objects.filter(email__iexact=email).exists():
            raise ValidationError('Já existe um cliente com esse e-mail.')
        return email

    def clean_telefone(self):
        telefone = self.cleaned_data['telefone'].strip()
        if Cliente.objects.filter(telefone=telefone).exists():
            raise ValidationError('Já existe um cliente com esse telefone.')
        return telefone

    @transaction.atomic
    def save(self):
        data = self.cleaned_data
        usuario = Usuario.objects.create_user(
            username=data['username'], password=data['senha'], tipo_usuario='CLIENTE'
        )
        return Cliente.objects.create(
            usuario=usuario, cpf=data['cpf'], nome=data['nome'], telefone=data['telefone'],
            email=data['email'], logradouro=data['logradouro'], numero=data['numero'], sexo=data['sexo']
        )

class ProdutoForm(forms.ModelForm):
    class Meta:
        model = Produto
        fields = ['nome', 'valor', 'quantidade', 'imagem', 'cat_produto']
        widgets = {'valor': forms.NumberInput(attrs={'step': '0.01', 'min': '0.01'})}

class VendaForm(forms.ModelForm):
    class Meta:
        model = Venda
        fields = ['cliente_cpf', 'data', 'valor_total', 'forma_pagamento', 'desconto']
        widgets = {
            'data': forms.DateInput(attrs={'type': 'date'}),
            'valor_total': forms.NumberInput(attrs={'step': '0.01', 'min': '0'}),
            'desconto': forms.NumberInput(attrs={'min': '0'}),
        }

class ItemVendaForm(forms.ModelForm):
    class Meta:
        model = Item_Venda
        fields = ['venda', 'produto', 'quantidade_Item', 'preco_unitario']
        widgets = {'preco_unitario': forms.NumberInput(attrs={'step': '0.01', 'min': '0.01'})}

class BuscaNomeForm(forms.Form):
    nome = forms.CharField(label='Nome do cliente', max_length=60, required=False)

class CategoriaForm(forms.Form):
    categoria = forms.ChoiceField(label='Categoria', choices=[('', 'Todas as categorias')] + list(Produto.CATEGORIA_PRODUTOS), required=False)

class FaixaPrecoForm(forms.Form):
    minimo = forms.DecimalField(label='Preço mínimo', min_value=0, required=False, decimal_places=2, max_digits=8)
    maximo = forms.DecimalField(label='Preço máximo', min_value=0, required=False, decimal_places=2, max_digits=8)
    def clean(self):
        data = super().clean()
        if data.get('minimo') is not None and data.get('maximo') is not None and data['minimo'] > data['maximo']:
            raise ValidationError('O preço mínimo não pode ser maior que o máximo.')
        return data

class ClienteBuscaForm(forms.Form):
    cliente = forms.ModelChoiceField(label='Cliente', queryset=Cliente.objects.order_by('nome'), required=False)

class PeriodoForm(forms.Form):
    inicio = forms.DateField(label='Data inicial', required=False, widget=forms.DateInput(attrs={'type': 'date'}))
    fim = forms.DateField(label='Data final', required=False, widget=forms.DateInput(attrs={'type': 'date'}))
    def clean(self):
        data = super().clean()
        if data.get('inicio') and data.get('fim') and data['inicio'] > data['fim']:
            raise ValidationError('A data inicial não pode ser posterior à data final.')
        return data

class VendaBuscaForm(forms.Form):
    venda = forms.ModelChoiceField(label='Venda', queryset=Venda.objects.select_related('cliente_cpf').order_by('-data', '-id'), required=False)
