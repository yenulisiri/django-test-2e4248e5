from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculator


class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator_url = reverse('calculator')

    def test_get_endpoint(self):
        response = self.client.get(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('result', response.data)

    def test_post_add_endpoint_positive_floats(self):
        data = {'operation': 'add', 'num1': 12.34, 'num2': 56.78}
        response = self.client.post(self.calculator_url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 69.12)

        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, 69.12)

    def test_post_add_endpoint_positive_negative_floats(self):
        data = {'operation': 'add', 'num1': 10.0, 'num2': -5.5}
        response = self.client.post(self.calculator_url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 4.5)

        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, 4.5)

    def test_post_add_endpoint_invalid_float_a(self):
        data = {'operation': 'add', 'num1': 'abc', 'num2': 1.0}
        response = self.client.post(self.calculator_url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)

    def test_post_add_endpoint_float_b_exceeds_max(self):

        data = {'operation': 'add', 'num1': 100.0, 'num2': 1001.0}
        response = self.client.post(self.calculator_url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_post_subtract_endpoint_positive_floats(self):
        data = {'operation': 'subtract', 'num1': 10.5, 'num2': 5.2}
        response = self.client.post(self.calculator_url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 5.3)

        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, 5.3)

    def test_post_subtract_endpoint_larger_float_from_smaller(self):
        data = {'operation': 'subtract', 'num1': 2.5, 'num2': 7.8}
        response = self.client.post(self.calculator_url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], -5.3)

        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, -5.3)

    def test_post_subtract_endpoint_invalid_float_a(self):
        data = {'operation': 'subtract', 'num1': 'abc', 'num2': 5.0}
        response = self.client.post(self.calculator_url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)

    def test_post_subtract_endpoint_null_float_a(self):
        data = {'operation': 'subtract', 'num1': None, 'num2': 5.0}
        response = self.client.post(self.calculator_url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)

    def test_post_multiply_endpoint_positive_floats(self):
        data = {'operation': 'multiply', 'num1': 2.5, 'num2': 4.0}
        response = self.client.post(self.calculator_url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 10.0)

        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, 10.0)

    def test_post_multiply_endpoint_negative_floats(self):
        data = {'operation': 'multiply', 'num1': -2.5, 'num2': -4.0}
        response = self.client.post(self.calculator_url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 10.0)

        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, 10.0)

    def test_post_multiply_endpoint_invalid_float_b(self):
        data = {'operation': 'multiply', 'num1': 2.5, 'num2': 'abc'}
        response = self.client.post(self.calculator_url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num2', response.data)

    def test_post_multiply_endpoint_overflow(self):
        data = {'operation': 'multiply', 'num1': 1.7976931348623157e+308, 'num2': 2.0}
        response = self.client.post(self.calculator_url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_post_divide_endpoint_positive_floats(self):
        data = {'operation': 'divide', 'num1': 10.0, 'num2': 2.0}
        response = self.client.post(self.calculator_url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 5.0)

        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, 5.0)

    def test_post_divide_endpoint_negative_float_by_positive(self):
        data = {'operation': 'divide', 'num1': -10.0, 'num2': 2.0}
        response = self.client.post(self.calculator_url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], -5.0)

        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, -5.0)

    def test_post_divide_endpoint_divide_by_zero(self):
        data = {'operation': 'divide', 'num1': 10.0, 'num2': 0.0}
        response = self.client.post(self.calculator_url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)

        calculator = Calculator.objects.first()
        self.assertNotEqual(calculator.result, None) # It should not have changed

    def test_post_divide_endpoint_invalid_num1(self):
        data = {'operation': 'divide', 'num1': 'abc', 'num2': 2.0}
        response = self.client.post(self.calculator_url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)

    def test_post_clear_endpoint(self):
        calculator = Calculator.objects.first()
        calculator.add(10, 5)
        self.assertNotEqual(calculator.result, 0.0)
        data = {'operation': 'clear', 'num1': 0.0, 'num2': 0.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, 0.0)