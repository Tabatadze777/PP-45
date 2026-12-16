import json


# ======================================================================
# 1. Python-ის dict-ის გადაყვანა JSON სტრიქონად (json.dumps)
#    და JSON სტრიქონის უკან Python-ის ობიექტად გადაყვანა (json.loads)
# ======================================================================

data = {
    "name": "ელისი", # str -> string
    "age": 31, # int -> number
    "scores": [95, 87, 92], # list -> array
    "active": True, # bool -> Boolean
    "notes": None,# None -> null
}


print(type(data))
print(data)

json_data = json.dumps(data, indent=4, sort_keys=True, ensure_ascii=False)
print(json_data)
print(type(json_data))



json_str = '{"active": true, "age": 31, "name": "ელისი", "notes": null, "scores": [95, 87, 92]}'
print(type(json_str))

python_data = json.loads(json_str)
print(type(python_data))
print(python_data)



# ======================================================================
# 2. JSON-ის ჩაწერა ფაილში (json.dump) და ფაილიდან წაკითხვა (json.load),
#    დაზიანებული JSON ფაილის დამუშავებით
# ======================================================================

data = {
    "name": "ელისი",
    "age": 31,
    "scores": {95, 87, 92},
    "active": True,
    "notes": None,
}


with open('json_output.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=4)


with open('json_output.json', 'r', encoding='utf-8') as f:
    try:
        print(json.load(f))
    except json.decoder.JSONDecodeError:
        print('JSON file is corrupt')



# ======================================================================
# 3. მორგებული სერიალიზაცია: JSONEncoder-ის შვილობილი კლასი,
#    რომელიც datetime-ს და set-ს JSON-ად გარდაქმნის
# ======================================================================

from datetime import datetime


class CustomSerializer(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, datetime):
            return obj.isoformat()
        elif isinstance(obj, set):
            return list(obj)

        return super().default(obj)

data = {
    'name': 'John',
    'date': datetime.now(),
    'grades': {90, 95, 100}
}

json_data = json.dumps(data, cls=CustomSerializer)
print(json_data)



# ======================================================================
# 4. მორგებული დესერიალიზაცია: object_hook-ით თარიღის სტრიქონის
#    datetime ობიექტად გადაქცევა json.loads-ის დროს
# ======================================================================

def deserialize(json_obj):
    for k, v in json_obj.items():
        try:
            json_obj[k] = datetime.fromisoformat(v)
        except ValueError:
            print('Invalid Data')
        except TypeError:
            print('Invalid date format')

    return json_obj


json_data = '{"name": "John", "date": "2026-12-16T20:37:03.865836", "grades": [90, 100, 95]}'
print(json.loads(json_data, object_hook=deserialize))



# ======================================================================
# 5. საკუთარი კლასის (Person) სერიალიზაცია/დესერიალიზაცია
#    to_dict და from_dict მეთოდების გამოყენებით
# ======================================================================

class Person:
    def __init__(self, first_name, last_name, age):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age


    def to_dict(self):
        return {'first_name': self.first_name, 'last_name': self.last_name, 'age': self.age}

    @classmethod
    def from_dict(cls, person_dict):
        return cls(
            first_name=person_dict['first_name'],
            last_name=person_dict['last_name'],
            age=person_dict['age']
        )


    def __repr__(self) -> str:
        return f'Person({self.first_name}, {self.last_name}, {self.age})'



person1 = Person("John", "Doe", 18)

print(json.dumps(person1.to_dict()))


json_object = '{"first_name": "John", "last_name": "Doe", "age": 18}'

person_obj = json.loads(json_object, object_hook=Person.from_dict)

print(person_obj)



# ======================================================================
# 6. dataclass-ები: ჩადგმული ობიექტების (Student -> Address)
#    გადაყვანა asdict-ით JSON-ად და JSON-იდან უკან აწყობა
# ======================================================================

from dataclasses import dataclass, asdict

@dataclass
class Address:
    street: str
    city: str
    country: str = 'GE'


@dataclass
class Student:
    name: str
    grade: int
    score: float
    address: Address


address = Address('Street #5', 'Tbilisi')
student = Student(
    name='John',
    grade=5,
    score=4.5,
    address=address
)

print(asdict(student))
print(json.dumps(asdict(student)))


json_str = '{"name": "John", "grade": 5, "score": 4.5, "address": {"street": "Street #5", "city": "Tbilisi", "country": "GE"}}'

python_obj = json.loads(json_str)

student = Student(**{k:v for k, v in python_obj.items() if k != 'address'},
                  address=Address(**python_obj['address']))
print(student)
