from django.db import models



# Create your models here.



class lolPost(models.Model):
    CATEGORY = (
        ('game', 'ゲーム性'),
        ('Champion', 'キャラクタ一覧'),
        ('Recommended', 'おすすめ')
    )

    title = models.CharField(verbose_name='タイトル', max_length=200)
    content = models.TextField(verbose_name='本文')
    posted_at = models.DateTimeField(verbose_name='投稿日時', auto_now_add=True)
    category = models.CharField(verbose_name='カテゴリ', max_length=50, choices=CATEGORY)
    image = models.ImageField(upload_to='post_images/', null=True, blank=True)

    def __str__(self):
        return self.title
    

from django.db import models
from django.contrib.auth.models import User

class Message(models.Model):
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name="投稿者",
        null=True, blank=True   #匿名を許可
    )
    text = models.CharField("ひとこと", max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.text[:20]




    






