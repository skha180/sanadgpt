from django.urls import path
from . import views
urlpatterns=[path('',views.source_list,name='library_list'),path('add/',views.source_create,name='source_add'),path('<int:pk>/',views.source_detail,name='source_detail'),path('<int:pk>/edit/',views.source_edit,name='source_edit'),path('<int:pk>/delete/',views.source_delete,name='source_delete')]
