from django.urls import path
from .views import RegisterView, LoginView # Import 2 cái View bạn vừa viết

urlpatterns = [
    # Cấu trúc: path('đường-dẫn-muốn-đặt/', TênView.as_view(), name='tên-gợi-nhớ'),
    
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
]