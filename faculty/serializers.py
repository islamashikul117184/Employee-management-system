from faculty.models import *
from rest_framework import serializers


class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model=Department
        fields='__all__'
        
class DesignationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Designation
        fields='__all__'

class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = '__all__'

class AttendanceSerializer(serializers.ModelSerializer):
    class Meta:
        model=Attendance
        fields='__all__'

class LeaveSerializer(serializers.ModelSerializer):
    class Meta:
        model=Leave
        fields='__all__'

class SalarySerializer(serializers.ModelSerializer):
    class Meta:
        model=Salary
        fields='__all__'