from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [migrations.CreateModel(name='PersonalTrainingRequest', fields=[
        ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
        ('name', models.CharField(max_length=120)), ('email', models.EmailField(max_length=254)),
        ('phone', models.CharField(blank=True, max_length=20)), ('goal', models.CharField(max_length=160)),
        ('preferred_time', models.CharField(blank=True, max_length=50)), ('message', models.TextField(blank=True)),
        ('created_at', models.DateTimeField(auto_now_add=True)),
    ])]
