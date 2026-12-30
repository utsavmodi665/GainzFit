from django.core.validators import RegexValidator

phone_validator = RegexValidator(
    regex=r'^(?:\+91[\s-]?|91[\s-]?|0)?[6-9][0-9]{9}$',
    message='Enter a valid 10-digit Indian mobile number.'
)