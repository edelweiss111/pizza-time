from models.user import User
from models.pizza import Pizza
from models.order_status import OrderStatus


class Order:
    ### Модель сущности заказа ###

    def __init__(self, order_id: int, user: User, pizzas: list[Pizza]):
        # Метод инициализации #
        self.order_id = order_id
        self.user = user
        self.pizzas = pizzas
        self.status = OrderStatus.CREATED

    def calculate_total(self):
        # Метод подсчета общей стоимости заказа #
        return sum(pizza.price for pizza in self.pizzas)

    def change_status(self, new_status: OrderStatus):
        # Метод изменения статуса заказа #
        allowed_transitions = {
            OrderStatus.CREATED: OrderStatus.PREPARING, #Словарь правильной последовательности смены статуса
            OrderStatus.PREPARING: OrderStatus.READY,
            OrderStatus.READY: OrderStatus.COMPLETED
        }

        if allowed_transitions.get(self.status) != new_status:
            raise ValueError("Недопустимый переход статуса заказа")
    
        self.status = new_status

    def __str__(self):
        # Метод вывода в print #
        return f"Заказ №{self.order_id}"
