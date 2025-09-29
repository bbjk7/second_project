let vm = new Vue({
    el: '#app',  // 通过ID选择器找到绑定的HTML内容
    delimiters: ['[[', ']]'],    // 修改Vue读取变量的语法
    data: {     // 数据对象
        // v-model
        username: '',
        password: '',
        password2: '',
        mobile: '',
        allow: '',
        image_code_url:'',
        uuid: '',
        image_code: '',

        // v-show
        error_name: false,
        error_password: false,
        error_password2: false,
        error_mobile: false,
        error_allow: false,
        error_code: false,

        // error_message
        error_name_message: "",
        error_code_message: "",
    },


    //页面加载完成之后会被调用的方法
    mounted() {
        //生成图片验证码
        this.generate_image_code();
    },



    methods: {

        //生成图片验证码
        generate_image_code() {
            //uuid发生变化
            this.uuid = generateUUID();
            this.image_code_url = '/image_codes/'+this.uuid+'/'
        },

        // 检验用户名
        check_username(){

            // 5-20 [a-zA-Z0-9_-]
            let re = /^[a-zA-Z0-9_-]{5,20}$/;
            if (re.test(this.username)){
                // 匹配 不展示错误提示信息
                this.error_name = false;
            }else {
                this.error_name = true;
                this.error_name_message = '请输入5-20个字符的用户名';
            }
            if(this.error_name == false){
                let url = '/users/usernames/'+this.username+'/count';
                axios.get(url,{
                    responseType:'json'
                })
                //请求成功
                    .then(response => {
                        console.log(response.data)
                        if (response.data.count == 1){
                            //用户名已经存在
                            this.error_name_message = '用户名已存在';
                            this.error_name = true;
                        }else{
                            this.error_name = false;
                        }
                    })
                    //请求失败
                    .catch((error=>{
                        console.log(error.response)
                    }))
            }
        },
        // 检查密码
        check_password(){
            let re = /^[a-zA-Z0-9_-]{5,20}$/;
            if (re.test(this.password)){
                this.error_password = false;
            }else{
                this.error_password = true;
            }
        },
        check_password2(){
            if(this.password != this.password2){
                this.error_password2 = true;
            }else{
                this.error_password2 = false;
            }

        },
        check_mobile(){
            let re = /^1[3-9]\d{9}$/;
            if (re.test(this.mobile)){
                this.error_mobile = false;
            }else{
                this.error_mobile_message = '您输入的手机格式不正确';
                this.error_mobile = true;
            }

            if(this.error_mobile == false){
                let url = '/users/mobiles/'+this.mobile+'/count';
                axios.get(url,{
                    responseType:'json'
                })
                //请求成功
                    .then(response => {
                        console.log(response.data)
                        if(response.data.count == 1){
                            this.error_mobile_message = '手机号已存在';
                            this.error_mobile = true;
                        }else{
                            this.error_mobile = false;
                        }
                    })
                //请求失败
                    .catch((error=>{
                        console.log(error.response)
                    }))
            }

        },
        check_allow(){
            if (!this.allow){
                this.error_allow = true;
            }else{
                this.error_allow = false;
            }
        },


        //检查图片验证码
        check_image_code() {
            // alert(this.image_code.length)
            if (this.image_code.length != 4){
                this.error_code = true;
                this.error_code_message = '图片验证码长度为4'
            }else{
                this.error_code = false;
            }

        },



        on_submit(){
            this.check_username();
            this.check_password();
            this.check_password2();
            this.check_mobile();
            this.check_allow();

            if (this.error_name == true || this.error_password == true || this.error_password2 == true ||  this.error_mobile == true || this.error_allow == true){
                // 禁用掉表单的提交事件
                window.event.returnValue = false;
            }

        }
    }
});