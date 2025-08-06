from django.urls import path
from .views import ReportListCreate

urlpatterns = [
    path('reports/', ReportListCreate.as_view(), name='report-list-create'),
]