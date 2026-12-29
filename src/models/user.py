class User:
    ### Модель сущности пользователя###
    _next_id = 1

    def __init__(self, name: str):
        # Метод инициализации #
        self.user_id = User._next_id
        User._next_id += 1
        self.name = name

    def __str__(self):
        # Метод вывода в print #
        return self.name