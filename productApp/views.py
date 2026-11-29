from django.shortcuts import render, redirect, get_object_or_404
from .models import Products, ProductSpec, Category
from .forms import ProductForm, SpecForm
from django.contrib.auth.decorators import login_required, user_passes_test
from .utils import user_is_staff
from django.contrib import messages

# Create your views here.


# functions based view
# class based view

def homeView(request):
    username = "Kingsley"
    products = Products.objects.all().order_by("?")[:3]
    return render(
        request, 
        template_name="index.html",
        context={
            "username": username,
           "products": products
        }
        
        
    )


def aboutView(request):

    return render(request, template_name="about.html")



def productView(request):

    products = Products.objects.all().order_by("-created_at")
    # products = Products.objects.filter(quantity__gte = 20)
    # products = Products.objects.filter(quantity__lte = 20)
    # products = Products.objects.filter(title__icontains = "Gucci")
    # products = Products.objects.filter(category__id = 1)
    # products = Products.objects.filter(category__name__icontains = "elec")
    print(products)

    # product = Products.objects.get(id = 1)
    # specs = ProductSpec.objects.filter(product = product)
    # print(specs)


    # print(product.specs.all())
    # print(product.descrption)


    return render(
            request, 
            template_name="product.html",
            context={
                "products": products
            }
        ) 



def singleProduct(request, id):
    try:
        product = Products.objects.get(id = id)
    except Products.DoesNotExist:
        return redirect("products")


    spec_form = SpecForm()
    # product = get_object_or_404(Products, id=id)


    
    return render(
        request,
        template_name="single.html",
        context= {
            "product": product,
            "spec_form": spec_form
        }
    )


@user_passes_test(lambda user: user.is_authenticated and user.is_staff)
@user_passes_test(user_is_staff)
def addProductView(request):

    if request.method=="POST":
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Product added successfully.")
        messages.error(request, "There was an error adding the product. Please check the form and try again.")

        return redirect("products")

    else:

        form = ProductForm()
        return render(
            request,
            template_name="form.html",
            context={
                "form": form

            }


        )

@user_passes_test(user_is_staff)
def deleteProduct(request, id):
    try:
        product = Products.objects.get(id = id)
    except Products.DoesNotExist:
        return redirect("products")
    
    
    product.delete()
    messages.success(request, "Product deleted successfully.")
    return redirect("products")


@user_passes_test(user_is_staff)
def editProduct(request, id):
    try:
        product = Products.objects.get(id = id)
    except Products.DoesNotExist:
        return redirect("products")
    
    if request.method=="POST":
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, "Product updated successfully.")
        else:
            messages.error(request, "There was an error updating the product. Please check the form and try again.")
        return redirect("single-product", id)
            
    else:
        
        form = ProductForm(instance=product)
        return render(
            request,
            template_name="form.html",
            context={
                "form": form
            }
        )

@user_passes_test(user_is_staff)
def addProductSpec(request, id):
    try:
        product = Products.objects.get(id = id)
    except Products.DoesNotExist:
        return redirect("products")
    
    if request.method == "POST":
        spec_form = SpecForm(request.POST)
        if spec_form.is_valid():
            form = spec_form.save(commit=False)
            form.product = product
            form.save()
            messages.success(request, "Product specification added successfully.")
        else:
            messages.error(request, "There was an error adding the product specification. Please check the form and try again.")
            
            
    return redirect("single-product", id)
