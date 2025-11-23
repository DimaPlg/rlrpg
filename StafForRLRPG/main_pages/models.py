import os

from django.db import models

# from StafForRLRPG.StafForRLRPG import settings

# def custom_upload_path(instance, filename):
#     return os.path.join('images', instance.category, filename)


class CRUDDate(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)
    is_active = models.BooleanField(default=True)

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name



class User(models.Model):
    user_id = models.AutoField(primary_key=True)
    login_user = models.CharField(max_length=50, null=False, blank=False)
    email_user = models.CharField(max_length=150, null=False, blank=False)
    password = models.CharField(max_length=25, null=False, blank=False)
    user_role_id = models.SmallIntegerField(null=False)
    first_name = models.CharField(max_length=25, null=False, blank=False)
    last_name = models.CharField(max_length=25, null=False, blank=False)
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    img_link = models.ImageField(
        upload_to='static/img/users'
    )
    rating = models.SmallIntegerField(null=False, blank=False, default=5)
    description = models.TextField(null=True, blank=True)
    strike = models.SmallIntegerField(null=False, blank=False, default=0)
    date = models.ForeignKey(CRUDDate, on_delete=models.CASCADE,
                             related_name='user')

    def __str__(self):
        return self.login_user

class Role(models.Model):
    role_id = models.AutoField(primary_key=True)
    name_role = models.CharField(max_length=25, null=False, blank=False)

class ProductCard(models.Model):
    product_id = models.AutoField(primary_key=True)
    name_product = models.CharField(max_length=100, null=False, blank=False)
    img_link = models.ImageField(
        upload_to='static/img/users/product_card'
    )
    description = models.TextField(null=True, blank=True)
    id_user = models.IntegerField(null=False, blank=False, default=None)
    price = models.DecimalField(null=False, blank=False, max_digits=10, decimal_places=2)
    category = models.ForeignKey(Category, on_delete=models.CASCADE,
                                related_name='product')
    date = models.ForeignKey(CRUDDate, on_delete=models.CASCADE,
                                related_name='product')

    def __str__(self):
        return self.name_product

class Feedback(models.Model):
    feedback_id = models.AutoField(primary_key=True)
    user_id = models.IntegerField(null=False, blank=False, default=None)
    rating = models.SmallIntegerField(null=False, blank=False, default=0)
    description = models.TextField(null=True, blank=True)
    img_link = models.ImageField(
        upload_to='static/img/users/feedback'
    )
    date = models.ForeignKey(CRUDDate, on_delete=models.CASCADE,
                             related_name='feedback')

class MasterMark(models.Model):
    mark_id = models.AutoField(primary_key=True)
    user_id = models.IntegerField(null=False, blank=False, default=None)
    feedback_id = models.IntegerField(null=False, blank=False, default=None)
    mark = models.SmallIntegerField(null=False, blank=False, default=5)

