from django.contrib.auth import login, logout
from django.contrib.auth.views import LoginView, LogoutView
from django.db.models import Q
from django.shortcuts import render, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse, reverse_lazy
from blog.forms import SignUpForm, SignInForm, CommentForm, ArticleForm
from blog.models import Article, Comment

class Home(ListView):
    model = Article
    context_object_name = "articles"
    template_name = "blog/index.html"

class Category(Home):
    def get_queryset(self):
        return Article.objects.filter(category_id=self.kwargs['pk'])

class Search(Home):
    def get_queryset(self):
        word = self.request.GET.get('q')
        return Article.objects.filter(Q(title__icontains=word))

class Detail(DetailView):
    model = Article
    context_object_name = "article"
    template_name = "blog/detail.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data()
        article = Article.objects.get(pk=self.kwargs['pk'])
        comments = Comment.objects.filter(article=article).order_by('-created_at')
        context["comment_form"] = CommentForm
        context["comments"] = comments
        return context

class SaveComment(CreateView):
    model = Comment
    form_class = CommentForm
    template_name = "blog/detail.html"

    def form_valid(self, form):
        form.instance.user = self.request.user
        form.instance.article = Article.objects.get(pk=self.kwargs['pk'])
        return super().form_valid(form)

    def get_success_url(self):
        return reverse("detail", kwargs={"pk":self.kwargs['pk']})

class AddArticle(CreateView):
    model = Article
    form_class = ArticleForm
    template_name = "blog/article.html"

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse("home")

class UpdateArticle(UpdateView):
    model = Article
    form_class = ArticleForm
    template_name = "blog/article.html"

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse("detail",kwargs={"pk":self.kwargs['pk']})

class DeleteArticle(DeleteView):
    model = Article
    context_object_name = "article"
    success_url = reverse_lazy("home")

class SignUp(CreateView):
    template_name = "blog/signup.html"
    form_class = SignUpForm
    success_url = reverse_lazy("signin")

    def form_valid(self, form):
        user = form.save()
        return super().form_valid(form)

class SignIn(LoginView):
    template_name = "blog/signin.html"
    authentication_form = SignInForm

    def get_success_url(self):
        return reverse_lazy("home")

class SignOut(LogoutView):
    next_page = reverse_lazy("signin")
