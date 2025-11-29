from rest_framework import serializers
from .models import User
from django.contrib.auth import authenticate

class RegisterSerializer(serializers.ModelSerializer):
    # write_only=True nghĩa là trường này chỉ dùng để Gửi lên, không bao giờ được Trả về (để bảo mật)
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        # Khai báo những trường chúng ta muốn Serializer xử lý
        fields = ['username', 'password', 'fullname', 'gender', 'birth_date']

    def create(self, validated_data):
        # Đây là nơi chúng ta can thiệp vào quá trình tạo user
        password = validated_data.pop('password') # Lấy mật khẩu ra riêng
        
        # Tạo user instance nhưng chưa lưu password
        user = User(**validated_data)
        
        # Hàm set_password sẽ tự động băm (hash) mật khẩu thành chuỗi ký tự loằng ngoằng
        user.set_password(password) 
        
        user.save()
        return user
    
class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()

    def validate(self, data):
        # Hàm authenticate sẽ thực hiện quy trình Hashing và So sánh như bạn vừa nói
        user = authenticate(username=data['username'], password=data['password'])
        
        if user and user.is_active:
            return user
        
        # Nếu sai pass hoặc user không tồn tại
        raise serializers.ValidationError("Tài khoản hoặc mật khẩu không đúng!")