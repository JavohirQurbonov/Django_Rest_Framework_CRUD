from django.urls import path
from page import views
from page.page_views import rent
from rest_framework.generics import CreateAPIView

urlpatterns=[
    path('list/',views.CarListAPIView.as_view(),name='list'),
    path('create/',views.CarCreateAPIView.as_view(),name='create'),
    path('retrieve/<int:pk>',views.CarRetrieveAPIView.as_view(),name='retrieve'),
    path('update/<int:pk>',views.CarRetrieveUpdateAPIView.as_view(),name='update'),
    path('destroy/<int:pk>',views.CarRetrieveDestroyAPIView.as_view(),name='destroy'),

    #RENT CRUD
    path('list/rent/',rent.RentListAPIView.as_view(),name='list'),
    path('create/rent/',rent.RentCreateAPIView.as_view(),name='create'),
]