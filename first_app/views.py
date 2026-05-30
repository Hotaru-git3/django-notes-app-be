from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Movie
from .serializers import MovieSerializer

@api_view(['GET', 'POST'])
def movie_list(request):

    if request.method == 'GET':
        movies = Movie.objects.all()
        serializer = MovieSerializer(movies, many=True)
        return Response({
            "status": "success",
            "message": "Daftar movie berhasil diambil",
            "data": serializer.data
        })
    
    # ===== POST: Tambah movie baru =====
    elif request.method == 'POST':
        serializer = MovieSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                "status": "success",
                "message": "Movie berhasil ditambahkan",
                "data": serializer.data
            }, status=status.HTTP_201_CREATED)
        return Response({
            "status": "error",
            "message": "Data tidak valid",
            "errors": serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def movie_detail(request, pk):
    # Cari movie by primary key
    try:
        movie = Movie.objects.get(pk=pk)
    except Movie.DoesNotExist:
        return Response({
            "status": "error",
            "message": f"Movie dengan ID {pk} tidak ditemukan"
        }, status=status.HTTP_404_NOT_FOUND)
    
    # ===== GET: Detail satu movie =====
    if request.method == 'GET':
        serializer = MovieSerializer(movie)
        return Response({
            "status": "success",
            "data": serializer.data
        })
    
    # ===== PUT: Update movie =====
    elif request.method == 'PUT':
        serializer = MovieSerializer(movie, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                "status": "success",
                "message": "Movie berhasil diupdate",
                "data": serializer.data
            })
        return Response({
            "status": "error",
            "message": "Data tidak valid",
            "errors": serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)
    
    # ===== DELETE: Hapus movie =====
    elif request.method == 'DELETE':
        movie.delete()
        return Response({
            "status": "success",
            "message": f"Movie '{movie.title}' berhasil dihapus"
        }, status=status.HTTP_200_OK)