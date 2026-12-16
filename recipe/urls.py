from django.urls import path
from . import views

urlpatterns =[
    path("", views.recipes, name="recipes"),
    path('update-recipe/<id>', views.update_recipe, name='update_recipe'),
    path("delete-recipe/<id>", views.delete_recipe, name='delete_recipe')
]