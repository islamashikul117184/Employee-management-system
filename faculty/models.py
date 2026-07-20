from django.db import models


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Department(TimeStampedModel):
    name = models.CharField(max_length=100, unique=True)
    building = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Designation(TimeStampedModel):
    title = models.CharField(max_length=100)

    def __str__(self):
        return self.title


class Employee(TimeStampedModel):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20)

    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        related_name="employees"
    )

    designation = models.ForeignKey(
        Designation,
        on_delete=models.CASCADE,
        related_name="employees"
    )

    joining_date = models.DateField()

    def __str__(self):
        return self.name


class Attendance(TimeStampedModel):
    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE,
        related_name="attendance"
    )

    date = models.DateField()
    status = models.CharField(max_length=20)

    def __str__(self):
        return self.employee.name


class Leave(TimeStampedModel):
    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE,
        related_name="leaves"
    )

    reason = models.TextField()
    status = models.CharField(
        max_length=20,
        default="Pending"
    )

    def __str__(self):
        return self.employee.name


class Salary(TimeStampedModel):
    employee = models.OneToOneField(
        Employee,
        on_delete=models.CASCADE,
        related_name="salary"
    )

    basic_salary = models.PositiveIntegerField()
    bonus = models.PositiveIntegerField(default=0)
    deduction = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.employee.name