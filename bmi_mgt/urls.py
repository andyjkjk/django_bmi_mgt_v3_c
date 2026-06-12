"""bmi_mgt 應用的 URL 設定。"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

app_name = 'bmi_mgt'

# 建立 DRF 路由器並註冊 API 端點
router = DefaultRouter()
router.register(r'records', views.BMIRecordViewSet, basename='api_records')

urlpatterns = [
    # RESTful API 自動生成路徑：將包含 /api/records/
    path('api/', include(router.urls)),

    # 傳統 Web 頁面路徑
    path('', views.home, name='home'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('calc/', views.calc_bmi_page, name='calc'),
    path('manage/', views.manage_records, name='manage'),
    path('query/', views.query_records, name='query'),
    path('query/export-csv/', views.export_records_csv, name='export_csv'),
    path('delete-range/', views.delete_records_in_range, name='delete_range'),
    path('records/<int:pk>/edit/', views.edit_record, name='edit'),
    path('records/<int:pk>/delete/', views.delete_record, name='delete'),
]