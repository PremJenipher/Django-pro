from django.urls import path
from . import views

urlpatterns = [
    path('', views.homepage, name='home'),
    path('agriculture/<int:id>/', views.agriculture_detail, name='agriculture_detail'),
    path('construction/<int:id>/', views.construction_detail, name='construction_detail'),
    path('payment/<str:product_type>/<int:product_id>/', views.show_payment_form, name='payment'),
    path('process-payment/', views.process_payment, name='process_payment'),
    path('payment-success/', views.payment_success, name='payment_success'),
    path('about/', views.aboutpage, name='about'),
    path('contact/', views.contactpage, name='contact')
]
