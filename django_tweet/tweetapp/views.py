from django.shortcuts import render,redirect
from . import models
from django.urls import reverse, reverse_lazy
from . import forms
from tweetapp.forms import AddTweetModelForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.views.generic import CreateView

# Create your views here.
def listtweet(request):
    all_tweets = models.Tweet.objects.all()
    tweet_dict = {"tweets":all_tweets}
    return render(request,'tweetapp/listtweet.html',context=tweet_dict)

@login_required(login_url="/login")
def addtweet(request):
    if request.POST:
        #nickname = request.POST["nickname"]
        message = request.POST["message"]
        models.Tweet.objects.create(username=request.user,message=message)
        return redirect(reverse('tweetapp:listtweet'))
    else:
        return render(request,'tweetapp/addtweet.html')

def addtweet_byform(request):
    if request.POST:
        form = forms.AddTweetForm(request.POST)
        if form.is_valid():
            nickname = form.cleaned_data["nickname_input"]
            message = form.cleaned_data["message_input"]
            models.Tweet.objects.create(nickname=nickname,message=message)
            return redirect(reverse('tweetapp:listtweet'))
        else:
            print("error")
            return render(request,'tweetapp/addtweet_byform.html',context={"form":form})
    else:
        form = forms.AddTweetForm()
        return render(request,'tweetapp/addtweet_byform.html',context={"form":form})

def addtweet_bymodel(request):
    if request.POST:
        form = AddTweetModelForm(request.POST)
        if form.is_valid():
            nickname = form.cleaned_data["nickname"]
            message = form.cleaned_data["message"]
            models.Tweet.objects.create(nickname=nickname,message=message)
            return redirect(reverse('tweetapp:listtweet'))
        else:
            print("error")
            return render(request,'tweetapp/addtweet_bymodelform.html',context={"form":form})
    else:
        form = AddTweetModelForm()
        return render(request,'tweetapp/addtweet_bymodelform.html',context={"form":form})

@login_required        
def deletetweet(request,id):
    tweet= models.Tweet.objects.get(pk=id)
    if request.user == tweet.username:
        models.Tweet.objects.filter(id=id).delete()
        return redirect('tweetapp:listtweet')

class SignUpView(CreateView):
    form_class = UserCreationForm
    success_url = reverse_lazy("login")
    template_name = "registration/signup.html"