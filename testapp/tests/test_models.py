from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculator


class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator = Calculator.objects.create()

    def test_model_creation(self):
        calculator = Calculator.objects.create()
        self.assertIsInstance(calculator, Calculator)
        self.assertEqual(calculator.result, 0.0)

    def test_model_methods(self):
        calculator = self.calculator  # Use the instance created in setUp

        result = calculator.add(5.0, 3.0)
        self.assertEqual(result, 8.0)
        self.assertEqual(calculator.result, 8.0)

        result = calculator.subtract(10.0, 4.0)
        self.assertEqual(result, 6.0)
        self.assertEqual(calculator.result, 6.0)

        result = calculator.multiply(2.5, 4.0)
        self.assertEqual(result, 10.0)
        self.assertEqual(calculator.result, 10.0)

        result = calculator.divide(20.0, 5.0)
        self.assertEqual(result, 4.0)
        self.assertEqual(calculator.result, 4.0)

        with self.assertRaises(ValueError) as context:
            calculator.divide(10.0, 0.0)
        self.assertEqual(str(context.exception), "Cannot divide by zero.")

        self.assertEqual(calculator.get_result(), calculator.result)

        calculator.clear()
        self.assertEqual(calculator.result, 0.0)