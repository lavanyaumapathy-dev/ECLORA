from django.contrib import admin
from django.urls import path
from django.views.generic import TemplateView
from core import views
urlpatterns=[path("admin/",admin.site.urls),path("api/entries/",views.entries),path("",TemplateView.as_view(template_name="index.html"))]
