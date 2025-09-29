from django.http import HttpResponseRedirect
from django.shortcuts import render, redirect, reverse
from django.views import View

from app.users.forms import RegisterForm
from app.users.models import User
from django import http
from django.contrib.auth import login


# Create your views here.

class RegisterView(View):
    def get(self, request):
        "提供用户注册页面"
        return render(request, 'register.html')

    def post(self, request):
        "进行用户注册"
        register_form = RegisterForm(request.POST)
        if register_form.is_valid():
            username = register_form.cleaned_data.get('username')
            password = register_form.cleaned_data.get('password')
            mobile = register_form.cleaned_data.get('mobile')

            # 保存到数据库中
            try:
                user = User.objects.create_user(username=username, password=password, mobile=mobile)
            except Exception as e:
                print(e)
                return render(request, 'register.html', {'register_errmsg': '注册失败'})

            # 状态保持
            login(request, user)

            # 响应结果
            # return http.HttpResponse('注册成功，重定向到首页')
            # 注册成功，重定向到首页
            return redirect(reverse('contents:index'))
        else:
            print(register_form.errors.get_json_data())
            context = {
                'forms_errors': register_form.errors
            }
            return render(request, 'register.html', context=context)


class UsernameCountView(View):
    """判断用户名是否重复注册"""

    def get(self,request,username):
        """
        :param request:用户名
        :return:返回用户名是否重复 JSON
        """

        count = User.objects.filter(username=username).count()
        return http.JsonResponse({'code':200,'errmsg':'OK','count':count})


class MobileCountView(View):
    """判断手机号是否重复注册"""

    def get(self,request,mobile):
        """
        :param request:手机号
        :return:返回手机号是否重复 JSON
        """

        count = User.objects.filter(mobile=mobile).count()
        return http.JsonResponse({'code':200,'errmsg':'OK','count':count})

