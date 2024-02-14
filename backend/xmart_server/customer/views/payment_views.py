"""This module define API's config for payment."""
from rest_framework import viewsets
from rest_framework.response import Response
from ..models import Payment
from ..serializers import PaymentSerializer

class PaymentViewSet(viewsets.ModelViewSet):
    """List payment instance."""
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer

    #def get_product_data_fields(self, product_data):
        # return {
        #     "total_prize": product_data.get("total_prize"),     
        #     "name": product_data.get("name"),
        #     #"quantity": product_data.get("quantity")
        #     }