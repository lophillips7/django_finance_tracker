from django.db.models import Sum, Q
from django.shortcuts import redirect, render
from django.views.generic import ListView
from .forms import TransactionForm
from .models import Transaction

class TransactionListView(ListView):
    model = Transaction
    template_name = "transactions/transaction_list.html"
    context_object_name = "txns"
    paginate_by = 20

    def get_queryset(self):
        qs = super().get_queryset()
        q = self.request.GET.get("q")
        kind = self.request.GET.get("kind")
        start = self.request.GET.get("start")
        end = self.request.GET.get("end")
        if q:
            qs = qs.filter(Q(category__icontains=q) | Q(description__icontains=q))
        if kind in {"IN","EX"}:
            qs = qs.filter(kind=kind)
        if start:
            qs = qs.filter(date__gte=start)
        if end:
            qs = qs.filter(date__lte=end)
        return qs

def create_transaction(request):
    if request.method == "POST":
        form = TransactionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("transactions:list")
    else:
        form = TransactionForm()
    return render(request, "transactions/transaction_form.html", {"form": form})

def summary(request):
    totals = Transaction.objects.values("kind").annotate(total=Sum("amount"))
    income = next((t["total"] for t in totals if t["kind"] == "IN"), 0) or 0
    expense = next((t["total"] for t in totals if t["kind"] == "EX"), 0) or 0
    net = income - expense
    return render(request, "transactions/summary.html",
                  {"income": income, "expense": expense, "net": net})