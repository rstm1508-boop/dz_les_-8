def get_total(products):
    return sum(products.values())

products = {}

print("Введите товары и их цены (для завершения введите 'стоп'):")

while True:
    item = input("Название товара: ").strip()
    if item.lower() == 'стоп':
        break

    try:
        price = float(input("Цена товара (руб.): "))
        if price < 0:
            print("Цена не может быть отрицательной. Попробуйте ещё раз.")
            continue
        products[item] = price
    except ValueError:
        print("Ошибка: введите корректное число для цены.")
        continue


if products:
    total_items = len(products)
    total_sum = get_total(products)
    print("\n--- Итог ---")
    print(f"Всего товаров: {total_items}")
    print(f"Общая сумма: {total_sum} руб.")

else:
    print("Вы не добавили ни одного товара.")
