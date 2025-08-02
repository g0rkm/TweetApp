from django.urls import path
from . import views

app_name='TweetApp'

urlpatterns = [
    path('addtweet/',views.addtweet,name='addtweet'),
    path('',views.listtweet,name='listtweet'),
    path('addtweetbyform/',views.addtweetbyform,name="addtweetbyform"),
    path('addtweetbymodelform/',views.addtweetbymodelform,name="addtweetbymodelform"),
    path('logout/',views.logout_view,name="logout"),
    path('signup/',views.SignUpView.as_view(),name="signup"),
    path('deletetweet/<int:id>',views.deletetweet,name="deletetweet") # type: ignore
]
