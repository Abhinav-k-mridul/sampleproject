from django.shortcuts import render, redirect
from app1.models import *

def page1(request):

    return render(request,"bar.html")

def page2(request):
    return render(request,"form.html")


def std_insert(request):
    if request.method == "POST":
        data = Student()
        data.std_name = request.POST['std_name']
        data.std_age = request.POST['age']
        data.std_place = request.POST['place']

        data.save()

        return redirect('/view_student/')

def course_insert(request):
    if request.method=="POST":
        data = course()
        data.course_id = request.POST['course_id']
        data.course_name = request.POST['course_name']
        data.course_duration = request.POST['course_duration']
        data.course_description = request.POST['description']

        data.save()

        return render(request,"view_course.html")


def view_student(request):
    data = Student.objects.all()
    return render(request,'view_std.html',{'data':data})


def page3(request):

    return render(request,"barrr.html")

def firstpage(request):
    return render(request,"page3.html")

def saveproduct(request):
    data=product()
    data.product_name=request.POST.get('product_name')
    data.product_price=request.POST.get('price')
    data.product_stock=request.POST.get('stock')
    data.save()

    return render(request,"barrr.html")

def page4(request):
    return render(request, "barrr.html")

def secondpage(request):
    return render(request,"page4.html")

def savecategory(request):
    data=category()
    data.category_name = request.POST.get('name')
    data.category_description = request.POST.get('description')
    data.save()
    return render(request, "barrr.html")

def thirdpage(request):
    data = product.objects.all()
    return render(request,'view_prd.html',{'data':data})

def fourthpage(request):
    data = category.objects.all()
    return render(request,'view_cat.html', {'data': data})

def page20(request):
    return render(request, "sample.html")


def removecategory(request,cid):
    data=category.objects.get(category_id=cid)
    data.delete()
    return redirect('/four')

def removeprod(request,pid):
    data=product.objects.get(product_id=pid)
    data.delete()
    return redirect('/third')
    
def updateprod(request,pid):
    data= product.objects.get(product_id = pid)
    return render(request,"updateproduct.html", {'data':data})

def update_product_post(request):
    if request.method=='POST':
        product_id = request.POST['product_id']
        data = product.objects.get(product_id=product_id)
        data.product_name=request.POST['product_name']
        data.product_price = request.POST['product_price']
        data.product_stock = request.POST['product_stock']

        data.save()
        return redirect('/third')
# Create your views here.

def updatecat(request,cid):
    data= category.objects.get(category_id = cid)
    return render(request,"updatecategory.html", {'data':data})


def update_category_post(request):
    if request.method=='POST':
        category_id = request.POST['category_id']
        data = category.objects.get(category_id=category_id)
        data.category_name = request.POST['category_name']
        data.category_description = request.POST['category_description']
        data.save()
        return redirect('/four')