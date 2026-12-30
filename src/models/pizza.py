class Pizza:
    ### Модель сущности Пиццы ###
    _next_id = 1

    def __init__(self, name: str, price: float, ingredients: list[str]):
        # Метод инициализации #
        self.pizza_id = Pizza._next_id
        Pizza._next_id += 1
        self.name = name
        self.price = price
        self.ingredients = ingredients

    def __str__(self):
        return f'{self.name} - {self.price}'