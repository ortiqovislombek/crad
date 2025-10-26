from django.shortcuts import render
from django.urls import reverse_lazy
from django. views.generic import ListView,DetailView,CreateView
from django.views.generic.edit import UpdateView,DeleteView

from .models import Post

class PostView(ListView) :
    model = Post
    template_name = "blog/index.html"
    context_object_name = "posts"
    paginate_by = 5
    ordering="-create_at"



class SinglePost(DetailView):
    model=Post
    template_name="blog/detail.html"
    context_object_name="post"


class SingleEditPost(UpdateView) :
    model = Post
    fields = ['title', 'desc',"image"]
    template_name = 'blog/edit.html'
    context_object_name = 'post'
    success_url=reverse_lazy("posts")

class SingleDeletePost(DeleteView) :
    model = Post
    template_name = 'blog/delete.html'
    context_object_name = 'post'
    success_url=reverse_lazy("posts")

class CreatePostView(CreateView):
    model = Post
    fields = ['title', 'desc', 'image']
    template_name = 'blog/create.html'
    success_url = reverse_lazy('posts')

    