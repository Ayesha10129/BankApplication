from rest_framework import generics, permissions
from .models import Account
from .serializers import AccountSerializer

class AccountCreateView(generics.CreateAPIView):
    queryset = Account.objects.all()
    serializer_class = AccountSerializer
    permission_classes = [permissions.IsAuthenticated]  # only logged-in customers


    