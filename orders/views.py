from django.shortcuts import render, redirect
from .forms import TopupOrderForm

def topup_request_view(request):
    if request.method == "POST":
        form = TopupOrderForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("success")
    else:
        form = TopupOrderForm()
    return render(request, "orders/topup_form.html", {"form": form})

def success_view(request):
    return render(request, "orders/success.html")
