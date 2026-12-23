from django.db import migrations


class Migration(migrations.Migration):
    """Registra o plural usado pelo Admin sem alterar tabelas ou dados de negócio."""

    dependencies = [
        ('carteira', '0001_origem_e_carteira'),
    ]

    operations = [
        migrations.AlterModelOptions(
            name='clienteoriginal',
            options={'verbose_name_plural': 'clientes originais'},
        ),
    ]
