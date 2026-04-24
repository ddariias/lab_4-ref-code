import unittest
from main import Dish, Menu, Customer, RegularOrder, OrderFactory, OrderDatabase, KitchenNotifier

class FinalTest(unittest.TestCase):


    def test_1_add_dish(self):
        """Перевірка додавання страв у меню."""
        menu = Menu()
        dish = Dish("Soup", 50)
        menu.add_dish(dish)
        self.assertEqual(len(menu.get_dishes()), 1)

    def test_2_dish_data(self):
        """Перевірка коректності даних страви."""
        dish = Dish("Pasta", 120)
        self.assertEqual(dish.name, "Pasta")
        self.assertEqual(dish.price, 120)

    def test_3_customer_name(self):
        """Перевірка створення клієнта."""
        c = Customer("Marta")
        self.assertEqual(c.name, "Marta")


    def test_4_singleton_identity(self):
        """Перевірка Singleton: два об'єкти БД є одним і тим самим."""
        db1 = OrderDatabase()
        db2 = OrderDatabase()
        self.assertIs(db1, db2)

    def test_5_factory_regular(self):
        """Перевірка Factory: створення RegularOrder."""
        order = OrderFactory.create_order("regular", Customer("A"))
        self.assertIsInstance(order, RegularOrder)

    def test_6_factory_bulk_discount(self):
        """Перевірка Factory та логіки знижки для BulkOrder."""
        order = OrderFactory.create_order("bulk", Customer("B"))
        order.add_dish(Dish("Steak", 100))
        self.assertEqual(order.calculate_total(), 90) # 100 - 10%

    def test_7_observer_notification(self):
        """Перевірка Observer: кухня отримує сповіщення."""
        notifier = KitchenNotifier()
        order = RegularOrder(Customer("Ivan"))
        order.attach(notifier)
        order.notify()
        self.assertEqual(len(notifier.notifications), 1)


    def test_8_empty_order_total(self):
        """Сценарій: Вартість порожнього замовлення дорівнює 0."""
        order = RegularOrder(Customer("C"))
        self.assertEqual(order.calculate_total(), 0)

    def test_9_db_storage(self):
        """Взаємодія: збереження замовлення в Singleton базу даних."""
        db = OrderDatabase()
        order = RegularOrder(Customer("D"))
        db.history.append(order)
        self.assertIn(order, db.history)

    def test_10_multiple_dishes(self):
        """Взаємодія: розрахунок суми для кількох страв."""
        order = RegularOrder(Customer("E"))
        order.add_dish(Dish("A", 10))
        order.add_dish(Dish("B", 20))
        self.assertEqual(order.calculate_total(), 30)

if __name__ == '__main__':
    unittest.main()