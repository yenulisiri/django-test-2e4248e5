from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Calculator
from testapp.serializers import CalculatorSerializer, CalculationSerializer


class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator = Calculator.objects.create()

    def test_calculator_serializer_valid_data(self):
        data = {'result': 10.0}
        serializer = CalculatorSerializer(instance=self.calculator, data=data)
        self.assertTrue(serializer.is_valid())
        self.assertEqual(serializer.validated_data['result'], self.calculator.result)

    def test_calculator_serializer_invalid_data(self):
        pass

    def test_calculation_serializer_valid_data(self):
        data = {'operation': 'add', 'num1': 5.0, 'num2': 3.0}
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        self.assertEqual(serializer.validated_data['operation'], 'add')
        self.assertEqual(serializer.validated_data['num1'], 5.0)
        self.assertEqual(serializer.validated_data['num2'], 3.0)

    def test_calculation_serializer_invalid_data(self):
        data = {'operation': 'invalid', 'num1': 'abc', 'num2': 3.0}
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('operation', serializer.errors)
        self.assertIn('num1', serializer.errors)