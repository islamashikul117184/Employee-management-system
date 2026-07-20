from django.urls import path
from faculty.views import (
    DepartmentCreateListAPIView,
    DepartmentUpdateDeleteAPIView,
    DesignationCreateListAPIView,
    DesignationUpdateDeleteAPIView,
    EmployeeCreateListAPIView,
    EmployeeUpdateDeleteAPIView,
)

urlpatterns = [
    path(
        'department/',
        DepartmentCreateListAPIView.as_view(),
        name='department-list-create'
    ),

    path(
        'department/<int:pk>/',
        DepartmentUpdateDeleteAPIView.as_view(),
        name='department-update-delete'
    ),

    path(
        'designation/',
        DesignationCreateListAPIView.as_view(),
        name='designation-list-create'
    ),

    path(
        'designation/<int:pk>/',
        DesignationUpdateDeleteAPIView.as_view(),
        name='designation-update-delete'
    ),

    path(
        'employee/',
        EmployeeCreateListAPIView.as_view(),
        name='employee-list-create'
    ),

    path(
        'employee/<int:pk>/',
        EmployeeUpdateDeleteAPIView.as_view(),
        name='employee-update-delete'
    ),
]