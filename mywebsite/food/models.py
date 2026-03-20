from django.db import models


class Item(models.Model):
    # создаем обычные переменные которые по итогу становятся полями этой таблицы
    item_title = models.CharField(max_length=200)
    item_dscr = models.CharField(max_length=1000)
    item_price = models.IntegerField()
    item_halal = models.BooleanField(default=True)
    item_img = models.CharField(max_length=500, default="https://cdn.dribbble.com/userupload/22570644/file/original-043e84dc63f12847d3f891fd56937ab6.jpg?resize=800x600")
    item_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.item_title

# Create your models here.
