from django.contrib import admin
from . import models

# admin screen customazation
class TweetAdmin(admin.ModelAdmin):
    #fields = ['nickname','message'] # admin ekranında göstermek istediğimiz field'lar
    fieldsets =[
        ('Message Group',{"fields":["message"]}),
        ('Nickname Group',{"fields":["nickname"]})
    ]

# Register your models here.
admin.site.register(models.Tweet,TweetAdmin)