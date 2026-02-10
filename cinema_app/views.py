from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticatedOrReadOnly
# from rest_framework import generics
from .models import Movie
from .serializers import MovieSerializer

from rest_framework.decorators import action
from rest_framework.response import Response


# class MovieCreateAPIView(generics.CreateAPIView):
#     queryset = Movie.objects.all()
#     serializer_class = MovieSerializer


#     @action(detail=True,methods=["post"], url_path="ban")
#     def banMovie(self,request,pk=None):
#         movie=self.get_object()
#         if movie.status=="ban":
#             return Response({"detail":"Movie already banned"}, status=405)
#         movie.status="ban"
#         movie.save()
#         return Response({"id":movie.id,"status":movie.status}, status=200)

# class MovieListAPIView(generics.ListAPIView):
#     queryset = Movie.objects.all()
#     serializer_class = MovieSerializer


# class MovieRetrieveAPIView(generics.RetrieveAPIView):
#     queryset = Movie.objects.all()
#     serializer_class = MovieSerializer


# class MovieUpdateAPIView(generics.UpdateAPIView):
#     queryset = Movie.objects.all()
#     serializer_class = MovieSerializer


# class MovieDeleteAPIView(generics.DestroyAPIView):
#     queryset = Movie.objects.all()
#     serializer_class = MovieSerializer


# #_______________________________________________________


# class CategoryCreateAPIView(generics.CreateAPIView):
#     queryset = Category.objects.all()
#     serializer_class = CategorySerializer

# class CategoryListAPIView(generics.ListAPIView):
#     queryset = Category.objects.all()
#     serializer_class = CategorySerializer

# class CategoryRetrieveAPIView(generics.RetrieveAPIView):
#     queryset = Category.objects.all()
#     serializer_class = CategorySerializer

# class CategoryUpdateAPIView(generics.UpdateAPIView):
#     queryset = Category.objects.all()
#     serializer_class = CategorySerializer

# class CategoryDeleteAPIView(generics.DestroyAPIView):
#     queryset = Category.objects.all()
#     serializer_class = CategorySerializer





class MovieViewSet(ModelViewSet):
    queryset=Movie.objects.all()
    serializer_class=MovieSerializer
    permission_classes=[IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        return serializer.save(user=self.request.user)


    @action(detail=True,methods=["post"], url_path="ban")
    def banMovie(self,request,pk=None):
        movie=self.get_object()
        if movie.status=="ban":
            return Response({"detail":"Movie already banned"}, status=405)
        movie.status="ban"
        movie.save()
        return Response({"id":movie.id,"status":movie.status}, status=200)
    
    @action(detail=True, methods=["post"], url_path="unban")
    def unban_movie(self, request, pk=None):
        movie = self.get_object()
        if movie.status == "unban":
            return Response({"detail": "Movie already unbanned"},status=405)
        movie.status = "unban"
        movie.save()
        return Response({"id": movie.id, "status": movie.status},status=200)