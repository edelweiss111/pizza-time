from models.order import Order
from models.order_status import OrderStatus


class Notification:
    ### Модель сущности уведомления ###

    @staticmethod
    def notify_ready(order: Order):
        # Метод сообщения клиенту #
        print(f'{order} готов! {order.user}, можете забрать свою пиццу.\n')

    @staticmethod
    def show_board(orders: list[Order]):
        # Метод вывода на табло заказов #
        print('=== ТАБЛО ГОТОВЫХ ЗАКАЗОВ ===')

        for order in orders:
            if order.status ==  OrderStatus.READY:
                print(f'{order} - {order.user}')
        