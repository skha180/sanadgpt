from django.urls import path
from . import views
urlpatterns=[path('ask/',views.ask,name='research_ask'),path('history/',views.history,name='research_history'),path('<int:pk>/',views.question_detail,name='question_detail'),path('<int:pk>/delete/',views.question_delete,name='question_delete')]
