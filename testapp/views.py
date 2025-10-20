from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Calculator
from .serializers import CalculatorSerializer, CalculationSerializer

class CalculatorAPIView(APIView):
    def get(self, request):
        calculator = Calculator.objects.first()
        if not calculator:
            calculator = Calculator.objects.create()
        serializer = CalculatorSerializer(calculator)
        return Response(serializer.data)

    def post(self, request):
        serializer = CalculationSerializer(data=request.data)
        if serializer.is_valid():
            operation = serializer.validated_data['operation']
            num1 = serializer.validated_data['num1']
            num2 = serializer.validated_data['num2']

            calculator = Calculator.objects.first()
            if not calculator:
                calculator = Calculator.objects.create()

            try:
                if operation == 'add':
                    result = calculator.add(num1, num2)
                elif operation == 'subtract':
                    result = calculator.subtract(num1, num2)
                elif operation == 'multiply':
                    result = calculator.multiply(num1, num2)
                elif operation == 'divide':
                    result = calculator.divide(num1, num2)
                elif operation == 'clear':
                     calculator.clear()
                     result = calculator.get_result()
                else:
                    return Response({"error": "Invalid operation."}, status=status.HTTP_400_BAD_REQUEST)

                serializer = CalculatorSerializer(calculator)
                return Response(serializer.data, status=status.HTTP_200_OK)

            except ValueError as e:
                return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)