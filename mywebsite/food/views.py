from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Item
import datetime
from .forms import ItemForm
from django.contrib.auth.forms import UserCreationForm
# Create your views here.
# views это обычные функции которые возвращают httpResponse(текстовую разметку)


def index(request):
    item_list = Item.objects.all().order_by('-item_date')
    item_gt150 = [item for item in item_list if item.item_price > 150]
    
    item_groups = {
        'lt50': [],
        'mid': [],
        'gt100': []
    }

    for item in item_list:
        if item.item_price < 50:
            item_groups['lt50'].append(item.item_title)
        elif 50 <= item.item_price <= 100:
            item_groups['mid'].append(item.item_title)
        else:
            item_groups['gt100'].append(item.item_title)
    # return HttpResponse(item_list)
    # context - отправляемые данные внутри html
    count = 0
    c = 0
    summ = 0

    for item in item_list:
        summ += item.item_price

        c += 1

        if item.item_halal:
            count += 1
        if item.item_price > 100:
            item.is_disc = True
            item.item_price = item.item_price * 0.9


    context = {
        'item_list': item_list,
        'item_count': len(item_list),
        'hal_count': count,
        'avg': round(summ / c, 2),
        'item_gt150': item_gt150,
        'item_group': item_groups
    }
    return render(request, 'food/index.html', context=context)


def index2(request):
    return HttpResponse("100$")


def food_cats(req):
    return HttpResponse("fruits, vegetables, grains, protein foods, dairy")


def time_info(req):
    now = datetime.datetime.now()
    nearest_new_year = datetime.datetime(now.year + 1, 1, 1)
    week_day = nearest_new_year.weekday()
    time_left = nearest_new_year - now
    days = time_left.days
    hours = time_left.seconds // 3600
    minutes = (time_left.seconds % 3600) // 60
    seconds = time_left.seconds % 60

    return HttpResponse(f"""|Now : {now.strftime("%Y-%m-%d  %H:%M")}|  \n 
|Nearest_New_Year : {nearest_new_year}| \n
|Time left : {days} Days {hours} Hours {minutes} Minutes {seconds} Seconds| \n
|Week_day : {"Monday" if week_day == 0 else "Tuesday "if week_day == 1 else "Wednesday" if week_day == 2 else "Thursday" if week_day == 3 else "Friday" if week_day == 4 else "Saturday" if week_day == 5 else "Sunday"}|

""")


def expensive(req):
    exp_list = Item.objects.all()
    context = {
        'exp_list': exp_list
    }

    return render(req, "food/expensive.html", context=context)


def detail(req, item_id):
    item = Item.objects.get(pk=item_id)
    context = {
        'item': item
    }
    # resp = f'this is what you write {item_id}'
    return render(req, 'food/detail.html', context)


def add(req):
    form = ItemForm(req.POST or None)
    context = {
        'form': form
    }

    if form.is_valid():
        form.save()
        return redirect('food:home_page')
    return render(req, 'food/form.html', context)


def edit(req, item_id):
    item = Item.objects.get(pk=item_id)
    form = ItemForm(req.POST or None, instance=item)
    if form.is_valid():
        form.save()
        return redirect('food:detail', item_id)

    return render(req, 'food/form.html', {'form': form, 'item': item})


def delete(req, item_id):
    item = Item.objects.get(pk=item_id)
    if req.method == 'POST':
        item.delete()
        return redirect('food:home_page')
    return render(req, 'food/delete.html', {'item': item})

def halal(req):
    hitem_list = [item for item in Item.objects.all() if item.item_halal]
    # hitem_list = Item.objects.filter(item_halal= True)
    context = {
        'hitem_list': hitem_list
    }
    return render(req, 'food/halal_menu.html', context=context)

def signup(req):
    if req.method == 'POST':
        form = UserCreationForm(req.POST)
        if form.is_valid():
            form.save()
            return redirect('food:login')
    return render(req, 'food/signup.html', {'form': UserCreationForm()})
