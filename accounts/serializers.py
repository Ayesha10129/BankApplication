from rest_framework import serializers
from .models import Account
from customers.models import Customer  
import random


class AccountSerializer(serializers.ModelSerializer):
    customer_aadhar = serializers.CharField(write_only=True)

    class Meta:
        model = Account
        fields = ['customer_aadhar', 'account_type', 'account_number', 'balance', 'created_at']
        read_only_fields = ['account_number', 'balance', 'created_at']

    def validate_customer_aadhar(self, value):
        """
        Validate that the Aadhaar number exists and that the customer
        does not already have an account.
        """
        try:
            customer = Customer.objects.get(aadhar_number=value)
        except Customer.DoesNotExist:
            raise serializers.ValidationError("No customer found with this Aadhaar number.")
        
        # Check if the customer already has an account
        if Account.objects.filter(customer=customer).exists():
            raise serializers.ValidationError("An account for this Aadhaar number already exists.")
        
        self.customer_instance = customer
        return value

    def create(self, validated_data):
        """
        Create a new Account linked to the customer and generate a unique account number.
        """
        # Remove Aadhaar from validated_data since it's not a model field
        validated_data.pop('customer_aadhar', None)

        # Assign the fetched customer instance
        validated_data['customer'] = self.customer_instance

        # Generate unique 10-digit account number
        while True:
            acc_num = str(random.randint(1000000000, 9999999999))
            if not Account.objects.filter(account_number=acc_num).exists():
                break
        validated_data['account_number'] = acc_num

        return super().create(validated_data)