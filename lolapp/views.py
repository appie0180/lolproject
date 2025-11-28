from django.shortcuts import render

from django.views.generic import ListView,DetailView

from .models import lolPost

from django.core.paginator import Paginator

from django.views.generic.edit import FormView

from django.shortcuts import render, redirect
from django.db import models
from django.contrib.auth.models import User

from .models import Message
from .forms import MessageForm

from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin

# django.urlsからreverse_lazyをインポート
# リダイレクト先のURLを設定するため
from django.urls import reverse_lazy

# formsモジュールからContactFormをインポート
# forms.pyからContactFormクラスをインポート

from .forms import ContactForm

# django.contribからmesseagesをインポート
from django.contrib import messages

# django.core.mailモジュールからEmailMessageをインポート
from django.core.mail import EmailMessage



class IndexView(ListView):
    model = lolPost
    template_name = 'index.html'  # 使用するテンプレート
    context_object_name = 'object_list'  # テンプレートで使う変数名（任意）
   


class BlogDetail(DetailView):
    #template_nameには、表示するhtmlファイルの情報が入っています。
    template_name = 'post.html'
    #クラス変数modelにモデルLOLpostを設定
    model = lolPost   

class ChampionView(ListView):
    #使いたいテンプレートファイルを書く
    template_name = 'Champion.html'

    #models.pyに書かれているクラス
    model = lolPost

    #テンプレートのfor文で使う名前
    context_object_name = 'Champion_records'

    #filter = 絞り込み
    #-がついたら降順、-がなかったら昇順
    #scienceというカテゴリの投稿を投稿日時を基準に降順で並び替える
    queryset = lolPost.objects.filter(category='Champion').order_by('-posted_at')

    #1ページに表示する投稿の数
    paginate_by = 20  



class ContactView(LoginRequiredMixin,FormView):
    # 使用するテンプレート
    template_name ='contact.html'

    # 使用するフォームクラス（forms.pyのContactForm）
    form_class = ContactForm

    # フォーム送信が成功した後のリダイレクト(reverse_lazy)先
    success_url = reverse_lazy('lolapp:contact')

    # フォームから送信が行われたときに実行する関数
    def form_valid(self, form):
        # 1.データの取得
        # フォームに入力されたデータをフィールド名を指定して取得
        # cleaned_data 正しく処理・整えられたデータ
        # clean が日本語できれいにするという意味
        name = form.cleaned_data['name']
        email = form.cleaned_data['email']
        title = form.cleaned_data['title']
        message = form.cleaned_data['message']

        #2.メール送信するための準備
        # メールのタイトル
        subject = 'お問い合わせ: {}'.format(title)

        # メールの本文
        message = '送信者名：{0}\nメールアドレス：{1}\n タイトル：{2}\n メッセージ：{3}'.format(name, email, title, message)
        
        # 送信元のメールアドレス
        from_email = 'utm2577228@stu.o-hara.ac.jp'
        
        # 送信先のメールアドレス(Gmail)
        to_list = [email]

        # 送信するメールの作成
        message = EmailMessage(subject=subject,
                                body=message,
                                from_email=from_email,
                                to=to_list,
                                )
        
        # メールサーバーからメールの送信
        message.send()

      # 送信完了後に表示するメッセージ
        messages.success(
            self.request, 'あなたのメッセージはネクサスに届きました！')
            
        return super().form_valid(form)


class GameView(ListView):
    model = lolPost
    template_name = 'game.html'  # 使用するテンプレート
    context_object_name = 'object_list'  # テンプレートで使う変数名（任意）
    #テンプレートのfor文で使う名前
    context_object_name = 'game_records'  



class TekiseiView(LoginRequiredMixin,ListView):
    model = lolPost
    template_name = 'tekisei.html'  # 使用するテンプレート
    context_object_name = 'object_list'  # テンプレートで使う変数名（任意）
    #テンプレートのfor文で使う名前
    context_object_name = 'tekisei_records'   


class MessageBoardView(ListView):
    template_name = "message_board.html"

    def get(self, request):
        messages = Message.objects.order_by("-created_at")
        form = MessageForm()
        return render(request, self.template_name, {"form": form, "messages": messages})

    def post(self, request):
        messages = Message.objects.order_by("-created_at")
        form = MessageForm(request.POST)
        if form.is_valid():
            msg = form.save(commit=False)
            if request.user.is_authenticated:
                msg.author = request.user
            else:
                msg.author = None   # 匿名投稿
            msg.save()
            return redirect("lolapp:board")  # urls.py の name と一致させる
        return render(request, self.template_name, {"form": form, "messages": messages})
    


class BoardView(LoginRequiredMixin, TemplateView):
    template_name = 'lolapp/board.html'



from django.contrib.auth.mixins import LoginRequiredMixin

class SelectView(LoginRequiredMixin, TemplateView):
    template_name = "select.html"
    login_url = '/login/'          # 未ログイン時のリダイレクト先
    redirect_field_name = 'index.html'   # ログイン後に戻るためのパラメータ

    





   










