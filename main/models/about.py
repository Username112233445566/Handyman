from django.db import models
    

class About(models.Model):
    title = models.CharField(max_length=100, verbose_name="About Title")
    image = models.ImageField(upload_to='about/', verbose_name="About Image")
    description = models.TextField(verbose_name="About Description")
    completed = models.IntegerField(default=0, verbose_name="Projects Completed")
    customers = models.IntegerField(default=0, verbose_name="Happy Customers")
    experience = models.IntegerField(default=0, verbose_name="Years of Experience")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="About Price")

    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = "About"
        verbose_name_plural = "Abouts"
