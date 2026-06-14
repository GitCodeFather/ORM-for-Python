import json
import sqlalchemy
from sqlalchemy.orm import sessionmaker
from models import create_tables, Publisher, Shop, Book, Stock, Sale
import csv
from datetime import date

CSV_PATH = "test_data/sales.csv"
DSN = "postgresql://postgres:ПАРОЛЬ@localhost:5432/books_shop_db"

engine = sqlalchemy.create_engine(DSN)

create_tables(engine)

Session = sessionmaker(bind=engine)
session = Session()

#===== Заполняем таблицы =====

# publisher = Publisher(name='Ремарк')
# book = Book(title='Черный обелиск', publisher=publisher)
# shop = Shop(name='Буквоед')
# stock = Stock(book=book, shop=shop, count=15)
# sale = Sale(stock=stock, count=2, price=658.26, date_sale=date(2026, 3, 15))




# #===== Добавляем книгу с проверкой наличия или автора чере терминал =====
# name_publisher = input("Введите имя издателя: ")
# publisher = session.query(Publisher).filter(Publisher.name == name_publisher).first()
#
# if publisher is None:
#     publisher = Publisher(name=name_publisher)
#     session.add(publisher)
#     session.flush()
#     print(f"Издатель {name_publisher} добавлен в базу данных.")
# else:
#     print(f"Издатель {name_publisher} есть в базе данных.")
#
#
# title_book = input("Введите название книги: ")
# book = session.query(Book).filter(Book.title == title_book, Book.publisher == publisher).first()
#
# if book is None:
#     book = Book(title=title_book, publisher=publisher)
#     session.add(book)
#     session.flush()
#     print(f"Книга {title_book} добавлена в базу данных.")
# else:
#     print(f"Книга {title_book} есть в базе данных.")
#
#
# name_shop = input("Введите название магазина: ")
# shop = session.query(Shop).filter(Shop.name == name_shop).first()
#
# if shop is None:
#     shop = Shop(name=name_shop)
#     session.add(shop)
#     session.flush()
#     print(f"Магазин {name_shop} добавлен в базу данных.")
# else:
#     print(f"Магазин {name_shop} есть в базе данных.")
#
#
# stock = session.query(Stock).filter(Stock.book == book, Stock.shop == shop).first()
# count = int(input("Введите количество книг поступивших на склад: "))
#
# if count <= 0:
#     print("Количество должно быть больше нуля.")
#     session.close()
#     exit()
#
# if stock is None:
#     stock = Stock(book=book, shop=shop, count=count)
#     print("Создана новая складская запись.")
# else:
#     stock.count += count
#     print("Количество книг на складе обновлено.")




# #===== Добавляем книгу с проверкой наличия или автора =====
# publisher = session.query(Publisher).filter(Publisher.name == 'Ремарк').first()
#
# if publisher is None:
#     publisher = Publisher(name='Ремарк')
#     session.add(publisher)
#     session.flush()
#
#
# book = session.query(Book).filter(Book.title == 'Три товарища', Book.publisher == publisher).first()
#
# if book is None:
#     book = Book(title='Три товарища', publisher=publisher)
#     session.add(book)
#     session.flush()
#
#
# shop = session.query(Shop).filter(Shop.name == 'КнигаЛавка').first()
#
# if shop is None:
#     shop = Shop(name='КнигаЛавка')
#     session.add(shop)
#     session.flush()
#
#
# stock = session.query(Stock).filter(Stock.book == book, Stock.shop == shop).first()
#
# if stock is None:
#     stock = Stock(book=book, shop=shop, count=45)
# else:
#     stock.count += 45
#
# sale = Sale(stock=stock, count=6, price=452.78, date_sale=date(2026, 2,12))



#====== Добавляем данные в таблице из CSV-файла ======
# with open(CSV_PATH, 'r',encoding='utf-8') as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         name_publisher = row['publisher']
#         title_book = row['book']
#         name_shop = row['shop']
#         stock_count = int(row['stock_count'])
#         sale_count = int(row['sale_count'])
#         price = float(row['price'])
#         date_sale = date.fromisoformat(row['date_sale'])
#
#         publisher = session.query(Publisher).filter(Publisher.name == name_publisher).first()
#
#         if publisher is None:
#             publisher = Publisher(name=name_publisher)
#             session.add(publisher)
#             session.flush()
#
#         book = session.query(Book).filter(Book.title == title_book, Book.publisher == publisher).first()
#
#         if book is None:
#             book = Book(title=title_book, publisher=publisher)
#             session.add(book)
#             session.flush()
#
#         shop = session.query(Shop).filter(Shop.name == name_shop).first()
#
#         if shop is None:
#             shop = Shop(name=name_shop)
#             session.add(shop)
#             session.flush()
#
#         stock = session.query(Stock).filter(Stock.book == book, Stock.shop == shop).first()
#
#         if stock is None:
#             stock = Stock(book=book, shop=shop, count=stock_count)
#         else:
#             stock.count += stock_count
#
#         if stock.count < sale_count:
#             print(f"Недостаточно книг: {title_book} в магазине {name_shop}")
#             continue
#
#         sale = Sale(stock=stock, count=sale_count, price=price, date_sale=date_sale)
#         stock.count -= sale.count
#         session.add(sale)




#====== Добавляем данные в таблице из JSON-файла ======
# JSON_PATH = 'test_data/tests_data.json'
#
# with open(JSON_PATH, 'r', encoding='utf-8') as file:
#     data = json.load(file)
#     model_map = {
#         'publisher': Publisher,
#         'book': Book,
#         'shop': Shop,
#         'stock': Stock,
#         'sale': Sale
#     }
#
#     for record in data:
#         model_name = record['model']
#         model = model_map[model_name]
#
#         fields = record['fields']
#         pk = record['pk']
#
#         if model_name == 'sale':
#             fields = fields.copy()
#             fields['date_sale'] = date.fromisoformat(fields['date_sale'])
#
#         obj = model(id=pk, **fields)
#         session.add(obj)


#----- То же самое как и словарь-переключатель -----
        # if model_name == 'publisher':
        #     obj = Publisher(id=pk, **fields)
        # elif model_name == 'book':
        #     obj = Book(id=pk, **fields)
        # elif model_name == 'shop':
        #     obj = Shop(id=pk, **fields)
        # elif model_name == 'stock':
        #     obj = Stock(id=pk, **fields)
        # elif model_name == 'sale':
        #     fields['date_sale'] = date.fromisoformat(fields['date_sale'])
        #     obj = Sale(id=pk, **fields)

publisher_input = input("Введите имя или id издателя: ")

query = (
    session.query(Book.title, Shop.name, Sale.price, Sale.date_sale)
    .join(Publisher, Book.id_publisher == Publisher.id)
    .join(Stock, Stock.id_book == Book.id)
    .join(Shop, Stock.id_shop == Shop.id)
    .join(Sale, Sale.id_stock == Stock.id)
)

if publisher_input.isdigit():
    query = query.filter(Publisher.id == int(publisher_input))
else:
    query = query.filter(Publisher.name == publisher_input)

results = query.order_by(Sale.date_sale.desc()).all()

if not results:
    print("продажи по этому издателю не найдены.")
else:
    for title, shop_name, price, date_sale in results:
        print(f"{title} | {shop_name} | {price} | {date_sale.strftime('%d-%m-%Y')}")


# session.commit()
session.close()


