from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import LoyaltyAccount


@login_required(login_url="customer:login")
def account(request):
    loyalty, _ = LoyaltyAccount.objects.get_or_create(user=request.user)
    history = loyalty.transactions.order_by("-created_at", "-pk")
    return render(request, "loyalty/account.html", {"loyalty": loyalty, "history": history})
