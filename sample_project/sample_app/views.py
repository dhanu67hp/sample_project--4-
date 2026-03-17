from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from .models import Employee

@login_required(login_url='login')
def employee_list(request):
    employees = Employee.objects.all()
    return render(request, 'list.html', {'data': employees})

@login_required(login_url='login')
def add_employee(request):
    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        department = request.POST['department']
        salary = request.POST['salary']
        Employee.objects.create(name=name, email=email, department=department, salary=salary)
        return redirect('employee_list')
    return render(request, 'add.html')

@login_required(login_url='login')
def update_employee(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        employee.name = request.POST['name']
        employee.email = request.POST['email']
        employee.department = request.POST['department']
        employee.salary = request.POST['salary']
        employee.save()
        return redirect('employee_list')
    return render(request, 'update.html', {'employee': employee})

@login_required(login_url='login')
def delete_employee(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        employee.delete()
        return redirect('employee_list')
    return render(request, 'delete.html', {'employee': employee})

