from django.contrib import admin
from .models import Transaction

# Register your models here.
@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ("date", "kind", "category", "amount", "description")
    list_filter = ("kind", "category", "date")
    search_fields = ("description", "category")
    