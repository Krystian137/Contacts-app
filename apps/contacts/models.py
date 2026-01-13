from django.db import models
from phonenumber_field.modelfields import PhoneNumberField

# Create your models here.
class ContactStatus(models.Model):
    name = models.CharField(max_length=100, verbose_name="Status Name")

    class Meta:
        verbose_name = "Contact Status"
        verbose_name_plural = "Contact Statuses"

    def __str__(self):
        return self.name

class Contact(models.Model):
    first_name = models.CharField(max_length=50, verbose_name="Imie")
    last_name = models.CharField(max_length=50, verbose_name="Nazwisko")
    #PhoneNumberField with region set to Poland (PL), to avoid validation issues
    phone_number = PhoneNumberField(verbose_name="Numer telefonu", unique=True, region='PL',
                                    error_messages={'invalid': 'Wpisz poprawny numer telefonu (np. 500 123 456) albo z prefiksem kraju (+48 500 123 456).',
                                                    'unique': 'Ten numer telefonu jest już używany.',
                                                    'required': 'Numer telefonu jest wymagany.'})
    #EmailField to ensure proper email format
    email = models.EmailField(verbose_name="Adres Email", unique=True)
    city = models.CharField(max_length=100, verbose_name="Miasto")
    status = models.ForeignKey(ContactStatus, on_delete=models.PROTECT, verbose_name="Status kontaktu")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Data utowrzenia")

    class Meta:
        verbose_name = "Contact"
        verbose_name_plural = "Contacts"
        ordering = ['created_at']
        indexes = [
            models.Index(fields=['last_name', 'first_name']),
            models.Index(fields=['-created_at']),
        ]

    def __str__(self):
        return f"{self.first_name} {self.last_name}"