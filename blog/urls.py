from django.urls import path
from blog.views import *

urlpatterns = [
    path("", Home.as_view(), name="home"),
    path("category/<int:pk>/", Category.as_view(), name="category"),
    path("search/", Search.as_view(), name="search"),
    path("articles/<int:pk>/", Detail.as_view(), name="detail"),
    path("comments/<int:pk>/", SaveComment.as_view(), name="comment"),
    path("add/", AddArticle.as_view(), name="add"),
    path("update/<int:pk>/", UpdateArticle.as_view(), name="update"),
    path("delete/<int:pk>/", DeleteArticle.as_view(), name="delete"),
    path("signup/", SignUp.as_view(), name="signup"),
    path("signin/", SignIn.as_view(), name="signin"),
    path("signout/", SignOut.as_view(), name="signout"),
]