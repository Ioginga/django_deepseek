from django.urls import path
from myapp import views

# add services,product,contact

urlpatterns=[
    path('',views.home,name='my_home'),
    path('about/',views.about,name='my_about'),
    path('contact/',views.contact,name='my_contact'),

    path('products/',views.products,name='my_products'),

    path('services/',views.services,name='my_services'),




]