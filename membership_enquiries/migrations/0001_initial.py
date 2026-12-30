from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [migrations.CreateModel(name='MembershipEnquiry', fields=[
        ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
        ('name', models.CharField(max_length=120)), ('email', models.EmailField(max_length=254)),
        ('phone', models.CharField(blank=True, max_length=20)), ('membership_interest', models.CharField(blank=True, max_length=100)),
        ('message', models.TextField(blank=True)), ('created_at', models.DateTimeField(auto_now_add=True)),
    ])]
