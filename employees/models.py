from django.core.validators import EmailValidator
from django.db import models


def employee_photo_upload_path(instance, filename):
	return f"employees/{instance.id or 'new'}/{filename}"


class Employee(models.Model):
	name = models.CharField(max_length=255)
	email = models.EmailField(unique=True, validators=[EmailValidator()])
	photo = models.ImageField(upload_to=employee_photo_upload_path, null=True, blank=True)
	position = models.CharField(max_length=255, blank=True, default="")
	department = models.CharField(max_length=255, blank=True, default="")
	date_joined = models.DateField(null=True, blank=True)
	is_active = models.BooleanField(default=True)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	def __str__(self):
		return f"{self.name} <{self.email}>"


