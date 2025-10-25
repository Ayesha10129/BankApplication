from django.db import models

# Create your models here.
class Customer(models.Model):
    # Personal Details
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    date_of_birth = models.DateField()
    
    # Contact Information
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, unique=True)
    
    # Address
    address = models.TextField()
    city = models.CharField(max_length=50)
    state = models.CharField(max_length=50)
    pincode = models.CharField(max_length=10)
    
    # KYC Details
    aadhar_number = models.CharField(max_length=12, unique=True)
    pan_number = models.CharField(max_length=10, unique=True)
    kyc_document = models.FileField(upload_to='kyc_documents/', blank=True, null=True)
    
    # Account Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}"
