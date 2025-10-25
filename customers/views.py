from django.shortcuts import render
from customers.models import Customer
from rest_framework import viewsets
from .serializers import CustomerSerializer
from rest_framework.permissions import BasePermission


# Create your views here.
class CustomerViewSet(viewsets.ModelViewSet):
    queryset = Customer.objects.all() 
    serializer_class = CustomerSerializer 

    
   
