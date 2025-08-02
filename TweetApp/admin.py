from django.contrib import admin
from TweetApp.models import Tweet


class TweetAdmin(admin.ModelAdmin):
    fieldsets=[
        ('Message Group',{"fields":['message']}),
        ('Name Group',{"fields":['nickname']})

    ]
    
    #fields=['message','nickname']


admin.site.register(Tweet,TweetAdmin)
