from django.db import models

# Create your models here.

class Product(models.Model):
    name = models.CharField(max_length=200)
    category = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['-created_at']


class Student(models.Model):
    name = models.CharField(max_length=100)
    score = models.IntegerField()
    grade = models.CharField(max_length=20, blank=True)
    
    def save(self, *args, **kwargs):
        # Auto-calculate grade based on score
        if self.score >= 80:
            self.grade = "Excellent"
        elif self.score >= 60:
            self.grade = "Good"
        else:
            self.grade = "Needs Improvement"
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.name} - {self.score}"
    
    class Meta:
        ordering = ['-score']
