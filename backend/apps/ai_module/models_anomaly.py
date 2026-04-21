from django.db import models
from django.conf import settings


class AnomalyDetection(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    transaction = models.ForeignKey('transactions.Transaction', on_delete=models.CASCADE)
    anomaly_type = models.CharField(max_length=50)
    severity = models.CharField(max_length=10)
    description = models.TextField()
    z_score = models.FloatField(null=True, blank=True)
    detected_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'anomaly_detections'

    def __str__(self):
        return f"Anomaly: {self.anomaly_type} ({self.severity})"