from models.user import User
from models.pizza import Pizza
from services.pizzeria import Pizzeria
from services.notification import Notification
import time


pizzeria = Pizzeria("Pizza Time") # Создаем пиццерию

margarita = Pizza("Маргарита", 450, ["Сыр", "Томатный соус"])   # Создаем пиццу 
pepperoni = Pizza("Пепперони", 550, ["Сыр", "Пепперони"])

pizzeria.add_pizza([margarita, pepperoni]) # Добавляем пиццу в меню

customer = User(input("Введите ваше имя \n"))  # Создаем клиента

pizzeria.show_menu() # Выводим меню на табло

menu = pizzeria.menu # Создаем список пицц в меню

order_pizzas = [] # Список для пицц в заказе

# Интерфейс для пользователя
while True:
    change = input("Введите номер пиццы для добавления в заказ, для завершения введите 0 \n")

    if not change.isdigit():
        print("Введите число!")
        continue

    change = int(change)

    if change == 0:
        break

    if 1 <= change <= len(menu):
        order_pizzas.append(menu[change - 1])
    else:
        print("Пиццы с таким номером нет в меню!")
    
order = pizzeria.create_order(customer, order_pizzas)   # Формируем заказ

print(order)
print(f"Сумма заказа: {order.calculate_total()} руб.\n")

# Начало приготовления
pizzeria.prepare_order(order)
print("Пицца готовится...")
time.sleep(3)

# Завершение приготовления
pizzeria.finish_preparation(order)
time.sleep(2)

# Вывод табло
Notification.show_board(pizzeria.orders)
time.sleep(3)

# Клиент забирает заказ
pizzeria.complete_order(order)

print(f"\nСтатус заказа: {order.status.value}")

