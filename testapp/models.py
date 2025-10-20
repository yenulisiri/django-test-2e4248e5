from django.db import models
from django.contrib.auth.models import User

class Calculator(models.Model):
    result = models.FloatField(default=0.0)

    def add(self, a: float, b: float):
        self.result = a + b
        self.save()
        return self.result

    def subtract(self, a: float, b: float):
        self.result = a - b
        self.save()
        return self.result

    def multiply(self, a: float, b: float):
        self.result = a * b
        self.save()
        return self.result

    def divide(self, a: float, b: float):
        if b == 0:
            raise ValueError("Cannot divide by zero.")
        self.result = a / b
        self.save()
        return self.result

    def get_result(self):
        return self.result

    def clear(self):
        self.result = 0.0
        self.save()