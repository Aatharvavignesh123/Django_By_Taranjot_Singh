from django.shortcuts import render
from django.http import HttpResponse,HttpResponseNotFound,HttpResponseRedirect,Http404
# Create your views here.
from django.urls import reverse 
from .models import Post,Tag
from django.shortcuts import get_object_or_404
from django.core.paginator import Paginator 
from .forms import CommentForm
from django.db.models import Q
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
# posts=[
#     {
#       "id":1,
#       "title":'let\'s explore python',
#       "content": 'Python is Interperted, High level,general purpose programming language',
        
#     },
#     {
#             "id":2,
#             "title":'let\'s explore Javascript',
#             "content": 'Javascript is Interperted as web development, High level,general purpose programming language',
              
#     },
#     {
#                 "id":3,
#                 "title":'Django is best web framework',
#                 "content": 'Django is used by almost all big tech companies such as facebook, google, youtube, spotify, instagram',
#     },
# ]


# def helloWorld(request):
def home(request):
    if not request.user.is_authenticated:
       return HttpResponseRedirect("/accounts/login")  
    else:
        all_posts = Post.objects.all().order_by('-id')
        paginator = Paginator(all_posts,4,allow_empty_first_page=True)
        # paginator = Paginator(all_posts,4,orphans=2,allow_empty_first_page=True)
        page_number = request.GET.get('p',1)
        page_obj = paginator.get_page(page_number)
        return render(request,"posts/index.html",{"posts":page_obj,'total':all_posts.count()})
    # html = ""
    # for post in posts:
    #     html += f'''
    #     <div>
    #      <a href="/post/{post['id']}/">
    #       <h1>{post['id']} - {post['title']} </h1></a>
    #       <p>{post['content']}</p>
    #     </div>   
        
    #     '''
    # name = "vignesh"    
    # return HttpResponse("<h1>Hello World !<h1>")
    # return HttpResponse(html)
    # return render(request,"posts/home.html",{"name":"vignesh"})
    # return render(request,"posts/home.html",{"name":name,'list':['carrot']})
    # return render(request,"posts/index.html",{"posts":posts,'username':'vignesh'})
    
class HomeView(ListView): 
     model = Post
     template_name = "posts/index.html"
     ordering=['-id']
     context_object_name='posts'
     paginate_by = 4
     
     
def post(request,id):
    # posts = Post.objects.get(id=id)
    post = get_object_or_404(Post,id=id)
    if request.method=="POST":
        form = CommentForm(request.POST)
        if form.is_valid():
           comment= form.save(commit=False)
           comment.post=post
           comment.user = request.user  
           comment.save()
           posturl=reverse('post',args=[id])
           return HttpResponseRedirect(posturl)
    
    
     
    # is_valid = False
    # for post in posts:
    #     if post['id'] == id:
    #         post_dict = post
    #         is_valid=True
    #         break
    if post:
    # if is_valid:
        # html = f"""
        #     <h1>{post_dict['title']} </h1>
        #     <p>{post_dict['content']} </p>
        # """

        # print(type(id))
        # return HttpResponse(id)
        # return HttpResponse(html)
        form = CommentForm()
        return render(request,"posts/post.html",{"post_dict":post,"form":form,"comments":post.comment_set.all()})
    else :
        # return HttpResponseNotFound("Post Not Available 👨‍🦰")
        raise Http404()
class PostView(DetailView):
    model = Post
    template_name = "posts/post.html"
    context_object_name = 'post_dict'
    
    def get_context_data(self, **kwargs):
        context= super().get_context_data(**kwargs)
        context['form'] = CommentForm()
        print(self.object)
        context['comments'] = self.object.comment_set.all()
        return context 
    
    def post(self,request,pk):
        self.object = self.get_object()
        form = CommentForm(request.POST)
        if form.is_valid():
            comment= form.save(commit=False)
            comment.post=self.object
            comment.user = request.user  
            comment.save()
            posturl=reverse('post',args=[self.object.id])
            return HttpResponseRedirect(posturl)
        
    
# def google(request,id):
#     url = reverse("post",args=[id]) 
#     # return HttpResponseRedirect(f"/post/{id}/")
#     return HttpResponseRedirect(url)

def global1(request):
    return render(request,"global.html")

def Tags(request,id):
    tag = Tag.objects.get(id=id) 
    return render(request,"posts/tags.html",{'tags':tag.post_set.all()})

def search(request):
    query = request.GET.get('query',None)
    page_number = request.GET.get('p',1)
    posts = Post.objects.filter(Q(post_title__icontains=query) | Q(post_content__icontains=query)).order_by('-id')
    paginator = Paginator(posts,4)
    page_obj =  paginator.get_page(page_number)    
    print(posts)
    return render(request,"posts/search.html",{'posts':page_obj,'query':query,'total':posts.count()})


class SearchView(ListView):
    model = Post 
    template_name = 'posts/search.html'
    context_object_name = "posts"
    
    def get_queryset(self):
        query = self.request.GET.get('query',None)
        if query is not None :
            post_query = Post.objects.filter(Q(post_title__icontains=query) | Q(post_content__icontains=query)).order_by('-id')
            return post_query     
        else:
            return Post.objects.none()
                     