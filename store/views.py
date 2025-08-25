from django.shortcuts import render, redirect,get_object_or_404
from .models import Product,Category
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import UserRegisterForm

# Create your views here.
def category(request, foo):
    foo = foo.replace('-', ' ')
    category = get_object_or_404(Category, name=foo)
    products = Product.objects.filter(category=category)
    context = {'products': products}
    return render(request, 'store/category.html', context)

def product(request, pk):
    product = Product.objects.get(id=pk)
    context = {'product': product,'category':category}
    return render(request, 'store/product.html', context=context)

def home(request):
    products = Product.objects.all()
    context = {'products': products}    
    return render(request, 'store/home.html',context=context)

def about(request):
    return render(request, 'store/about.html')

def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, "You have successfully logged in.")
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password.")
            return redirect('login')
    return render(request, 'store/login.html')

def user_logout(request):
    logout(request)
    messages.info(request, "You have successfully logged out.")
    return redirect('home')

def register(request):
    form = UserRegisterForm()
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password1')
            user = authenticate(username=username, password=password)
            login(request, user)
            messages.success(request, f'Account created for {username}!')
            return redirect('login')
        else:
            messages.error(request, "Registration failed. Please correct the errors below.")    
    else:
        form = UserRegisterForm()
    return render(request, 'store/register.html', {'form': form})
    