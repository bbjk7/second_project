from django.shortcuts import render
from django.views import View
# Create your views here.
from .libs.captcha.captcha import captcha
from django.http import HttpResponse
from django_redis import get_redis_connection


class ImageCodeView(View):
    """图片验证码"""
    def get(self, request,uuid):
        """
        :param uuid:通用唯一识别符，用于标识唯一图片验证码属于哪个用户
        :return:返回image/jpg
        """

        #图片验证码
        text,image = captcha.generate_captcha()
        # print(text,image)
        # return HttpResponse("OK")

        #保存图片验证码，保存到redis里
        redis_conn = get_redis_connection('verify_code')
        #name,time ,value
        redis_conn.setex('img_%s' % uuid,300,text)

        #响应图片验证码
        return HttpResponse(image,content_type="image/png")



