from django.shortcuts import render,redirect
from . import models
from django.urls import reverse,reverse_lazy
from TweetApp.forms import AddTweetForm,AddTweetModelForm
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.views.generic import CreateView

def listtweet(request):
    allTweets=models.Tweet.objects.all()
    tweetDict={"tweets":allTweets}
    return render(request,'TweetApp/listtweet.html',context=tweetDict)


@login_required(login_url="/login")
def addtweet(request):
    if request.POST:
        message=request.POST["message"]
        models.Tweet.objects.create(username=request.user,message=message)
        return redirect(reverse('TweetApp:listtweet'))
    else:
        return render(request,'TweetApp/addtweet.html')
    


def addtweetbyform(request):
    if request.method=="POST":
        form=AddTweetForm(request.POST)
        if form.is_valid():
            nickname=form.cleaned_data["nickname_input"]
            message=form.cleaned_data["message_input"]
            models.Tweet.objects.create(nickname=nickname,message=message)
            return redirect(reverse('TweetApp:listtweet'))
        else:
            return render(request,'TweetApp/addtweetbyform.html',context={"form":form})
    else:
        form=AddTweetForm()
        return render(request,'TweetApp/addtweetbyform.html',context={"form":form})

def addtweetbymodelform(request):
    if request.method=="POST":
        form=AddTweetModelForm(request.POST)
        if form.is_valid():
            nickname=form.cleaned_data["nickname"]
            message=form.cleaned_data["message"]
            models.Tweet.objects.create(nickname=nickname,message=message)
            return redirect(reverse('TweetApp:listtweet'))
        else:
            return render(request,'TweetApp/addtweetbymodelform.html',context={"form":form})
    else:
        form=AddTweetModelForm()
        return render(request,'TweetApp/addtweetbymodelform.html',context={"form":form})

        


def logout_view(request):
    logout(request)
    return redirect('/')


class SignUpView(CreateView):
    form_class=UserCreationForm
    success_url= reverse_lazy("login")
    template_name="registration/signup.html"

@login_required() # type: ignore
def deletetweet(request,id):
    tweet=models.Tweet.objects.get(pk=id)
    if tweet.username==request.user:
        models.Tweet.objects.filter(id=id).delete()
        return redirect('TweetApp:listtweet')
