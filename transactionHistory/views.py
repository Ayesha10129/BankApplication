from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import TransferSerializer

class TransferView(APIView):
    def post(self, request):
        serializer = TransferSerializer(data=request.data)
        if serializer.is_valid():
            transaction = serializer.save()
            return Response({
                "message": "Transfer successful!",
                "transaction_id": transaction.id,
                "from_account": transaction.account.account_number,
                "to_account": transaction.destination_account.account_number,
                "amount": transaction.amount,
                "status": transaction.status
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)