from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Calculator

class CalculatorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calculator
        fields = ['id', 'result']
        read_only_fields = ['id', 'result']

class CalculationSerializer(serializers.Serializer):
    operation = serializers.CharField(max_length=10)
    num1 = serializers.FloatField()
    num2 = serializers.FloatField()