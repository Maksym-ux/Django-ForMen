from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, get_object_or_404, redirect

from main.form import CustomUserCreationForm, FeedbackForm
from main.models import Product, Feedback


# Create your views here.
def index(request):
    return render(request, 'index.html')

def catalog(request):
    category = request.GET.get('category')
    if category:
        products = Product.objects.filter(category=category)
    else:
        products = Product.objects.all()
    categories = Product.objects.values_list('category', flat=True).distinct()
    return render(request, 'catalog.html', {'products': products, 'categories': categories, 'selected_category': category})

def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    related = Product.objects.filter(category=product.category).exclude(id=product.id)[:4]
    return render(request, 'product.html', {'product': product, 'related_products': related})

# def register_view(request):
#     if request.method == 'POST':
#         form = CustomUserCreationForm(request.POST)
#         if form.is_valid():
#             form.save()
#             messages.success(request, 'Реєстрація успішна. Увійдіть.')
#             return redirect('login')
#     else:
#         form = CustomUserCreationForm()
#     return render(request, 'register.html', {'form': form})
#
#
# def login_view(request):
#     if request.method == 'POST':
#         username = request.POST.get('username')
#         password = request.POST.get('password')
#         user = authenticate(request, username=username, password=password)
#         if user:
#             login(request, user)
#             return redirect('index')
#         else:
#             messages.error(request, 'Неправильний логін або пароль')
#     return render(request, 'login.html')
from django.http import JsonResponse

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({'message': 'success'})
            return redirect('index')
        else:
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({'message': 'error'}, status=400)
            messages.error(request, 'Неправильний логін або пароль')

    return render(request, 'login.html')


def register_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({'message': 'success'})
            messages.success(request, 'Реєстрація успішна. Увійдіть.')
            return redirect('login')
        else:
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({'message': 'error'}, status=400)
    else:
        form = CustomUserCreationForm()
    return render(request, 'register.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('index')

@login_required
def view_cart(request):
    # simple cart stored in session for starter project
    cart = request.session.get('cart', {})
    products = []
    total = 0
    for pid, qty in cart.items():
        try:
            p = Product.objects.get(id=int(pid))
            products.append({'product': p, 'quantity': qty})
            total += p.price * qty
        except Product.DoesNotExist:
            continue
    return render(request, 'cart.html', {'cart_items': products, 'total': total})


def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})

    # перетворюємо id у str, бо Django session keys — завжди рядки
    pid = str(product_id)
    cart[pid] = cart.get(pid, 0) + 1

    request.session['cart'] = cart
    messages.success(request, 'Товар додано до кошика!')
    return redirect('catalog')


@login_required
def clear_cart(request):
    request.session['cart'] = {}
    messages.info(request, 'Кошик очищено.')
    return redirect('view_cart')


# def feedback_view(request):
#     """Зворотній зв’язок"""
#     if request.method == 'POST':
#         form = FeedbackForm(request.POST)
#         if form.is_valid():
#             form.save()
#             messages.success(request, 'Дякуємо за ваш відгук!')
#             return redirect('index')
#     else:
#         form = FeedbackForm()
#     return render(request, 'feedback.html', {'form': form})
from django.http import JsonResponse

def feedback_view(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            fb = form.save(commit=False)
            if request.user.is_authenticated:
                fb.user = request.user
            fb.save()

            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({'message': 'success'})
            else:
                messages.success(request, "Дякуємо за ваш відгук!")
                return redirect('feedback')
        else:
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({'message': 'error'}, status=400)

    form = FeedbackForm()
    return render(request, 'feedback.html', {'form': form})

@staff_member_required
def feedback_list(request):
    feedbacks = Feedback.objects.all().order_by('-created_at')
    return render(request, 'feedback_list.html', {'feedbacks': feedbacks})