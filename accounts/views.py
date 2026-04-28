from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from .forms import Register
# Create your views here.


def register(request):
    if request.method == "POST":
        form = Register(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            form.save()
            return redirect('orders:index')
    else:
        form = Register()

    context = {"form":form}
    return render(request, "registration/register.html",context)


# def loginn(request):
#     if request.method == "POST":
#         username = request.POST.get("username")
#         password = request.POST.get("password")

#         user = authenticate(username=username, password=password)
#         if user:
#             login(request, user)
#             print("trueeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee")
#             return redirect(f"orders:index")
#     else:
#         pass

#     return render(request, 'registration/loginn.html')



