from quote import quote
from collections import Counter

poe_quotes = quote('Edgar Allan Poe')

books = []

for q in poe_quotes:
    if q.get('book'):
        books.append(q['book'])

book_counter = Counter(books)

print("Inventaire des livres (ordre décroissant) :\n")
for book, freq in book_counter.most_common():
    print(f"{book} : {freq}")
