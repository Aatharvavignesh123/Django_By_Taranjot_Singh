from django.urls import path 
from . import views 


urlpatterns = [
    #  path('post/helloworld/',views.helloWorld),
    #  path('helloworld/',views.helloWorld),
    #  path('',views.home,name='home'), #changing to class based views
     path("",views.HomeView.as_view()),
     
    #  path('<id>',views.post), no path convertors
     path('<int:pk>/',views.PostView.as_view(),name='post'), # int path convertor 
    #  path('<int:id>/',views.post,name='post'), # int path convertor 
     path('tags/<int:id>',views.Tags,name='tag'),
    #  path('search/',views.search,name="search"),
     path('search/',views.SearchView.as_view(),name="search"),
]

