from django.db import models

class Track(models.Model):
    url = models.URLField(unique=True)
    target_price = models.DecimalField(max_digits=10, decimal_places=2)
    email = models.EmailField()
    last_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True
    )

    product_name = models.CharField(max_length=225, null=True, blank=True)

    def __str__(self):
        return f"{self.product_name or 'Produto não identificado'} - R${self.target_price}"
