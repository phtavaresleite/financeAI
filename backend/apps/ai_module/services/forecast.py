import numpy as np
from datetime import date, timedelta
from decimal import Decimal
from collections import defaultdict
from django.db.models import Sum


class CashFlowForecaster:
    def __init__(self, transactions, window=30):
        self.transactions = transactions
        self.window = window

    def calculate_daily_net_flow(self):
        daily_flows = defaultdict(Decimal)
        cutoff = date.today() - timedelta(days=90)
        
        tx_list = self.transactions.filter(
            date__gte=cutoff,
            status='paid'
        ).values('date', 'amount', 'type')
        
        for t in tx_list:
            day = t['date']
            if t['type'] == 'income':
                daily_flows[day] += Decimal(str(t['amount']))
            else:
                daily_flows[day] -= Decimal(str(t['amount']))
        
        return daily_flows

    def weighted_moving_average(self, values, weights):
        if len(values) == 0:
            return 0
        weights = np.array(weights)
        values = np.array(values)
        return float(np.average(values, weights=weights))

    def forecast_next_30_days(self):
        daily_flows = self.calculate_daily_net_flow()
        
        if len(daily_flows) < 7:
            return {'error': 'Dados insuficientes para previsão', 'confidence': 0}

        dates = sorted(daily_flows.keys())
        values = [float(daily_flows[d]) for d in dates[-self.window:]]
        
        weights = np.linspace(1, 3, len(values))
        avg_daily_net = self.weighted_moving_average(values, weights)
        
        total_income = self.transactions.filter(type='income', status='paid').aggregate(total=Sum('amount'))['total'] or Decimal('0')
        total_expense = self.transactions.filter(type='expense', status='paid').aggregate(total=Sum('amount'))['total'] or Decimal('0')
        current_balance = float(total_income - total_expense)
        
        confidence = min(len(values) / 90, 1.0)
        
        forecasts = []
        running_balance = current_balance
        
        for day in range(1, 31):
            predicted_date = date.today() + timedelta(days=day)
            running_balance += avg_daily_net
            
            forecasts.append({
                'date': predicted_date.isoformat(),
                'predicted_balance': round(running_balance, 2),
                'predicted_daily_net': round(avg_daily_net, 2),
                'confidence': round(confidence, 2)
            })
        
        return {
            'forecasts': forecasts,
            'avg_daily_net': round(avg_daily_net, 2),
            'current_balance': round(current_balance, 2),
            'confidence': round(confidence, 2)
        }

    def get_runway_days(self):
        forecast = self.forecast_next_30_days()
        if 'error' in forecast:
            return None
        
        current = forecast['current_balance']
        daily_net = forecast['avg_daily_net']
        
        if daily_net >= 0:
            return None
        
        days = int(abs(current / daily_net)) if daily_net < 0 else None
        return days