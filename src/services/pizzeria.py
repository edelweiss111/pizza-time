from models.pizza import Pizza
from models.order import Order
from models.user import User
from models.order_status import OrderStatus
from services.notification import Notification


class Pizzeria:
    ### Модель сущности пиццерии ###

    def __init__(self, name: str):
        # Метод инициализации #
        self.name = name
        self.menu: list[Pizza] = []
        self.orders: list[Order] = []
        self.next_order_id = 1

    def add_pizza(self, pizzas: list[Pizza]):
        # Метод добавления пиццы в меню #
        self.menu.extend(pizzas)

    def create_order(self, user: User, pizzas: list[Pizza]):
        # Метод создания заказа #
        if not pizzas:
            raise ValueError("Нельзя создать пустой заказ")
        
        for pizza in pizzas:
            if pizza not in self.menu:
                raise ValueError(f"{pizza} отсутствует в меню")
            
        new_order = Order(self.next_order_id, user, pizzas)
        self.orders.append(new_order)
        self.next_order_id += 1
        return new_order

    def prepare_order(self, order: Order):
        # Изменение статуса на 'Готовится' #
        if order.status == OrderStatus.CREATED:
            order.change_status(OrderStatus.PREPARING)

    def finish_preparation(self, order: Order):
        # Изменение статуса на 'Готов' #
        if order.status == OrderStatus.PREPARING:
            order.change_status(OrderStatus.READY)
            Notification.notify_ready(order)

    def complete_order(self, order: Order):
        # Изменение статуса на 'Завершен' #
        if order.status == OrderStatus.READY:
            order.change_status(OrderStatus.COMPLETED)

    def show_menu(self):
        # Вывод меню на экран #
        print(f"=== МЕНЮ {self.name} ===")
        for index, pizza in enumerate(self.menu, start=1):
            print(f"{index}. {pizza}")
    
    