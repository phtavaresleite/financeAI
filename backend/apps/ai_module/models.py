from django.db import models
from django.conf import settings


class CashFlowForecast(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    forecast_date = models.DateField()
    predicted_balance = models.DecimalField(max_digits=12, decimal_places=2)
    predicted_daily_net = models.DecimalField(max_digits=12, decimal_places=2)
    confidence = models.FloatField()
    calculated_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'cashflow_forecasts'
        unique_together = ['user', 'forecast_date']

    def __str__(self):
        return f"Forecast {self.forecast_date}: {self.predicted_balance}"