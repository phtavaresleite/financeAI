from rest_framework import viewsets, permissions, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Sum, Q
from django.db.models.functions import TruncMonth
from datetime import datetime, timedelta
from decimal import Decimal
from apps.transactions.models import Transaction
from apps.transactions.serializers import TransactionSerializer, TransactionSummarySerializer


class TransactionViewSet(viewsets.ModelViewSet):
    serializer_class = TransactionSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['description']
    ordering_fields = ['date', 'amount', 'created_at']
    ordering = ['-date']

    def get_queryset(self):
        queryset = Transaction.objects.filter(user=self.request.user)
        
        transaction_type = self.request.query_params.get('type')
        if transaction_type:
            queryset = queryset.filter(type=transaction_type)
        
        category_id = self.request.query_params.get('category_id')
        if category_id:
            queryset = queryset.filter(category_id=category_id)
        
        start_date = self.request.query_params.get('start_date')
        if start_date:
            queryset = queryset.filter(date__gte=start_date)
        
        end_date = self.request.query_params.get('end_date')
        if end_date:
            queryset = queryset.filter(date__lte=end_date)
        
        status_filter = self.request.query_params.get('status')
        if status_filter:
            queryset = queryset.filter(status=status_filter)
        
        return queryset.select_related('category')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=False, methods=['get'])
    def summary(self, request):
        start_date = request.query_params.get('start_date', datetime.now().replace(day=1).date())
        end_date = request.query_params.get('end_date', datetime.now().date())
        
        transactions = Transaction.objects.filter(
            user=request.user,
            date__gte=start_date,
            date__lte=end_date,
            status='paid'
        )
        
        income = transactions.filter(type='income').aggregate(total=Sum('amount'))['total'] or Decimal('0')
        expense = transactions.filter(type='expense').aggregate(total=Sum('amount'))['total'] or Decimal('0')
        
        by_category = transactions.values('category__name', 'category__color', 'type').annotate(
            total=Sum('amount')
        ).order_by('-total')
        
        return Response({
            'total_income': income,
            'total_expense': expense,
            'net_balance': income - expense,
            'transaction_count': transactions.count(),
            'by_category': list(by_category)
        })

    @action(detail=False, methods=['get'])
    def monthly(self, request):
        months = int(request.query_params.get('months', 6))
        start_date = datetime.now() - timedelta(days=months * 30)
        
        transactions = Transaction.objects.filter(
            user=request.user,
            date__gte=start_date,
            status='paid'
        ).annotate(
            month=TruncMonth('date')
        ).values('month', 'type').annotate(
            total=Sum('amount')
        ).order_by('month')
        
        return Response(list(transactions))

    @action(detail=False, methods=['get'])
    def balance(self, request):
        paid_transactions = Transaction.objects.filter(user=request.user, status='paid')
        
        total_income = paid_transactions.filter(type='income').aggregate(total=Sum('amount'))['total'] or Decimal('0')
        total_expense = paid_transactions.filter(type='expense').aggregate(total=Sum('amount'))['total'] or Decimal('0')
        current_balance = total_income - total_expense
        
        pending_expenses = Transaction.objects.filter(
            user=request.user,
            type='expense',
            status='pending'
        ).aggregate(total=Sum('amount'))['total'] or Decimal('0')
        
        return Response({
            'current_balance': current_balance,
            'total_income': total_income,
            'total_expense': total_expense,
            'pending_expenses': pending_expenses
        })