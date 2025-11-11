from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from django.http import HttpResponse
from django.views.generic import TemplateView
from rest_framework.routers import DefaultRouter
from employees.views import EmployeeViewSet


router = DefaultRouter()
router.register(r"employees", EmployeeViewSet, basename="employee")

urlpatterns = [
	path("admin/", admin.site.urls),
	path("api/", include(router.urls)),
	# Frontend SPA
	path("", TemplateView.as_view(template_name="index.html"), name="home"),
	# Quietly handle favicon requests
	path("favicon.ico", lambda request: HttpResponse(status=204)),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


