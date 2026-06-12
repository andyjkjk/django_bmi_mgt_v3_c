"""與 BMI 紀錄相關的資料模型。"""
from django.db import models
from decimal import Decimal, ROUND_HALF_UP

class BMIRecord(models.Model):
    """儲存單次 BMI 量測結果的資料表。"""
    measured_at = models.DateTimeField(auto_now_add=True, verbose_name="量測時間")
    height_cm = models.DecimalField(max_digits=5, decimal_places=2, verbose_name="身高(cm)")
    weight_kg = models.DecimalField(max_digits=5, decimal_places=2, verbose_name="體重(kg)")
    bmi_value = models.DecimalField(max_digits=5, decimal_places=2, verbose_name="BMI值", blank=True, null=True)

    class Meta:
        ordering = ['-measured_at']

    def save(self, *args, **kwargs):
        """自動計算並精準四捨五入 BMI 值"""
        if self.height_cm and self.weight_kg:
            height_m = self.height_cm / Decimal('100')
            # BMI = 體重(kg) / 身高^2(m^2)
            calculated_bmi = self.weight_kg / (height_m * height_m)
            self.bmi_value = calculated_bmi.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return f'{self.measured_at:%Y-%m-%d %H:%M} | H:{self.height_cm} W:{self.weight_kg} BMI:{self.bmi_value}'