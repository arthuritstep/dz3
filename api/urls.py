from django.urls import path
from . import views

urlpatterns = [
    path(
        "reserve/<int:product_id>/<int:quantity>/",
        views.reserve_product,
        name="reserve_product"
    ),
]