from datetime import datetime, timedelta
from decimal import Decimal
from django.db.models import Sum, Avg


class FinancialInsights:
    def __init__(self, user, transactions):
        self.user = user
        self.transactions = transactions

    def generate_all(self):
        insights = []
        
        insights.extend(self.spending_trend())
        insights.extend(self.balance_alert())
        insights.extend(self.category_insights())
        insights.extend(self.income_opportunities())
        
        return sorted(insights, key=lambda x: (x.get('priority', 1), -abs(x.get('change_percent', 0))), reverse=True)

    def spending_trend(self):
        insights = []
        
        this_month_start = datetime.now().replace(day=1).date()
        last_month_start = (this_month_start - timedelta(days=30)).replace(day=1)
        
        this_month = self.transactions.filter(
            date__gte=this_month_start,
            type='expense',
            status='paid'
        ).aggregate(total=Sum('amount'))['total'] or Decimal('0')
        
        last_month = self.transactions.filter(
            date__gte=last_month_start,
            date__lt=this_month_start,
            type='expense',
            status='paid'
        ).aggregate(total=Sum('amount'))['total'] or Decimal('0')
        
        if last_month > 0:
            change = ((float(this_month) - float(last_month)) / float(last_month)) * 100
            
            if abs(change) > 10:
                insights.append({
                    'type': 'trend',
                    'title': 'Variação de gastos',
                    'description': f"Seus gastos {'aumentaram' if change > 0 else 'diminuíram'} {abs(change):.1f}% em relação ao mês passado",
                    'priority': 3 if abs(change) > 25 else 2,
                    'change_percent': round(change, 1),
                    'this_month': float(this_month),
                    'last_month': float(last_month)
                })
        
        return insights

    def balance_alert(self):
        insights = []
        
        total_income = self.transactions.filter(type='income', status='paid').aggregate(total=Sum('amount'))['total'] or Decimal('0')
        total_expense = self.transactions.filter(type='expense', status='paid').aggregate(total=Sum('amount'))['total'] or Decimal('0')
        current_balance = float(total_income - total_expense)
        
        if current_balance < 0:
            insights.append({
                'type': 'alert',
                'title': 'Saldo negativo',
                'description': 'Seu saldo atual está negativo. Precisa de atenção imediata.',
                'priority': 5,
                'current_balance': current_balance
            })
            return insights
        
        avg_monthly_expense = float(
            self.transactions.filter(type='expense', status='paid').aggregate(avg=Avg('amount'))['avg'] or 0
        ) * 30
        
        if avg_monthly_expense > 0:
            months_of_runway = current_balance / avg_monthly_expense
            
            if months_of_runway < 1:
                insights.append({
                    'type': 'alert',
                    'title': 'Reserva limitada',
                    'description': f'Com seus gastos atuais, você tem aproximadamente {int(months_of_runway * 30)} dias de reserva.',
                    'priority': 4,
                    'days_remaining': int(months_of_runway * 30)
                })
            elif months_of_runway < 2:
                insights.append({
                    'type': 'warning',
                    'title': 'Reserve baixa',
                    'description': f'Considere reduzir gastos. Você tem ~{months_of_runway:.1f} meses de reserva.',
                    'priority': 3,
                    'months_remaining': round(months_of_runway, 1)
                })
        
        return insights

    def category_insights(self):
        insights = []
        
        top_category = self.transactions.filter(
            type='expense',
            status='paid'
        ).values('category__name').annotate(
            total=Sum('amount')
        ).order_by('-total').first()
        
        if top_category and top_category['category__name']:
            total_expense = self.transactions.filter(type='expense', status='paid').aggregate(total=Sum('amount'))['total'] or Decimal('1')
            category_total = top_category['total']
            percentage = (float(category_total) / float(total_expense)) * 100
            
            if percentage > 40:
                insights.append({
                    'type': 'category',
                    'title': 'Gasto elevado em categoria',
                    'description': f'{top_category["category__name"]} representa {percentage:.1f}% dos seus gastos totais.',
                    'priority': 2,
                    'percentage': round(percentage, 1),
                    'category': top_category['category__name']
                })
        
        return insights

    def income_opportunities(self):
        insights = []
        
        last_30_days = datetime.now() - timedelta(days=30)
        recent_income = self.transactions.filter(
            date__gte=last_30_days.date(),
            type='income',
            status='paid'
        ).aggregate(total=Sum('amount'))['total'] or Decimal('0')
        
        avg_income = float(recent_income) / 30
        pending_income = self.transactions.filter(
            type='income',
            status='pending'
        ).aggregate(total=Sum('amount'))['total'] or Decimal('0')
        
        if float(pending_income) > float(recent_income) * 0.5:
            insights.append({
                'type': 'opportunity',
                'title': 'Receitas pendentes',
                'description': f'Você tem R$ {float(pending_income):,.2f} em receitas pendentes a receber.',
                'priority': 2,
                'pending_amount': float(pending_income)
            })
        
        return insights