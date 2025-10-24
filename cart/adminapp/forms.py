from django import forms
from shop.models import Category, Product


class CategoryForm(forms.ModelForm):
    """Form for creating and editing categories"""
    class Meta:
        model = Category
        fields = ['name', 'image', 'discription', 'status']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter category name'
            }),
            'discription': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter category description',
                'rows': 4
            }),
            'image': forms.FileInput(attrs={
                'class': 'form-control'
            }),
            'status': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            })
        }
        labels = {
            'name': 'Category Name',
            'image': 'Category Image',
            'discription': 'Description',
            'status': 'Hidden (Check to hide category)'
        }


class ProductForm(forms.ModelForm):
    """Form for creating and editing products"""
    class Meta:
        model = Product
        fields = ['Category', 'name', 'vendor', 'product_image', 'quantity', 
                  'original_price', 'selling_price', 'discription', 'status', 'trending']
        widgets = {
            'Category': forms.Select(attrs={
                'class': 'form-control'
            }),
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter product name'
            }),
            'vendor': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter vendor name'
            }),
            'product_image': forms.FileInput(attrs={
                'class': 'form-control'
            }),
            'quantity': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter quantity',
                'min': 0
            }),
            'original_price': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter original price',
                'step': '0.01',
                'min': 0
            }),
            'selling_price': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter selling price',
                'step': '0.01',
                'min': 0
            }),
            'discription': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter product description',
                'rows': 4
            }),
            'status': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
            'trending': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            })
        }
        labels = {
            'Category': 'Category',
            'name': 'Product Name',
            'vendor': 'Vendor',
            'product_image': 'Product Image',
            'quantity': 'Quantity in Stock',
            'original_price': 'Original Price',
            'selling_price': 'Selling Price',
            'discription': 'Description',
            'status': 'Hidden (Check to hide product)',
            'trending': 'Trending (Check to mark as trending)'
        }
