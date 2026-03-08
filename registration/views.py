from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.contrib import messages

from .models import User
from .forms import UserForm

# Create your views here.
@login_required
def user_list(request):
    # allow searching by name or email
    query = request.GET.get('q', '')
    if query:
        records = User.objects.filter(name__icontains=query) | User.objects.filter(email__icontains=query)
    else:
        records = User.objects.all()
    # keep deterministic order to avoid pagination warnings
    records = records.order_by('name')

    paginator = Paginator(records, 10)  # show 10 users per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'Listingpage.html', {'page_obj': page_obj, 'query': query})

@login_required
def AddUser(request):
    form = UserForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'User created successfully!')
        return redirect('user_list')
    return render(request, 'Add.html', {'form': form})

@login_required
def EditUser(request, id=None):
    one_rec = get_object_or_404(User, pk=id)
    form = UserForm(request.POST or None, request.FILES or None, instance=one_rec)
    if form.is_valid():
        form.save()
        messages.success(request, 'User updated successfully!')
        return redirect('user_list')
    return render(request, 'Edit.html', {'form': form})

@login_required
def DeleteUser(request, id=None):
    one_rec = get_object_or_404(User, pk=id)
    if request.method == "POST":
        one_rec.delete()
        messages.success(request, 'User deleted successfully!')
        return redirect('user_list')
    return render(request, 'Delete.html', {'user': one_rec})

@login_required
def ViewUser(request, id=None):
    one_rec = get_object_or_404(User, pk=id)
    return render(request, 'View.html', {'user': one_rec})
    