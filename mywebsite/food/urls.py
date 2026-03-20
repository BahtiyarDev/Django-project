from django.urls import include, path
from . import views 
# обычный импорт это наши встроенные пакеты, а когда импортируем наши пакеты мы ставим точку перед ними

app_name = 'food'
# app_name - используется во избежание конфликтов медлу названиями маршрутов

urlpatterns = [
    path("", views.index, name="home_page"),
    path('<int:item_id>/', views.detail, name="detail"),
    path('Price', views.index2),
    path('Categories', views.food_cats),
    path('time_info', views.time_info),
    path('expensive',views.expensive ),
    path('adding', views.add, name='add'),
    path('edit/<int:item_id>', views.edit, name='edit'),
    path('delete/<int:item_id>', views.delete, name='delete'),
    path('halal_menu', views.halal, name='halal_menu'),
    path('signup', views.signup, name='signup'),
    path('accounts/', include('django.contrib.auth.urls'), name='login'),
]
