from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from venda import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('cadastros/clientes/novo/', views.cadastra_cliente, name='cadastra_cliente'),
    path('cadastros/produtos/novo/', views.cadastra_produto, name='cadastra_produto'),
    path('cadastros/vendas/nova/', views.cadastra_venda, name='cadastra_venda'),
    path('cadastros/itens/novo/', views.cadastra_item, name='cadastra_item'),
    path('clientes/', views.consulta, {'tipo': 'clientes'}, name='clientes'),
    path('clientes/pesquisar/', views.consulta, {'tipo': 'cliente_nome'}, name='cliente_nome'),
    path('produtos/', views.consulta, {'tipo': 'produtos'}, name='produtos'),
    path('produtos/categoria/', views.consulta, {'tipo': 'categoria'}, name='categoria'),
    path('produtos/preco/', views.consulta, {'tipo': 'preco'}, name='preco'),
    path('vendas/', views.consulta, {'tipo': 'vendas'}, name='vendas'),
    path('vendas/cliente/', views.consulta, {'tipo': 'vendas_cliente'}, name='vendas_cliente'),
    path('vendas/periodo/', views.consulta, {'tipo': 'periodo'}, name='periodo'),
    path('vendas/itens/', views.consulta, {'tipo': 'itens'}, name='itens'),
    path('produtos/estoque-baixo/', views.consulta, {'tipo': 'estoque'}, name='estoque'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
