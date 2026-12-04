from django.shortcuts import render, redirect
from .models import Registration

def home(request):
    return render(request, 'app/index.html')


def events(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        event = request.POST.get('event')

        Registration.objects.create(
            name=name,
            email=email,
            phone=phone,
            event=event
        )

        return redirect('success')

    return render(request, 'app/events.html')


def success(request):
    return render(request, 'app/success.html')