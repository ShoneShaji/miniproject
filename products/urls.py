from django.urls import path
from .views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('home', homepage,name='home'),
    path('products',Allproducts,name='pro'),
    path('prodet/<int:pid>',productdetails,name='product_details'),
    path('catpro/<int:cid>',catpro,name='catproducts'), 
    path('addemp',addemployee),
    path('addpro',addproduct),
    path('addcat',addcategory),
    path('editpro/<int:pid>',updateproduct,name='edit_product'),
    path('deletepro/<int:pid>',deleteproduct,name='delete_product')
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)