from django.db import models

# Create your models here.
class Transaction(models.Model):
    INCOME = "IN"
    EXPENSE = "EX"
    KIND_CHOICES = [(INCOME, "Income"), (EXPENSE, "Expense")]

    date = models.DateField()
    description = models.CharField(max_length=200, blank=True)
    category = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    kind = models.CharField(max_length=2, choices=KIND_CHOICES, default=EXPENSE)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta: 
        ordering = ["-date", "-id"]
    
    def __str__(self):
        sign = "+" if self.kind == self.INCOME else "-"
        return f"{self.date} {self.category} {sign}${self.amount}"
    