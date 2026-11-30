from django.db import models


class GoldPrice(models.Model):
    SPX = models.FloatField()
    USO = models.FloatField()
    SLV = models.FloatField()
    EUR_USD = models.FloatField()
    GOLD = models.FloatField()

    def __str__(self):
        return f"Prediction #{self.pk}: {self.GOLD}"
