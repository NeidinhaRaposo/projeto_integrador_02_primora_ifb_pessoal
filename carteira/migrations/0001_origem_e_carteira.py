# Gerada pelo Django 6.1.3 em 2026-12-22 18:49

import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):
    """Cria a carteira individual e os três registros históricos do ETL."""

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Auditoria',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('id_cliente', models.CharField(db_index=True, max_length=20, verbose_name='código na origem')),
                ('campo_alterado', models.CharField(max_length=64, verbose_name='coluna')),
                ('motivo_alteracao', models.TextField(verbose_name='critério aplicado')),
                ('valor_original', models.TextField(blank=True, null=True, verbose_name='antes')),
                ('valor_tratado', models.TextField(blank=True, null=True, verbose_name='depois')),
                ('data_registro', models.DateTimeField(auto_now_add=True, null=True)),
            ],
        ),
        migrations.CreateModel(
            name='ClienteOriginal',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('id_cliente', models.CharField(max_length=20, unique=True)),
                ('dados_originais', models.JSONField()),
                ('data_importacao', models.DateTimeField(auto_now_add=True)),
            ],
        ),
        migrations.CreateModel(
            name='Inconsistencia',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('id_cliente', models.CharField(db_index=True, max_length=20)),
                ('campo', models.CharField(max_length=100)),
                ('valor_original', models.TextField(blank=True, null=True)),
                ('valor_tratado', models.TextField(blank=True, null=True)),
                ('tipo_inconsistencia', models.TextField()),
                ('data_registro', models.DateTimeField(auto_now_add=True)),
            ],
        ),
        migrations.CreateModel(
            name='Vendedor',
            fields=[
                ('id_vendedor', models.BigAutoField(primary_key=True, serialize=False)),
                ('nome_vendedor', models.CharField(max_length=150, verbose_name='nome do vendedor')),
            ],
            options={
                'verbose_name_plural': 'vendedores',
                'ordering': ('nome_vendedor', 'id_vendedor'),
            },
        ),
        migrations.CreateModel(
            name='Cliente',
            fields=[
                ('id_cliente', models.SlugField(max_length=20, primary_key=True, serialize=False, verbose_name='código do cliente')),
                ('razao_social', models.CharField(max_length=255, verbose_name='razão social')),
                ('data_cadastro_normalizado', models.DateField(verbose_name='data de cadastro')),
                ('cnpj_normalizado', models.CharField(db_index=True, max_length=14, verbose_name='CNPJ')),
                ('email', models.EmailField(blank=True, max_length=254, null=True, verbose_name='e-mail')),
                ('telefone_normalizado', models.CharField(blank=True, max_length=32, null=True, verbose_name='telefone')),
                ('cep_normalizado', models.CharField(blank=True, max_length=8, null=True, verbose_name='CEP')),
                ('bairro_normalizado', models.CharField(blank=True, max_length=160, null=True, verbose_name='bairro')),
                ('chave_bairro', models.TextField(default='', editable=False)),
                ('vendedor', models.ForeignKey(on_delete=django.db.models.deletion.RESTRICT, related_name='carteira', to='carteira.vendedor')),
            ],
            options={
                'ordering': ('id_cliente',),
            },
        ),
    ]
