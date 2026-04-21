from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Sum
from django.db.models.functions import TruncMonth
from datetime import datetime, timedelta
from decimal import Decimal
from django.db.models import Q
from apps.transactions.models import Transaction
from apps.categories.models import Category


class AnalyticsViewSet(viewsets.ViewSet):
    permission_classes = [permissions.IsAuthenticated]

    @action(detail=False, methods=['get'])
    def dashboard(self, request):
        today = datetime.now().date()
        month_start = today.replace(day=1)
        
        monthly_transactions = Transaction.objects.filter(
            user=request.user,
            date__gte=month_start,
            date__lte=today,
            status='paid'
        )
        
        total_income = monthly_transactions.filter(type='income').aggregate(total=Sum('amount'))['total'] or Decimal('0')
        total_expense = monthly_transactions.filter(type='expense').aggregate(total=Sum('amount'))['total'] or Decimal('0')
        
        expenses_by_category = list(monthly_transactions.filter(
            type='expense'
        ).values(
            'category__name', 'category__color', 'category__icon'
        ).annotate(
            value=Sum('amount')
        ).order_by('-value')[:10])
        
        recent_transactions = Transaction.objects.filter(
            user=request.user,
            status='paid'
        ).order_by('-date')[:5]
        
        all_income = Transaction.objects.filter(user=request.user, type='income', status='paid').aggregate(total=Sum('amount'))['total'] or Decimal('0')
        all_expense = Transaction.objects.filter(user=request.user, type='expense', status='paid').aggregate(total=Sum('amount'))['total'] or Decimal('0')
        current_balance = all_income - all_expense
        
        return Response({
            'current_balance': float(current_balance),
            'total_income_month': float(total_income),
            'total_expense_month': float(total_expense),
            'expenses_by_category': expenses_by_category,
            'recent_transactions': [{
                'id': t.id,
                'description': t.description,
                'amount': float(t.amount),
                'type': t.type,
                'date': t.date.isoformat(),
                'category': t.category.name if t.category else 'Sem categoria'
            } for t in recent_transactions]
        })

    @action(detail=False, methods=['get'])
    def monthly(self, request):
        months = int(request.query_params.get('months', 6))
        start_date = datetime.now() - timedelta(days=months * 30)
        
        monthly_data = Transaction.objects.filter(
            user=request.user,
            date__gte=start_date,
            status='paid'
        ).annotate(
            month=TruncMonth('date')
        ).values('month', 'type').annotate(
            total=Sum('amount')
        ).order_by('month')
        
        months_set = {}
        for item in monthly_data:
            month_key = item['month'].strftime('%Y-%m')
            if month_key not in months_set:
                months_set[month_key] = {'month': month_key, 'income': 0, 'expense': 0}
            if item['type'] == 'income':
                months_set[month_key]['income'] = float(item['total'])
            else:
                months_set[month_key]['expense'] = float(item['total'])
        
        return Response(list(months_set.values()))

    @action(detail=False, methods=['get'])
    def categories(self, request):
        categories_data = Category.objects.filter(
            user=request.user,
            is_active=True
        ).annotate(
            total_income=Sum('transactions__amount', filter=Q(transactions__type='income', transactions__status='paid')),
            total_expense=Sum('transactions__amount', filter=Q(transactions__type='expense', transactions__status='paid'))
        )
        
        result = []
        for cat in categories_data:
            result.append({
                'id': cat.id,
                'name': cat.name,
                'type': cat.type,
                'color': cat.color,
                'icon': cat.icon,
                'total_income': float(cat.total_income or 0),
                'total_expense': float(cat.total_expense or 0)
            })
        
        return Response(result)

    @action(detail=False, methods=['get'])
    def cash_flow(self, request):
        days = int(request.query_params.get('days', 30))
        start_date = datetime.now() - timedelta(days=days)
        
        daily_flow = Transaction.objects.filter(
            user=request.user,
            date__gte=start_date,
            status='paid'
        ).annotate(
            day=TruncMonth('date')
        ).values('day', 'type').annotate(
            total=Sum('amount')
        ).order_by('day')
        
        return Response(list(daily_flow))