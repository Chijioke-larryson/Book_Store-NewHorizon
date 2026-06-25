from django.shortcuts import get_object_or_404, render

from .models import Book, Category

# Create your views here.

def home(request):
    latest_books = Book.objects.select_related('category').order_by('-created_at')[:6]
    categories = Category.objects.order_by('name')
    context = {
        'latest_books': latest_books,
        'categories': categories,
    }
    return render(request, 'store/home.html', context)

def book_list(request):
    books = Book.objects.select_related('category').order_by('-created_at')
    categories = Category.objects.order_by('name')

    query = request.GET.get('q', '').strip()
    category_id = request.GET.get('category', '').strip()

    if query:
        books = books.filter(title__icontains=query)

    if category_id:
        books = books.filter(category_id=category_id)

    context = {
        'books': books,
        'categories': categories,
        'query': query,
        'selected_category': category_id,
    }

    return render(request, 'store/book_list.html', context  )

def book_detail(request, book_id):
    book = get_object_or_404(Book.objects.select_related('category'), id=book_id)
    related_books = (
        Book.objects.select_related('category')
        .filter(category=book.category)
        .exclude(id=book.id)
        .order_by('-created_at')[:4]
    )
    context = {
        'book': book,
        'related_books': related_books,
    }
    return render(request, 'store/book_detail.html', context)