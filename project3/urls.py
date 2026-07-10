"""
URL configuration for project3 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.urls import path
from django.conf import settings
from app1 import views
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('index8/',views.page1),
    path('std_insert/',views.std_insert),
    path('index12/', views.page2),
    path('course_insert/', views.course_insert),
    path('view_student/',views.view_student),
    path('bar/',views.page3),
    path('first/',views.firstpage),
    path('insertproduct/',views.saveproduct),
    path('bar/', views.page4),
    path('second/', views.secondpage),
    path('category/', views.savecategory),
    path('third/', views.thirdpage),
    path('four/',views.fourthpage),
    path('demo/', views.page20),
    path('deletecategory/<int:cid>/',views.removecategory),
    path('delprod/<int:pid>/', views.removeprod),
    path('updateprod/<int:pid>/', views.updateprod),
    path('updatecat/<int:cid>/', views.updatecat),
    path('update_product_post/',views.update_product_post),
    path('update_category_post/', views.update_category_post),
   
]
