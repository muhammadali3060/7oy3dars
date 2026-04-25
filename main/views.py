from django.shortcuts import render, redirect

from django.http import HttpRequest, HttpResponse

from .models import Category, Book
from .forms import BookForm,CommentForm


def home(request: HttpRequest):

    categories = Category.objects.all()
    books = Book.objects.all()

    context = {
        'books': books,
        'categories': categories,
        'title': 'Diamond'
    }
    return render(request, 'main/index.html', context)


def book_by_category(request, category_id):
    categories = Category.objects.all()
    category = Category.objects.get(pk=category_id)
    books = Book.objects.filter(category=category, published=True)

    context = {
        'books': books,
        'categories': categories,
        'title': category.name
    }
    return render(request, 'main/index.html', context)


def book_detail(request, book_id: int):
    categories = Category.objects.all()
    book = Book.objects.get(id=book_id)
    context = {
        'categories': categories,
        'book': book,
        'title': book.name,
        'form':CommentForm()
    }
    return render(request, 'main/detail.html', context)


def add_book(request: HttpRequest):
    if request.user.is_staff:
        if request.method == 'POST':
            form = BookForm(data=request.POST, files=request.FILES)
            if form.is_valid():
                book = form.save()
                return redirect('detail', book_id=book.id)
        else:
            form = BookForm()
        context = {
            'form': form
        }
        return render(request, 'main/add_book.html', context)
    else:
        return redirect('home')


def update_book(request, pk: int):
    if request.user.is_staff:
        book = Book.objects.get(pk=pk)
        if request.method == 'POST':
            form = BookForm(data=request.POST, files=request.FILES, instance=book)
            if form.is_valid():
                form.save()
                return redirect('detail', book_id=book.id)
        form = BookForm(instance=book)
        context = {
            'form': form
        }
        return render(request, 'main/add_book.html', context)
    else:
        return redirect('home')


def delete_book(request, pk: int):
    if request.user.is_staff:
        book = Book.objects.get(pk=pk)
        if request.method == 'POST':
            book.delete()
            return redirect('home')
        context = {
            'book': book
        }
        return render(request, 'main/confirm_delete.html', context)
    else:
        return redirect('home')


def about(request: HttpRequest):
    return render(request, 'main/about.html')



# --------------------startcomment

def created_comment(request):
    pass



# --------------------endcomment