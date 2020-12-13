from django.shortcuts import render, redirect, reverse
from django.forms import inlineformset_factory
from django.http import HttpResponse
from django.contrib.auth import login, authenticate
from .models import *
from .forms import LogForm, TechForm
from .filters import LogFilter

def userInfo(request):
    employees = Employee.objects.all()
    return render(request, 'AppCreativeWork/user_info.html', {'employees': employees})


def dashboard(request):
    employees = list(Employee.objects.all())
    logs = []
    for employee in employees:
        for log in employee.log_set.all():
            logs.append(log)
    context = {'employee': employee, 'logs': logs, 'employees': employees}
    return render(request, 'AppCreativeWork/dashboard.html', context)


def tech(request):
    techs = Technical.objects.all()
    return render(request, 'AppCreativeWork/tech.html', {'techs': techs})

def employee(request, pk_test):
    employee = Employee.objects.get(id=pk_test)
    logs = employee.log_set.all()
    context = {'employee': employee, 'logs': logs}
    return render(request, 'AppCreativeWork/employee.html', context)

def createLog(request, pk):
    employee_record = Employee.objects.get(id=pk)
    form = LogForm(initial={'employee': employee_record})
    if request.method == 'POST':
        form = LogForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(reverse('employee', kwargs={"pk_test": pk}))
            # return redirect('/')
    context = {'form': form}
    return render(request, 'AppCreativeWork/log_form.html', context)

def updateLog(request, pk_em, pk):
    employee_record = Employee.objects.get(id=pk_em)
    log = Log.objects.get(id=pk)
    form1 = LogForm(initial={'employee': employee_record})
    form = LogForm(instance=log)
    if request.method == 'POST':
        form = LogForm(request.POST, instance=log)
        if form.is_valid():
            form.save()
            #return redirect('/')
            return redirect(reverse('employee', kwargs={"pk_test": pk_em}))
    context = {'form1': form1, 'form': form}
    return render(request, 'AppCreativeWork/log_form.html', context)

def deleteLog(request, pk_em, pk):
    employee_record = Employee.objects.get(id=pk_em)
    log = Log.objects.get(id=pk)
    if request.method == 'POST':
        log.delete()
        return redirect(reverse('employee', kwargs={"pk_test": pk_em}))
    context = {'employee': employee_record,'item': log}
    return render(request, 'AppCreativeWork/delete.html', context)

def createTech(request):
    form = TechForm()
    if request.method == 'POST':
        form = TechForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(reverse('tech'))
    context = {'form': form}
    return render(request, 'AppCreativeWork/tech_form.html', context)

def updateTech(request, pk):
    techrecord = Technical.objects.get(id=pk)
    form = TechForm(instance=techrecord)
    if request.method == 'POST':
        form = TechForm(request.POST, instance=techrecord)
        if form.is_valid():
            form.save()
            return redirect(reverse('tech'))
    context = {'form': form}
    return render(request, 'AppCreativeWork/tech_form.html', context)

def deleteTech(request, pk):
    techrecord = Technical.objects.get(id=pk)
    if request.method == 'POST':
        techrecord.delete()
        return redirect(reverse('tech'))
    context = {'item': techrecord}
    return render(request, 'AppCreativeWork/delete_tech.html', context)




