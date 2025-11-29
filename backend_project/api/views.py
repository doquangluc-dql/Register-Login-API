from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import RegisterSerializer, LoginSerializer

# 1. View Đăng Ký
class RegisterView(APIView):
    def post(self, request):
        # Bước 1: Nhận dữ liệu và đưa qua Serializer
        serializer = RegisterSerializer(data=request.data)
        
        # Bước 2: Kiểm tra hợp lệ
        if serializer.is_valid():
            # Bước 3 (Nếu đúng): Lưu user mới vào DB
            serializer.save()
            return Response({"message": "Đăng ký thành công!"}, status=status.HTTP_201_CREATED)
        
        # Bước 3 (Nếu sai): Trả về lỗi
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# 2. View Đăng Nhập
class LoginView(APIView):
    def post(self, request):
        # Bước 1: Nhận dữ liệu
        serializer = LoginSerializer(data=request.data)
        
        # Bước 2: Kiểm tra hợp lệ 
        # (Lưu ý: Tại đây hàm validate() bên file serializers.py sẽ được gọi để check pass)
        if serializer.is_valid():
            # Bước 3 (Nếu đúng): Trả về thông báo OK
            return Response({"message": "Đăng nhập thành công!"}, status=status.HTTP_200_OK)
            
        # Bước 3 (Nếu sai): Trả về lỗi
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)