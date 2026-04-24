from abc import ABC, abstractmethod


class Dish:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class Menu:
    def __init__(self):
        self._dishes = []

    def add_dish(self, dish):
        self._dishes.append(dish)

    def get_dishes(self):
        return self._dishes


class Customer:
    def __init__(self, name):
        self.name = name


class Observer(ABC):
    @abstractmethod
    def update(self, order): pass


class KitchenNotifier(Observer):
    def __init__(self):
        self.notifications = []

    def update(self, order):
        self.notifications.append(f"Order for {order.customer.name}")


class Order(ABC):
    def __init__(self, customer):
        self.customer = customer
        self.dishes = []
        self._observers = []

    def add_dish(self, dish):
        self.dishes.append(dish)

    def attach(self, observer):
        self._observers.append(observer)

    def notify(self):
        for obs in self._observers:
            obs.update(self)

    @abstractmethod
    def calculate_total(self): pass


class RegularOrder(Order):
    def calculate_total(self):
        return sum(d.price for d in self.dishes)


class BulkOrder(Order):
    def calculate_total(self):
        return sum(d.price for d in self.dishes) * 0.9


class OrderFactory:
    @staticmethod
    def create_order(otype, customer):
        if otype == "regular": return RegularOrder(customer)
        if otype == "bulk": return BulkOrder(customer)
        raise ValueError("Unknown type")


class OrderDatabase:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(OrderDatabase, cls).__new__(cls)
            cls._instance.history = []
        return cls._instance

    def clear(self):
        self.history = []

if __name__ == "__main__":
    print("--- Перевірка роботи програми вручну ---")

    menu = Menu()
    pizza = Dish("Піца", 200)
    juice = Dish("Сік", 50)
    menu.add_dish(pizza)
    menu.add_dish(juice)
    print(f"Замовлено страву: {pizza.name} за {pizza.price} грн")
    print(f"Замовлено страву: {juice.name} за {juice.price} грн")

    ivan = Customer("Іван")
    order = OrderFactory.create_order("bulk", ivan)
    order.add_dish(pizza)
    order.add_dish(juice)

    kitchen = KitchenNotifier()
    order.attach(kitchen)

    order.notify()
    total = order.calculate_total()

    print(f"Клієнт: {order.customer.name}")
    print(f"Сповіщення кухні: {kitchen.notifications}")
    print(f"Загальна сума до сплати (зі знижкою): {total} грн")

    db = OrderDatabase()
    db.history.append(order)
    print(f"Замовлень у базі даних: {len(db.history)}")