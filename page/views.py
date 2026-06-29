from rest_framework.generics import CreateAPIView, ListAPIView, RetrieveAPIView, RetrieveUpdateAPIView, \
    RetrieveDestroyAPIView
from page.models import Blog, Car
from page.serializers import BlogSerializer, BlogListSerializer, CarCreateSerializer, CarListSerializer, \
    CarRetrieveDestroySerializer


# Create your views here.

class BlogCreateAPIView(CreateAPIView):
    serializer_class = BlogSerializer
    queryset = Blog.objects.all()

class BlogListAPIView(ListAPIView):
    serializer_class = BlogListSerializer
    queryset = Blog.objects.all()

class CarListAPIView(ListAPIView):
    queryset = Car.objects.all()
    serializer_class = CarListSerializer

class CarCreateAPIView(CreateAPIView):
    queryset = Car.objects.all()
    serializer_class = CarCreateSerializer

class CarRetrieveAPIView(RetrieveAPIView):
    queryset = Car.objects.all()
    serializer_class = CarListSerializer

class CarRetrieveUpdateAPIView(RetrieveUpdateAPIView):
    queryset = Car.objects.all()
    serializer_class = CarCreateSerializer

class CarRetrieveDestroyAPIView(RetrieveDestroyAPIView):
    queryset = Car.objects.all()
    serializer_class = CarRetrieveDestroySerializer