from django.contrib import admin
from .models import Product, Student

# Register your models here.

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'stock', 'created_at']
    list_filter = ['category', 'created_at']
    search_fields = ['name', 'category']


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['name', 'score', 'grade']
    list_filter = ['grade']
    search_fields = ['name']
    readonly_fields = ['grade']
