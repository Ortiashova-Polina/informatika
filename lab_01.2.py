size_disk = 1.44
pages = 100
lines = 50
symbols = 25
bytes = 4

size_book_byte = pages * lines * symbols * bytes
size_disk_byte = size_disk * 1024 * 1024

number_of_books = int(size_disk_byte // size_book_byte)

print("Количество книг, помещающихся на дискету:", number_of_books)
