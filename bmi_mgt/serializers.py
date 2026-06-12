"""REST API 使用的序列化與驗證邏輯。"""
from rest_framework import serializers
from .models import BMIRecord

class BMIRecordSerializer(serializers.ModelSerializer):
    """用於 BMIRecord 模型的序列化器，完整處理輸入驗證與輸出 JSON"""

    class Meta:
        model = BMIRecord
        fields = ['id', 'measured_at', 'height_cm', 'weight_kg', 'bmi_value']
        read_only_fields = ['id', 'measured_at', 'bmi_value'] # 這些由系統自動產生，不可被前端修改

    def validate(self, data):
        """身高與體重的數值合理性驗證"""
        h = data.get('height_cm')
        w = data.get('weight_kg')

        if h <= 0 or w <= 0:
            raise serializers.ValidationError('身高與體重必須大於 0')
        if h < 50 or h > 300:
            raise serializers.ValidationError('身高數值不合理（請輸入 50–300 公分）')
        if w < 2 or w > 500:
            raise serializers.ValidationError('體重數值不合理（請輸入 2–500 公斤）')

        return data