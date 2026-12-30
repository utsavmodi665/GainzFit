from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [migrations.CreateModel(name='GymTourRequest', fields=[
        ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
        ('name', models.CharField(max_length=120)), ('email', models.EmailField(max_length=254)),
        ('phone', models.CharField(blank=True, max_length=20)), ('preferred_date', models.DateField()),
        ('preferred_time', models.CharField(max_length=30)), ('notes', models.TextField(blank=True)),
        ('created_at', models.DateTimeField(auto_now_add=True)),
    ])]
