from rest_framework import viewsets, filters, status
from rest_framework.response import Response
from .models import Employee
from .serializers import EmployeeSerializer


class EmployeeViewSet(viewsets.ModelViewSet):
	queryset = Employee.objects.all().order_by("-created_at")
	serializer_class = EmployeeSerializer
	filter_backends = [filters.SearchFilter, filters.OrderingFilter]
	search_fields = ["name", "email", "position", "department"]
	ordering_fields = ["created_at", "updated_at", "name", "email", "date_joined"]

	def destroy(self, request, *args, **kwargs):
		# Make sure to delete the associated photo file if present
		employee = self.get_object()
		response = super().destroy(request, *args, **kwargs)
		if employee.photo:
			try:
				employee.photo.storage.delete(employee.photo.name)
			except Exception:
				pass
		return response


