from django.db import models

class Furniture(models.Model):
    title = models.CharField(max_length=100, verbose_name="Название")
    description = models.TextField(verbose_name="Описание")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")
    image_url = models.URLField(blank=True, verbose_name="Ссылка на картинку")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Мебель"
        verbose_name_plural = "Мебель"

# --- НОВАЯ МОДЕЛЬ ЗАКАЗА ---
class Order(models.Model):
    name = models.CharField(max_length=100, verbose_name="Имя покупателя")
    phone = models.CharField(max_length=20, verbose_name="Телефон")
    address = models.TextField(verbose_name="Адрес доставки")
    total_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Сумма заказа")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата заказа")

    def __str__(self):
        return f"Заказ №{self.id} от {self.name}"

    class Meta:
        verbose_name = "Заказ"
        verbose_name_plural = "Заказы"