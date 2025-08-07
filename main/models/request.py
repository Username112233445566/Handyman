from django.db import models


class Request(models.Model):
    name = models.CharField(max_length=100, verbose_name="Request Name")
    phone = models.CharField(max_length=15, verbose_name="Request Phone")
    email = models.EmailField(verbose_name="Request Email")
    message = models.TextField(verbose_name="Request Message")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Request Created At")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Request"
        verbose_name_plural = "Requests"