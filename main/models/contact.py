from django.db import models


class Contact(models.Model):
    email = models.EmailField(verbose_name="Contact Email")
    phone = models.CharField(max_length=15, verbose_name="Contact Phone")
    instagram = models.CharField(max_length=100, verbose_name="Instagram Handle")
    facebook = models.CharField(max_length=100, verbose_name="Facebook Handle")
    whatsapp = models.CharField(max_length=15, verbose_name="WhatsApp Number")

    def __str__(self):
        return self.email

    class Meta:
        verbose_name = "Contact"
        verbose_name_plural = "Contacts"