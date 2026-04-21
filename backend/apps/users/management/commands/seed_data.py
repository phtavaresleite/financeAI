from datetime import date, timedelta
from decimal import Decimal
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from apps.categories.models import Category
from apps.transactions.models import Transaction
import random

User = get_user_model()


class Command(BaseCommand):
    help = 'Creates sample data for testing'

    def handle(self, *args, **options):
        if User.objects.filter(username='demo').exists():
            self.stdout.write(self.style.WARNING('Demo user already exists. Skipping...'))
            return

        user = User.objects.create_user(
            username='demo',
            email='demo@financeai.com',
            password='demo123456',
            first_name='Demo',
            last_name='User'
        )
        self.stdout.write(f'Created user: demo / demo123456')

        categories = {
            'salario': Category.objects.create(user=user, name='Salário', type='income', color='#10b981'),
            'freelance': Category.objects.create(user=user, name='Freelance', type='income', color='#3b82f6'),
            'aluguel': Category.objects.create(user=user, name='Aluguel', type='expense', color='#ef4444'),
            'alimentacao': Category.objects.create(user=user, name='Alimentação', type='expense', color='#f59e0b'),
            'transporte': Category.objects.create(user=user, name='Transporte', type='expense', color='#8b5cf6'),
            'lazer': Category.objects.create(user=user, name='Lazer', type='expense', color='#ec4899'),
            'contas': Category.objects.create(user=user, name='Contas', type='expense', color='#06b6d4'),
            'outros': Category.objects.create(user=user, name='Outros', type='expense', color='#6b7280'),
        }

        today = date.today()
        for i in range(90):
            tx_date = today - timedelta(days=i)

            if i % 30 == 0:
                Transaction.objects.create(
                    user=user,
                    category=categories['salario'],
                    description='Salário mensal',
                    amount=Decimal('5000.00'),
                    type='income',
                    status='paid',
                    date=tx_date
                )

            if random.random() > 0.7:
                Transaction.objects.create(
                    user=user,
                    category=categories['freelance'],
                    description=f'Projeto freelance #{random.randint(1, 10)}',
                    amount=Decimal(str(random.randint(500, 2000))),
                    type='income',
                    status='paid',
                    date=tx_date
                )

            if random.random() > 0.5:
                Transaction.objects.create(
                    user=user,
                    category=random.choice([categories['aluguel'], categories['alimentacao'], categories['transporte']]),
                    description=['Mercado', 'Restaurante', 'Uber', 'Gasolina'][random.randint(0, 3)],
                    amount=Decimal(str(random.randint(50, 500))),
                    type='expense',
                    status='paid',
                    date=tx_date
                )

            if random.random() > 0.8:
                Transaction.objects.create(
                    user=user,
                    category=random.choice([categories['lazer'], categories['outros']]),
                    description=['Cinema', 'Bar', 'Presente', 'Assinatura'][random.randint(0, 3)],
                    amount=Decimal(str(random.randint(30, 200))),
                    type='expense',
                    status='paid',
                    date=tx_date
                )

        self.stdout.write(self.style.SUCCESS(f'Created {Transaction.objects.filter(user=user).count()} transactions'))