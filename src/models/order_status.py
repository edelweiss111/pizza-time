from enum import Enum

class OrderStatus(Enum): # Enum для перечисления заранее определенных констант
    CREATED = "Создан"
    PREPARING = "Готовится"
    READY = "Готов"
    COMPLETED = "Завершен"