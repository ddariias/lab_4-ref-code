# Лабораторна робота №4: Рефакторинг та шаблони проектування

Даний проект присвячений рефакторингу системи замовлень ресторану та впровадженню основних шаблонів проектування для забезпечення чистоти коду та автоматизації бізнес-логіки.

## 1. Опис архітектури та шаблонів проектування

У системі застосовано такі шаблони (Design Patterns):

*   **Singleton (Одинак):** Реалізований у класі `OrderDatabase`. Він забезпечує єдину точку доступу до історії замовлень, запобігаючи створенню дублікатів бази даних у пам'яті.
*   **Factory Method (Фабрика):** Клас `OrderFactory` інкапсулює логіку створення об'єктів `RegularOrder` та `BulkOrder`. Це дозволяє додавати нові типи замовлень без модифікації коду клієнта.
*   **Observer (Спостерігач):** Механізм взаємодії між `Order` та `KitchenNotifier`. Коли замовлення оновлюється, усі підписані спостерігачі автоматично отримують сповіщення.
*   **Strategy / Polymorphism:** Різні класи замовлень реалізують власні стратегії розрахунку вартості через метод `calculate_total` (наприклад, автоматичне нарахування знижки 10% для гуртових замовлень).

## 2. UML-діаграма системи

```mermaid
classDiagram
    direction TB
    class Dish {
        +String name
        +float price
    }
    
    class Customer {
        +String name
    }
    
    class Observer {
        <<abstract>>
        +update(order)*
    }
    
    class KitchenNotifier {
        +list notifications
        +update(order)
    }
    
    class Order {
        <<abstract>>
        +Customer customer
        +list dishes
        +attach(observer)
        +notify()
        +calculate_total()*
    }
    
    class RegularOrder {
        +calculate_total()
    }
    
    class BulkOrder {
        +calculate_total()
    }
    
    class OrderFactory {
        +create_order(type, customer)$
    }
    
    class OrderDatabase {
        -static instance
        +list history
        +clear()
    }

    Observer <|-- KitchenNotifier
    Order <|-- RegularOrder
    Order <|-- BulkOrder
    Order "1" *-- "many" Dish
    Order "1" --> "1" Customer
    Order o-- Observer
    OrderFactory ..> Order
    OrderDatabase "1" -- "many" Order
```
## 3. Звіт про результати тестування

Для перевірки надійності системи було розроблено та запущено 10 модульних тестів (Unit Tests).

### Журнал тестів (Test Log)

| № | Тест | Що перевірялось | Результат |
|:---|:---|:---|:---|
| 1 | `test_1_add_dish` | Додавання страви в меню | Passed |
| 2 | `test_2_dish_data` | Валідація назви та ціни страви | Passed |
| 3 | `test_3_customer_name` | Коректність створення клієнта | Passed |
| 4 | `test_4_singleton_identity` | Singleton: перевірка унікальності об'єкта БД | Passed |
| 5 | `test_5_factory_regular` | Factory: створення звичайного замовлення | Passed |
| 6 | `test_6_factory_bulk_discount` | Розрахунок знижки 10% для BulkOrder | Passed |
| 7 | `test_7_observer_notification` | Observer: отримання сповіщення кухнею | Passed |
| 8 | `test_8_empty_order_total` | Крайній випадок: сума порожнього замовлення (0) | Passed |
| 9 | `test_9_db_storage` | Взаємодія: збереження замовлення в історію | Passed |
| 10| `test_10_multiple_dishes` | Розрахунок вартості для кількох страв | Passed |

### Фінальний підсумок
Всі тести пройшли успішно без жодної помилки.

```text
Ran 10 tests in 0.004s

OK
Process finished with exit code 0
```
## 4. Інструкція з використання

**Запуск основної програми:**
```bash
python main.py
```
**Запуск автоматичних тестів:**
```bash
python -m unittest tests.py