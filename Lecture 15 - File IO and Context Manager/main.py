import csv


# ==============================================================================
# ფაილის წაკითხვა - აბსოლუტური მისამართი (Absolute Path)
# აბსოლუტური მისამართი ფაილის სრული გზაა დისკის ძირეული საქაღალდიდან.
# გახსნილი ფაილი მუშაობის დასრულების შემდეგ აუცილებლად უნდა დავხუროთ close()-ით
# ==============================================================================
file = open('/Users/macintoshi/PycharmProjects/PP-45/Lecture 15 - File IO and Context Manager/test.txt')
read_content = file.read()
print(read_content)
file.close()


# ==============================================================================
# ფაილის წაკითხვა - ფარდობითი მისამართი (Relative Path)
# ფარდობითი მისამართი აითვლება მიმდინარე სამუშაო საქაღალდიდან.
# 'r' (read) - წაკითხვის რეჟიმი, რომელიც ნაგულისხმევია
# ==============================================================================
file = open('test.txt', 'r')
read_content = file.read()
print(read_content)
file.close()


# ==============================================================================
# readlines() - ფაილის წაკითხვა ხაზების სიად
# encoding='utf-8' საჭიროა, რომ არალათინური (მაგ. ქართული) ტექსტი სწორად წაიკითხოს.
# strip() ხაზს აშორებს ზედმეტ ჰარებსა და '\n' სიმბოლოს
# ==============================================================================
file = open('test.txt', 'r', encoding='utf-8')
read_content = file.readlines()
# print(read_content)
for line in read_content:
    print(line.strip())
file.close()


# ==============================================================================
# readable() და writable() - ვამოწმებთ, შეიძლება თუ არა ფაილის წაკითხვა/ჩაწერა
# ==============================================================================
file = open('test.txt', 'r', encoding='utf-8')
print(file.readable())
print(file.writable())
file.close()


# ==============================================================================
# 'x' (exclusive creation) - ახალი ფაილის შექმნა
# თუ ფაილი უკვე არსებობს, დაფიქსირდება FileExistsError
# ==============================================================================
file = open('test_2.txt', 'x', encoding='utf-8')
file.close()


# ==============================================================================
# 'w' (write) - ფაილში ჩაწერა
# თუ ფაილი არ არსებობს, შეიქმნება; თუ არსებობს, ძველი შიგთავსი წაიშლება.
# write() წერს ერთ სტრიქონს, writelines() კი სტრიქონების სიას
# ('\n' ავტომატურად არ ემატება)
# ==============================================================================
lst = [
    'Lorem ipsum dolor sit amet, consectetur adipiscing elit.\n',
    'Nunc tincidunt luctus erat sed sollicitudin.\n',
    'Quisque non luctus felis.\n'
]
file = open('test_3.txt', 'w', encoding='utf-8')
# print(file.readable())
# print(file.writable())
# file.write('''Lorem ipsum dolor sit amet, consectetur adipiscing elit.
# Nunc tincidunt luctus erat sed sollicitudin.
# Quisque non luctus felis.
# Aliquam velit massa, consequat sed velit in, bibendum semper leo. Cras lorem nunc, elementum eu egestas eget, consequat consectetur dui. Fusce id facilisis ex. Ut lacinia leo velit, non lobortis nisi commodo vitae. Pellentesque habitant morbi tristique senectus et netus et malesuada fames ac turpis egestas. Phasellus consequat lacus non urna laoreet, quis ultricies urna convallis. Sed sit amet blandit erat. Fusce eu justo odio. Proin sed quam volutpat, semper leo vel, tincidunt nibh. Sed malesuada ornare lacinia.
# ''')

file.writelines(lst)
file.close()


# ==============================================================================
# 'a' (append) - ფაილის ბოლოში დამატება
# ძველი შიგთავსი ნარჩუნდება, ახალი ტექსტი კი ბოლოში ემატება
# ==============================================================================
lst = [
    'Lorem ipsum dolor sit amet, consectetur adipiscing elit.\n',
    'Nunc tincidunt luctus erat sed sollicitudin.\n',
    'Quisque non luctus felis.\n'
]
file = open('test_3.txt', 'a', encoding='utf-8')

# file.writelines(lst)
# print(file.readable())
# print(file.writable())
file.close()


# ==============================================================================
# 'r+' (read and write) - წაკითხვა და ჩაწერა ერთად
# ფაილი უკვე უნდა არსებობდეს. რადგან ჯერ read() გამოვიძახეთ,
# კურსორი ბოლოშია და ახალი ტექსტი ფაილის ბოლოს ჩაიწერება
# ==============================================================================
lst = [
    'Lorem ipsum dolor sit amet, consectetur adipiscing elit.\n',
    'Nunc tincidunt luctus erat sed sollicitudin.\n',
    'Quisque non luctus felis.\n'
]
file = open('test_3.txt', 'r+', encoding='utf-8')
print(file.read())
file.writelines(lst)
print(file.readable())
print(file.writable())
file.close()


# ==============================================================================
# Context Manager - with ბლოკი
# ბლოკიდან გამოსვლისას ფაილი ავტომატურად იხურება (შეცდომის შემთხვევაშიც).
# აქ read() არ გამოგვიძახებია, ამიტომ 'r+' რეჟიმში ჩაწერა ფაილის
# დასაწყისიდან იწყება და არსებულ ტექსტს ზემოდან გადააწერს
# ==============================================================================
with open('test_3.txt', 'r+', encoding='utf-8') as file:
    lst = [
        'Lorem ipsum dolor sit amet, consectetur adipiscing elit.\n',
        'Nunc tincidunt luctus erat sed sollicitudin.\n',
        'Quisque non luctus felis.\n'
    ]

    file.writelines(lst)

print('after context manager')


# ==============================================================================
# CSV ფაილის წაკითხვა - csv.reader()
# თითოეული ხაზი ბრუნდება სიის სახით
# ==============================================================================
with open('products.csv', 'r', encoding='utf-8') as csv_file:
    reader = csv.reader(csv_file)

    for row in reader:
        print(row)


# ==============================================================================
# CSV ფაილში ჩაწერა - csv.writer()
# writerow() წერს ერთ ხაზს, writerows() კი რამდენიმე ხაზს ერთად
# ==============================================================================
headers = ['name', 'category', 'price']

rows = [
    ['Laptop', 'Electronics', '1249.99'],
    ['Smartphone', 'Electronics', '899.99'],
    ['Wireless Headphones', 'Electronics', '129.99']
]
with open('products_2.csv', 'w', encoding='utf-8') as csv_file:
    writer = csv.writer(csv_file)

    writer.writerow(headers)

    writer.writerows(rows)


# ==============================================================================
# csv.DictReader() და csv.DictWriter() - CSV-სთან მუშაობა ლექსიკონებით
# DictReader თითოეულ ხაზს აბრუნებს ლექსიკონად, სადაც გასაღებები სათაურებია.
# DictWriter-ს სვეტების სახელები გადაეცემა fieldnames პარამეტრით,
# writeheader() კი სათაურების ხაზს წერს
# ==============================================================================
with open('products.csv', 'r', encoding='utf-8') as csv_file:
    reader = csv.DictReader(csv_file)

    for row in reader:
        print(row)


with open('products_3.csv', 'w', encoding='utf-8') as csv_file:
    headers = ['name', 'category', 'price']
    writer = csv.DictWriter(csv_file, fieldnames=headers)

    writer.writeheader()

    # writer.writerow({'name': 'Laptop', 'category': 'Electronics', 'price': '1249.99'})
    rows = [
        {'name': 'Laptop', 'category': 'Electronics', 'price': '1249.99'},
        {'name': 'Laptop', 'category': 'Electronics', 'price': '1249.99'},
        {'name': 'Laptop', 'category': 'Electronics', 'price': '1249.99'},
        {'name': 'Laptop', 'category': 'Electronics', 'price': '1249.99'},
        {'name': 'Laptop', 'category': 'Electronics', 'price': '1249.99'}
    ]

    writer.writerows(rows)


# ==============================================================================
# CSV-ის გაფილტვრა
# products.csv-დან ვარჩევთ მხოლოდ 'Electronics' კატეგორიის პროდუქტებს
# და ვწერთ მათ ახალ ფაილში - products_3.csv
# ==============================================================================
with open('products.csv', 'r', encoding='utf-8') as csv_file:
    reader = csv.DictReader(csv_file)

    filtered_rows = []
    for row in reader:
        if row.get('category') == 'Electronics':
            filtered_rows.append(row)

    print(filtered_rows)

    with open('products_3.csv', 'w', encoding='utf-8') as csv_file_write:
        headers = ['name', 'category', 'price']
        writer = csv.DictWriter(csv_file_write, fieldnames=headers)

        writer.writeheader()

        writer.writerows(filtered_rows)
