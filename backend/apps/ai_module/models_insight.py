from django.db import models
from django.conf import settings


class FinancialInsight(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    insight_type = models.CharField(max_length=50)
    title = models.CharField(max_length=255)
    description = models.TextField()
    priority = models.IntegerField(default=1)
    data = models.JSONField(null=True, blank=True)
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'financial_insights'
        ordering = ['-priority', '-created_at']

    def __str__(self):
        return f"{self.title}"