from django.urls import path 
from . import views 

urlpatterns = [
    #  path('post/helloworld/',views.helloWorld),
    #  path('helloworld/',views.helloWorld),
     path('home/',views.home,name='home'),
    #  path('<id>',views.post), no path convertors
     path('<int:id>/',views.post,name='post'), # int path convertor 
     path('tags/<int:id>',views.Tags,name='tag'),
     path('search/',views.search,name="search"),
]

