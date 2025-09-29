from django import forms

class RegisterForm(forms.Form):
    username = forms.CharField(label="用户名", max_length=20, min_length=5 , required=True,error_messages={"max_length":"用户名长度不能超过20个字符", "min_length":"用户名长度不能小于5个字符"})
    password = forms.CharField(label="密码",max_length=20, min_length=5, required=True,error_messages={"max_length":"密码长度不能超过20个字符", "min_length":"密码长度不能小于5个字符"})
    password2 = forms.CharField(label="确认密码",max_length=20, min_length=5, required=True,error_messages={"max_length":"密码长度不能超过20个字符", "min_length":"密码长度不能小于5个字符"})
    mobile = forms.CharField(label="手机号",max_length=11, min_length=11, required=True)
    # sms_code = forms.CharField(label="短信验证码",max_length=6, min_length=6, required=True)

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        password2 = cleaned_data.get("password2")

        if password != password2:
            raise forms.ValidationError("两次密码不一致")
        return cleaned_data