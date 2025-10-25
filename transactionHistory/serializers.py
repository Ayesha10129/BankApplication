from rest_framework import serializers
from .models import Transaction

from rest_framework import serializers
from accounts.models import Account
from django.db import transaction as db_transaction

class TransferSerializer(serializers.Serializer):
    source_account_number = serializers.CharField()
    destination_account_number = serializers.CharField()
    amount = serializers.DecimalField(max_digits=12, decimal_places=2)

    def validate(self, data):
        try:
            self.source = Account.objects.get(account_number=data['source_account_number'])
        except Account.DoesNotExist:
            raise serializers.ValidationError("Source account does not exist.")

        try:
            self.destination = Account.objects.get(account_number=data['destination_account_number'])
        except Account.DoesNotExist:
            raise serializers.ValidationError("Destination account does not exist.")

        if self.source.account_number == self.destination.account_number:
            raise serializers.ValidationError("Cannot transfer to the same account.")

        if data['amount'] <= 0:
            raise serializers.ValidationError("Amount must be greater than zero.")

        if self.source.balance < data['amount']:
            raise serializers.ValidationError("Insufficient balance in source account.")

        return data

    def create(self, validated_data):
        amount = validated_data['amount']

        # Use atomic transaction to avoid partial updates
        with db_transaction.atomic():
            # Deduct from source
            self.source.balance -= amount
            self.source.save()

            # Add to destination
            self.destination.balance += amount
            self.destination.save()

            # Record the transaction
            transaction = Transaction.objects.create(
                account=self.source,
                destination_account=self.destination,
                amount=amount,
                status='SUCCESS',
                remarks='Fund Transfer'
            )
        return transaction 


  