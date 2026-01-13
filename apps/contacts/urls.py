from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.ContactsView.as_view(), name='contacts'),
    path('create/', views.ContactCreateView.as_view(), name='contact-create'),
    path('update/<int:pk>/', views.ContactUpdateView.as_view(), name='contact-update'),
    path('delete/<int:pk>/', views.ContactDeleteView.as_view(), name='contact-delete'),
    path('api/', include('apps.contacts.api_urls')),
    path('import/', views.import_contact_csv, name='import-contact-csv'),
    path('export/', views.ContactExportView.as_view(), name='export-contacts-csv'),
    path('api/weather/', views.get_weather_api, name='api-weather'),
]