from django.shortcuts import render

from rest_framework.views import APIView

from rest_framework.response import Response

from.models import student

from . serializers import StudentSerializer

from rest_framework.authentication import BasicAuthentication,TokenAuthentication

from rest_framework.permissions import IsAuthenticated, AllowAny,IsAdminUser,IsAuthenticatedOrReadOnly

from rest_framework.generics import ListCreateAPIView,RetrieveUpdateDestroyAPIView

from authentication.permissions import IsAdmin, IsUser

from rest_framework_simplejwt.authentication import JWTAuthentication



# Create your views here.

class StudentListCreateView(APIView):

    serializer_class = StudentSerializer

    authentication_classes = [JWTAuthentication] 


    def get_permissions(self):

       permissions = []

       if self.request.method== 'POST':
           
           permissions = [IsAdmin]

       return [permission() for permission in permissions]


    def get(self,request,*args,**kwargs):

        students = student.objects.all()

        serializer = self.serializer_class(students,many=True)

        return Response(serializer.data,status=200)


    def post(self,request,*args,**kargs):

        serializer = self.serializer_class(data=request.data)

        if serializer.is_valid() :

            serializer.save()

            data = {'msg':'student is created successfully'}

            return Response(data,status=201)

        else :

            return Response(serializer.errors,status=400)

class StudentRetrieveUpdateDestroyView(APIView):

    serializer_class = StudentSerializer

    def get(self,request,*args,**kwargs):

        id = kwargs.get('id')

        students = student.objects.get(id=id)

        serializer =  self.serializer_class(students)

        return Response(serializer.data,status=200)

    def patch(self,request,*args,**kwargs):

        id = kwargs.get('id')

        students = student.objects.get(id=id)

        serializer = self.serializer_class(instance=students,data=request.data,partial=True)

        if serializer.is_valid():

            serializer.save()

            data = {'msg':'student updated successfully'}

            return Response(data,status=200)

        return Response(serializer.errors,status=400)

    def delete(self,request,*args,**kwargs):

        id = kwargs.get('id')
        
        students = student.objects.get(id=id)

        students.delete()

        data =  {'msg':'student deleted successfully'}

        return Response(data,status=200)

