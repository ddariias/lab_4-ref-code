from abc import ABC, abstractmethod

class Dish:
    pass

class Menu:
    def add_dish(self, dish: Dish): pass
    def get_dishes(self): pass

class Customer:
    pass

class Observer(ABC):
    @abstractmethod
    def update(self, message: str): pass

class Order(ABC):
    def __init__(self, customer: Customer): pass
    @abstractmethod
    def calculate_total(self): pass

class KitchenNotifier(Observer):
    def update(self, message: str): pass