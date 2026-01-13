
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from products.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',home_page,name='home'),
    path('productlist/',product_list,name='productlist'),
    path('addproduct/',add_product,name='addproduct'),
    path('edit/<int:id>/',update_product,name='edit'), 
    path('delete/<int:id>/',delete_product,name='delete'),
    
    
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
