"""
URL configuration for mykolo project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path, include
from productApp.views import homeView, aboutView, productView, singleProduct,addProductView, deleteProduct, editProduct, addProductSpec
from accounts.views import signupView
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path("admin/", admin.site.urls),
    path("", homeView, name="home"),
    path("about/", aboutView, name="about"),
    path("products/", productView, name="products"),
    path("single-product/<int:id>/",singleProduct, name="single-product"),
    path("add-product/", addProductView, name="add-product"),
    path("delete-product/<int:id>/", deleteProduct, name="delete-product"),
    path("edit-product/<int:id>/", editProduct, name="edit-product"),
    path("add-spec/<int:id>/", addProductSpec, name="add-spec"),
    path("accounts/", include("django.contrib.auth.urls")),
    path("signup/", signupView, name="signup")
    
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# MVT -> Model View Template
# MVC -> Model View Controller