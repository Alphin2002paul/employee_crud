from typing import Any
from django.core.files.uploadedfile import UploadedFile
from rest_framework import serializers
from PIL import Image
from .models import Employee


MAX_PHOTO_SIZE_BYTES = 5 * 1024 * 1024  # 5 MB


class EmployeeSerializer(serializers.ModelSerializer):
	class Meta:
		model = Employee
		fields = [
			"id",
			"name",
			"email",
			"photo",
			"position",
			"department",
			"date_joined",
			"is_active",
			"created_at",
			"updated_at",
		]
		read_only_fields = ["id", "created_at", "updated_at"]

	def validate_photo(self, value: Any):
		if not value:
			return value

		uploaded: UploadedFile = value

		# Size check
		if uploaded.size and uploaded.size > MAX_PHOTO_SIZE_BYTES:
			raise serializers.ValidationError("Photo must be at most 5 MB.")

		# Basic image validation using Pillow
		try:
			uploaded.seek(0)
			image = Image.open(uploaded)
			image.verify()
		except Exception:
			raise serializers.ValidationError("Uploaded file is not a valid image.")
		finally:
			try:
				uploaded.seek(0)
			except Exception:
				pass

		return value


