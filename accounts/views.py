from django.shortcuts import render, redirect
from .forms import SignupForm
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages


# Create your views here.


def signupView(request):
    if request.method == "POST":
        form = SignupForm(request.POST)
        if form.is_valid():
            form.save()
            send_mail(
                subject="Welcome to Mykolo",
                message="Thank you for signing up to Mykolo. We are glad to have you on board.",
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[form.cleaned_data.get("email")],
                fail_silently=True
            )
            
            messages.success(request, "Account created successfully. Please log in.")
            return redirect("login")
    
        messages.error(request, "There was an error creating your account. Please check the form and try again.")
        return redirect("signup")

    
    else:
       form = SignupForm()
       return render(
           request,
           template_name="registration/signup.html",
           context={
               "form": form
           }
       ) 