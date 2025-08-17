from django.urls import path
from .views import view_1, view_2, view_3

urlpatterns = [
    path('', view_1, name='view_1'),
    path('view_2/', view_2, name='view_2'),
    path('view_3/', view_3, name='view_3'),
]