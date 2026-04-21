from rest_framework import permissions
from rest_framework.decorators import api_view
from rest_framework.response import Response
from apps.transactions.models import Transaction
from apps.ai_module.services.forecast import CashFlowForecaster
from apps.ai_module.services.anomaly import AnomalyDetector
from apps.ai_module.services.insights import FinancialInsights


@api_view(['GET'])
def forecast_view(request):
    transactions = Transaction.objects.filter(user=request.user)
    forecaster = CashFlowForecaster(transactions)
    result = forecaster.forecast_next_30_days()
    return Response(result)


@api_view(['GET'])
def anomalies_view(request):
    transactions = Transaction.objects.filter(user=request.user)
    detector = AnomalyDetector(transactions, threshold=2.0)
    result = detector.detect_outliers()
    return Response({'anomalies': result, 'count': len(result)})


@api_view(['GET'])
def insights_view(request):
    transactions = Transaction.objects.filter(user=request.user)
    insights_generator = FinancialInsights(request.user, transactions)
    result = insights_generator.generate_all()
    return Response({'insights': result, 'count': len(result)})


@api_view(['GET'])
def runway_view(request):
    transactions = Transaction.objects.filter(user=request.user)
    forecaster = CashFlowForecaster(transactions)
    days = forecaster.get_runway_days()
    return Response({'runway_days': days} if days else {'runway_days': None})