from django.urls import path
from . import views

app_name = "transactions"
urlpatterns = [
    path("", views.TransactionListView.as_view(), name="list"),
    path("new/", views.create_transaction, name="new"),
    path("summary/", views.summary, name="summary"),
]