import unittest

class TestRestaurantSystem(unittest.TestCase):
    def test_add_dish_to_menu(self): # Тест 1
        menu = Menu()
        pizza = Dish("Pizza", 150)
        menu.add_dish(pizza)
        self.assertIn(pizza, menu.get_dishes())

    def test_customer_creation(self): # Тест 2
        customer = Customer("Ivan")
        self.assertEqual(customer.name, "Ivan")

    def test_order_link_to_customer(self): # Тест 3
        customer = Customer("Oleg")
        order = RegularOrder(customer)
        self.assertEqual(order.customer, customer)