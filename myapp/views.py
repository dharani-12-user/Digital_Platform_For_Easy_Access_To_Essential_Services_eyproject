from django.http import JsonResponse
from .models import Service, Booking
from django.views.decorators.csrf import csrf_exempt
import json
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import render, redirect
from django.shortcuts import render
from .models import Users, Admins, Booking

def home(request):
    services = Service.objects.all()
    return render(request, 'home.html', {'services': services})

# 1️⃣ List All Services
def service_list(request):
    services = list(Service.objects.values())
    return JsonResponse(services, safe=False)


# 2️⃣ Create Booking
@csrf_exempt
def create_booking(request):
    if request.method == "POST":
        data = json.loads(request.body)
        
        booking = Booking.objects.create(
            user_id=data['user_id'],
            service_id=data['service_id'],
            booking_date=data['booking_date'],
            booking_time=data['booking_time']
        )

        return JsonResponse({"message": "Booking Successful"})
def home(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("book")

    return render(request, "index.html")


# BOOK PAGE (Protected)
@login_required(login_url='/')
def book_service(request):
    return render(request, "index.html")


# LOGOUT
def logout_user(request):
    logout(request)
    return redirect('/')