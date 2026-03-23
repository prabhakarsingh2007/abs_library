from django.shortcuts import render
from .models import Branch, Facility, Seat, StudentBooking, ContactMessage

def home(request):
    branches = Branch.objects.all()[:3]
    facilities = Facility.objects.all()[:6]
    context = {
        'branches': branches,
        'facilities': facilities
    }
    return render(request, 'library/home.html', context)

def about(request):
    return render(request, 'library/about.html')

def branches(request):
    branches = Branch.objects.all()
    return render(request, 'library/branches.html', {'branches': branches})

def facilities(request):
    facilities = Facility.objects.all()
    return render(request, 'library/facilities.html', {'facilities': facilities})

def booking(request):
    branches = Branch.objects.all()
    
    if request.method == 'POST':
        name = request.POST.get('name')
        mobile = request.POST.get('mobile')
        email = request.POST.get('email')
        branch_id = request.POST.get('branch')
        seat_id = request.POST.get('seat')
        duration = request.POST.get('duration')
        
        branch = Branch.objects.get(id=branch_id)
        seat = Seat.objects.get(id=seat_id)
        
        booking = StudentBooking.objects.create(
            name=name,
            mobile=mobile,
            email=email,
            branch=branch,
            seat=seat,
            duration=duration
        )
        
        # Seat ko unavailable kar do
        seat.is_available = False
        seat.save()
        
        return render(request, 'library/booking_success.html', {'booking': booking})
    
    return render(request, 'library/booking.html', {'branches': branches})

def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        message = request.POST.get('message')
        
        ContactMessage.objects.create(name=name, phone=phone, message=message)
        
        return render(request, 'library/contact_success.html')
    
    return render(request, 'library/contact.html')

def get_seats(request):
    branch_id = request.GET.get('branch_id')
    seats = Seat.objects.filter(branch_id=branch_id, is_available=True)
    return render(request, 'library/seats_partial.html', {'seats': seats})