from rest_framework.routers import DefaultRouter
from api import views
router = DefaultRouter
from django.urls import path, include

router = DefaultRouter()
router.register('todoapi', views.TodoModelViewSetAPI, basename='todoapi')
router.register('completetask', views.TodoCompleteModelViewSetAPI, basename='completetask')
router.register('favouritetask', views.TodoFavouriteModelViewSetAPI, basename='favouritetask')

urlpatterns = [
    path('', include(router.urls))
]