from datetime import datetime 

t = datetime(datetime.now().year + 1, 1, 1) - datetime.now()
print(f"До Нового года: {t.days} дней {t.seconds//3600} часов")