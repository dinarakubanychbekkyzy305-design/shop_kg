from django.db import models

class Phone(models.Model):
    brand = models.CharField(max_length=100)        # Samsung, Apple
    model = models.CharField(max_length=100)        # S23, iPhone 14
    price = models.DecimalField(max_digits=10, decimal_places=2)

    battery = models.PositiveIntegerField()         # АКБ (mAh)
    ram = models.PositiveIntegerField()             # ОЗУ (GB)
    storage = models.PositiveIntegerField()         # Память (GB)

    camera = models.CharField(max_length=100)       # 48MP, 64MP
    display = models.CharField(max_length=100)      # AMOLED 6.5
    os = models.CharField(max_length=50)            # Android / iOS

    image = models.ImageField(upload_to='Phones/', blank=True, null=True)

    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.brand} {self.model}"

    class Phone(models.Model):
        name = models.CharField(max_length=100)
        price = models.DecimalField(max_digits=10, decimal_places=2)
        image = models.ImageField(upload_to='phones/', blank=True, null=True)

        def __str__(self):
            return self.name
