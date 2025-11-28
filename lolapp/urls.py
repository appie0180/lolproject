from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from . import views
from .views import MessageBoardView 
from django.contrib.auth import views as auth_views
from .views import SelectView


app_name = 'lolapp'



urlpatterns = [
    path('', views.IndexView.as_view(), name='index'),

    path(
        #マッチングさせるURL
        #blog-detail/レコードのID(主キー)
        'blog-detail/<int:pk>/',

        views.BlogDetail.as_view(),
        name='blog_detail'
        ),

    path(
        'Champion-list/',
        views.ChampionView.as_view(),
        name='Champion'
    ),
        path(
        #マッチングさせるURL
        'contact/',

        #views.pyの中の使うクラス名
        views.ContactView.as_view(),

        name='contact'
    ),
        path(
        #マッチングさせるURL
        'game/',

        #views.pyの中の使うクラス名
        views.GameView.as_view(),

        name='game'
    ),

        path(
        #マッチングさせるURL
        'tekisei/',

        #views.pyの中の使うクラス名
        views.TekiseiView.as_view(),

        name='tekisei'
    ),
     path("board/",
           
           views.MessageBoardView.as_view(),
           
           name="board"
           
    
    ),

    path('login/',
        auth_views.LoginView.as_view(template_name='login.html'),
         name='login'),

path('logout/',
     auth_views.LogoutView.as_view(template_name='logout.html'),
     name='logout'),

   

    path('select/',
        SelectView.as_view(),
        name='select'),     


]    

# ここで static() を追加
if settings.DEBUG:

    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
