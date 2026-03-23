from django.db import models

# 1. Branch Model
class Branch(models.Model):
    name = models.CharField(max_length=100)
    address = models.TextField()
    phone = models.CharField(max_length=15)
    image = models.ImageField(upload_to='branch_images/')
    description = models.TextField()

    def __str__(self):
        return self.name

# 2. Facility Model
class Facility(models.Model):
    name = models.CharField(max_length=100)
    icon = models.ImageField(upload_to='facility_icons/', blank=True, null=True) # Ya URL field use kar sakte ho
    description = models.TextField()

    def __str__(self):
        return self.name

# 3. Seat Model
class Seat(models.Model):
    seat_number = models.CharField(max_length=10)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, related_name='seats')
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.branch.name} - Seat {self.seat_number}"

# 4. Student Registration / Booking
class StudentBooking(models.Model):
    name = models.CharField(max_length=100)
    mobile = models.CharField(max_length=15)
    email = models.EmailField()
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
    seat = models.ForeignKey(Seat, on_delete=models.CASCADE)
    duration = models.CharField(max_length=20, choices=[('1 Month', '1 Month'), ('3 Months', '3 Months'), ('6 Months', '6 Months')])
    payment_status = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.seat}"

# 5. Contact Model
class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name