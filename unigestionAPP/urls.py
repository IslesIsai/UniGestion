from django.urls import path
from . import views
from unigestionAPP.view.dashboad import dashboard_view

urlpatterns = [
    path('',dashboard_view,name='Dashboard')
]
