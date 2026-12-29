
from django.shortcuts import get_object_or_404

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Employee
from .serializers import EmployeeSerializer


class EmployeeListAPIView(APIView):

    # GET /api/cbv/employees/
    def get(self, request):

        employees = Employee.objects.all().order_by("id")

        serializer = EmployeeSerializer(
            employees,
            many=True
        )

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    # POST /api/cbv/employees/
    def post(self, request):

        serializer = EmployeeSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class EmployeeDetailAPIView(APIView):

    def get_object(self, employee_id):

        return get_object_or_404(
            Employee,
            id=employee_id
        )

    # GET /api/cbv/employees/1/
    def get(self, request, employee_id):

        employee = self.get_object(employee_id)

        serializer = EmployeeSerializer(employee)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    # PUT /api/cbv/employees/1/
    def put(self, request, employee_id):

        employee = self.get_object(employee_id)

        serializer = EmployeeSerializer(
            employee,
            data=request.data
        )

        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    # PATCH /api/cbv/employees/1/
    def patch(self, request, employee_id):

        employee = self.get_object(employee_id)

        serializer = EmployeeSerializer(
            employee,
            data=request.data,
            partial=True
        )

        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    # DELETE /api/cbv/employees/1/
    def delete(self, request, employee_id):

        employee = self.get_object(employee_id)

        employee.delete()

        return Response(
            status=status.HTTP_204_NO_CONTENT
        )
