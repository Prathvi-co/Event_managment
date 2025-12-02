from rest_framework import viewsets, status, mixins
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.filters import SearchFilter
from django.db import models
from django_filters.rest_framework import DjangoFilterBackend
from .models import Event, RSVP, Review
from .serializers import EventSerializer, RSVPSerializer, ReviewSerializer
from .permissions import IsOrganizerOrReadOnly, IsInvitedOrPublic

class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.all()
    serializer_class = EventSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['location', 'organizer__username']
    search_fields = ['title', 'location', 'description']

    def get_permissions(self):
        if self.action in ['create']:
            return [IsAuthenticated()]
        if self.action in ['update', 'partial_update', 'destroy']:
            return [IsAuthenticated(), IsOrganizerOrReadOnly()]
        if self.action in ['retrieve']:
            return [IsInvitedOrPublic()]
        return [AllowAny()]

    def get_queryset(self):
        user = self.request.user
        if self.action == 'list':
            if user.is_authenticated:
                return Event.objects.filter(models.Q(is_public=True) | models.Q(invited=user) | models.Q(organizer=user)).distinct()
            return Event.objects.filter(is_public=True)
        return super().get_queryset()

    def perform_create(self, serializer):
        serializer.save(organizer=self.request.user)


class RSVPView(mixins.CreateModelMixin, mixins.UpdateModelMixin, viewsets.GenericViewSet):
    serializer_class = RSVPSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return RSVP.objects.all()

    def create(self, request, event_pk=None):
        data = request.data.copy()
        data['event'] = event_pk
        serializer = self.get_serializer(data=data)
        serializer.context['request'] = request
        serializer.is_valid(raise_exception=True)
        obj = serializer.save()
        return Response(RSVPSerializer(obj).data, status=status.HTTP_201_CREATED)

    def partial_update(self, request, pk=None, event_pk=None):
        try:
            rsvp = RSVP.objects.get(event__id=event_pk, user__id=pk)
        except RSVP.DoesNotExist:
            return Response({'detail': 'RSVP not found'}, status=status.HTTP_404_NOT_FOUND)
        serializer = self.get_serializer(rsvp, data=request.data, partial=True)
        serializer.context['request'] = request
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)


class ReviewViewSet(viewsets.ModelViewSet):
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        event_id = self.kwargs.get('event_pk')
        return Review.objects.filter(event__id=event_id)

    def perform_create(self, serializer):
        event_id = self.kwargs.get('event_pk')
        serializer.save(user=self.request.user, event_id=event_id)

    def list(self, request, event_pk=None):
        queryset = self.get_queryset()
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
