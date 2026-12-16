## 1. JSON ფაილებთან მუშაობა (`dump` / `load`)

შეინახეთ 3 სტუდენტის სია (`first_name: str`, `last_name: str`, `grades: list`) ფაილში `students.json`. გამოიყენეთ `encoding="utf-8"`, `ensure_ascii=False` და `indent=4`. შემდეგ წაიკითხეთ ეს ფაილი და დაბეჭდეთ თითოეული სტუდენტის სახელი და საშუალო ქულა.

წაკითხვა გააკეთეთ ფუნქციით `load_json(path)`, რომელიც აბრუნებს ფაილის შიგთავსს. თუ ფაილი არ არსებობს, დააბრუნეთ ცარიელი სია `[]`. თუ ფაილი დაზიანებულია (`JSONDecodeError`), დაბეჭდეთ შეტყობინება და დააბრუნეთ `[]`. შეამოწმეთ ორივე შემთხვევა: არარსებული ფაილით და ხელით დაზიანებული ფაილით.

**მაგალითი.** Python-ში სტუდენტები ასე გამოიყურება:

```python
students = [
    {"first_name": "ნიკა", "last_name": "ბერიძე", "grades": [90, 85, 88]},
    {"first_name": "ანა", "last_name": "კვარაცხელია", "grades": [100, 95, 98]},
    {"first_name": "გიორგი", "last_name": "მაისურაძე", "grades": [70, 80, 75]},
]
```

`students.json` ფაილში უნდა მიიღოთ:

```json
[
    {
        "first_name": "ნიკა",
        "last_name": "ბერიძე",
        "grades": [
            90,
            85,
            88
        ]
    },
    {
        "first_name": "ანა",
        "last_name": "კვარაცხელია",
        "grades": [
            100,
            95,
            98
        ]
    },
    {
        "first_name": "გიორგი",
        "last_name": "მაისურაძე",
        "grades": [
            70,
            80,
            75
        ]
    }
]
```

დაზიანებული ფაილის მაგალითი (JSON შუაში წყდება):

```json
[
    {
        "first_name": "ნიკა",
        "last_name":
```


---

## 2. მორგებული Encoder (`JSONEncoder`, `cls=`)

დაწერეთ `CustomSerializer`, რომელიც სერიალიზაციას უკეთებს:
- `datetime` → ISO სტრიქონი (`datetime.datetime`);
- `date` → ISO სტრიქონი (`datetime.date`);
- `set` → დალაგებული სია.

შეამოწმეთ ლექსიკონზე, სადაც სამივე ტიპია. შემდეგ შექმენით `order` ლექსიკონი (`id`, `created_at` როგორც `datetime`, `items` როგორც `set`, `total` როგორც `float`) და შეინახეთ `orders.json`-ში თქვენი encoder-ით (`json.dump(..., cls=...)`).

**მაგალითი.** ლექსიკონი სამივე ტიპით:

```python
data = {
    "created": datetime(2026, 12, 16, 20, 37, 3),
    "birthday": date(1999, 5, 17),
    "tags": {"python", "json", "backend"},
}
```

`json.dumps(data, cls=CustomSerializer)`-ის შედეგი:

```json
{"created": "2026-12-16T20:37:03", "birthday": "1999-05-17", "tags": ["backend", "json", "python"]}
```

შეკვეთა Python-ში:

```python
order = {
    "id": 101,
    "created_at": datetime(2026, 12, 16, 20, 37, 3),
    "items": {"milk", "bread", "apple"},
    "total": 12.5,
}
```

`orders.json` ფაილში:

```json
{
    "id": 101,
    "created_at": "2026-12-16T20:37:03",
    "items": [
        "apple",
        "bread",
        "milk"
    ],
    "total": 12.5
}
```

---

## 3. მორგებული Decoder (`object_hook`)

დაწერეთ `object_hook` ფუნქცია, რომელიც ყველა სტრიქონს, რომლის გასაღებიც მთავრდება `_at`-ით (მაგ. `created_at`), გადააქცევს `datetime`-ად. სხვა მნიშვნელობები უცვლელი უნდა დარჩეს და არაფერი უნდა დაიბეჭდოს. წაიკითხეთ მე-2 ამოცანაში შენახული `orders.json` ამ hook-ით და დარწმუნდით, რომ `created_at` ისევ `datetime` ტიპისაა.

**მაგალითი.** JSON, რომელსაც კითხულობთ:

```json
{
    "id": 101,
    "created_at": "2026-12-16T20:37:03",
    "items": ["apple", "bread", "milk"],
    "total": 12.5
}
```

`json.loads(..., object_hook=...)`-ის შემდეგ Python-ში უნდა მიიღოთ:

```python
{
    "id": 101,
    "created_at": datetime(2026, 12, 16, 20, 37, 3),
    "items": ["apple", "bread", "milk"],
    "total": 12.5,
}
```

`id`, `items` და `total` უცვლელია, მხოლოდ `created_at` გახდა `datetime`.

---

## 4. საკუთარი კლასები (`to_dict` / `from_dict`)

შექმენით კლასი `Car` ატრიბუტებით `brand`, `model`, `year`, `price`. დაამატეთ `to_dict()`, `from_dict()` (`@classmethod`) და `__repr__()`. შემდეგ `Car` ობიექტების სია შეინახეთ ფაილში `cars.json` და წაიკითხეთ უკან `Car` ობიექტებად (`object_hook=Car.from_dict` ან სიის გავლით).

**მაგალითი.** `Car("Toyota", "Camry", 2020, 18500.0).to_dict()` აბრუნებს ლექსიკონს:

```python
{"brand": "Toyota", "model": "Camry", "year": 2020, "price": 18500.0}
```

`cars.json` ფაილში ორი მანქანა:

```json
[
    {"brand": "Toyota", "model": "Camry", "year": 2020, "price": 18500.0},
    {"brand": "BMW", "model": "X5", "year": 2022, "price": 52000.0}
]
```

უკან წაკითხვის შემდეგ `print(cars)` უნდა დაბეჭდოს `Car` ობიექტები თქვენი `__repr__`-ით, მაგალითად:

```
[Car(Toyota, Camry, 2020, 18500.0), Car(BMW, X5, 2022, 52000.0)]
```

---

## 5. `dataclass`-ები და `asdict`

შექმენით dataclass-ები `Course` (`title: str`, `credits: int`) და `Teacher` (`name: str`, `courses: list[Course]`). შექმენით `Teacher` ობიექტი 2 კურსით და გადაიყვანეთ JSON-ად `asdict`-ით. შემდეგ მიღებული JSON-დან ააწყვეთ `Teacher` ობიექტი ჩადგმული `Course` ობიექტებით, ხელით (კონსტრუქტორებით, `Student`/`Address` მაგალითის მსგავსად).

**მაგალითი.** `asdict(teacher)` აბრუნებს ჩადგმულ ლექსიკონს:

```python
{
    "name": "მარიამ ჯავახიშვილი",
    "courses": [
        {"title": "Python", "credits": 6},
        {"title": "Databases", "credits": 5},
    ],
}
```

`json.dumps(asdict(teacher), ensure_ascii=False)`-ის შედეგი:

```json
{"name": "მარიამ ჯავახიშვილი", "courses": [{"title": "Python", "credits": 6}, {"title": "Databases", "credits": 5}]}
```

ამ JSON-იდან უკან აწყობის შემდეგ უნდა მიიღოთ:

```python
Teacher(name='მარიამ ჯავახიშვილი', courses=[Course(title='Python', credits=6), Course(title='Databases', credits=5)])
```
