from django.urls import path
from . import views 
 
urlpatterns = [
    path('',views.HomeView.as_view()),
    path('add/',views.AddView.as_view()),
]
