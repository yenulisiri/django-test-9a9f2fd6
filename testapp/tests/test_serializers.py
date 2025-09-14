from django.test import TestCase
from rest_framework.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer


class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_serializer_valid_data(self):
        data = {
            'num1': 10.0,
            'num2': 5.0,
            'operation': 'add'
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()
        self.assertEqual(calculation.num1, 10.0)
        self.assertEqual(calculation.num2, 5.0)
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, 15.0)

    def test_serializer_invalid_data(self):
        data = {
            'num1': 10.0,
            'num2': 0.0,
            'operation': 'divide'
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)
        self.assertEqual(serializer.errors['non_field_errors'][0], "Division by zero is not allowed.")

    def test_serializer_valid_data_subtract(self):
        data = {
            'num1': 7.8,
            'num2': -2.1,
            'operation': 'subtract'
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()
        self.assertEqual(calculation.num1, 7.8)
        self.assertEqual(calculation.num2, -2.1)
        self.assertEqual(calculation.operation, 'subtract')
        self.assertEqual(calculation.result, 9.9)

    def test_serializer_invalid_data_overflow(self):
        data = {
            'num1': 3.4028235e38,
            'num2': -3.4028235e38,
            'operation': 'subtract'
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())

        try:
          calculation = serializer.save()
        except Exception as e:
          self.assertTrue(True)
          return

        self.fail("Overflow did not occur.")