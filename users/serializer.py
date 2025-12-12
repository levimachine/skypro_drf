from rest_framework import serializers
from payment.serializer import PaymentSerializer
from users.models import User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'email', 'avatar', 'city', 'phone')

class UserDetailSerializer(serializers.ModelSerializer):
    payment_list = PaymentSerializer(many=True, source='payment_set')

    class Meta:
        model = User
        fields = ('id', 'email', 'avatar', 'city', 'phone', 'payment_list')