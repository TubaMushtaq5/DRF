from .models import Task
from rest_framework.response import Response
from .serializers import TaskSerializer
from rest_framework.decorators import api_view,APIView
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework import mixins, generics
from rest_framework.viewsets import ModelViewSet
from django.contrib.auth import authenticate, login, logout
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from .permissions import IsOwner

from rest_framework.response import Response

# -------------------- #
# Login View
# -------------------- #
@api_view(['POST'])
@permission_classes([AllowAny])
def login_view(request):
    username = request.data.get('username')
    password = request.data.get('password')
    print("Attempting login for user:", username)
    user = authenticate(request, username=username, password=password)
    if user is not None:
        login(request, user)  # creates session
        return Response({"message": f"Logged in as {user.username}"})
    return Response({"error": "Invalid credentials"}, status=400)

# -------------------- #
# Logout View
# -------------------- #
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout_view(request):
    logout(request)
    return Response({"message": "Logged out successfully"})

# -------------------- #
# Test Authenticated User
# -------------------- #
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def me_view(request):
    return Response({"username": request.user.username})

# ------------------- #
# Function class based view #
# ------------------- #
@api_view(['GET'])
def task_list(request):
    tasks = Task.objects.all()
    serializer = TaskSerializer(tasks, many=True)
    return Response(serializer.data)

# ------------------- #
#  class based #
# ------------------- #
class TaskListAPIView(APIView):

    def get(self, request):
        tasks = Task.objects.all()
        serializer = TaskSerializer(tasks, many=True)
        return Response(serializer.data)

# ------------------------------- #
# Generic class based without mixins#
# ------------------------------- #
#Automatic GET + POST handling
class TaskListCreateView(ListCreateAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated, IsOwner]

    def get_queryset(self):
        return Task.objects.filter(user=self.request.user)

#Automatic GET + PUT/PATCH/DELETE handling
class TaskRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer

# ------------------------------- #
# Generic class based with mixins #
# ------------------------------- #
class TaskMixinView(mixins.ListModelMixin,
                    mixins.CreateModelMixin,
                    generics.GenericAPIView):

    queryset = Task.objects.all()
    serializer_class = TaskSerializer

    def get(self, request):
        return self.list(request)

    def post(self, request):
        return self.create(request)
    

# ------------------------------- #
#           Viewset               #
# ------------------------------- #
class TaskViewSet(ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    # permission_classes = [IsAuthenticated, IsOwner]

    # def get_queryset(self):
    #     return Task.objects.filter(user=self.request.user)



#---------------------------------------------#
# Custom Login View (for token authentication) #
#------------------------------- -------------#

