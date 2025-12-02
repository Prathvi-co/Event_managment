from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import EventViewSet, RSVPView, ReviewViewSet

router = DefaultRouter()
router.register(r'events', EventViewSet, basename='event')

urlpatterns = [
    path('', include(router.urls)),
    path('events/<int:event_pk>/rsvp/', RSVPView.as_view({'post': 'create'}), name='event-rsvp'),
    path('events/<int:event_pk>/rsvp/<int:pk>/', RSVPView.as_view({'patch': 'partial_update'}), name='event-rsvp-update'),
    path('events/<int:event_pk>/reviews/', ReviewViewSet.as_view({'get': 'list', 'post': 'create'}), name='event-reviews'),
    path('events/<int:event_pk>/reviews/<int:pk>/', ReviewViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'}), name='event-review-detail'),
]
