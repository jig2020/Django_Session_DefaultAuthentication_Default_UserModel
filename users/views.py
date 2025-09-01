from django.shortcuts import render, redirect  #wen we successfully save a user then it should redirect the user to th post list page
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib import messages

# Create your views here.
def register(request):
    if request.method == 'POST':
        form= UserCreationForm(request.POST)
        if form.is_valid():   #nested if statement
            #form.save() user saved after registered but not login automatically
            login(request, form.save())    #form save will return a user value
            return redirect("posts:list")
        else:
            messages.error(request, "Registration failed. Please check your details.")
    else:
        form = UserCreationForm()  #returns an empty form            
    return render(request, 'users/register.html', {"form":form})  #3 diff possibilities



def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():            
            #Login here
            login(request, form.get_user())   #after logging in we need to get the user value
            if "next" in request.POST:
                return redirect(request.POST.get('next'))
            else:
                return redirect("posts:list")   #reversing to the name from urls
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
    return render(request, 'users/login.html', {"form":form})


def logout_view(request):
    if request.method == "POST":
        logout(request)
        return redirect("posts:list")
    return render(request, 'users/logout.html')