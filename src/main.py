from models.user import User
from models.pizza import Pizza
from services.pizzeria import Pizzeria
from services.notification import Notification


pizzeria = Pizzeria("Pizza Time") # Создаем пиццерию

customer = User("Савелий")  # Создаем клиента

margarita = Pizza("Маргарита", 450, ["Сыр", "Томатный соус"])   # Создаем пиццу 
pepperoni = Pizza("Пепперони", 550, ["Сыр", "Пепперони"])

pizzeria.add_pizza(margarita) # Добавляем пиццу в меню
pizzeria.add_pizza(pepperoni)

order = pizzeria.create_order(customer, [margarita, pepperoni])

print(order)
print(f"Сумма заказа: {order.calculate_total()} руб.")

