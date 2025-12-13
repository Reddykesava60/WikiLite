from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("search/", views.search, name="search"),
    path("newwiki/" , views.newwiki , name = "newwiki"),
    path("randompage/" , views.randompage , name = "randompage"),

    path("editwiki/<str:title>",views.edit_save_wiki,name="edit_save_wiki"), 
    path("<str:title>", views.entry_page, name="entry_page") 
]