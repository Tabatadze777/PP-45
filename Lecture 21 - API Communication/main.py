import requests
from pydantic import BaseModel


# ---------------------------------------------------------------
# Pydantic მოდელი: აღწერს API-დან დაბრუნებული მომხმარებლის სტრუქტურას
# ---------------------------------------------------------------
class MockAPIResponse(BaseModel):
    createdAt: str
    name: str
    avatar: str
    id: str
    email: str
    password: str


# API-ს საბაზისო მისამართი
BASE_URL = 'https://6b240bd323a1e67741020a0b.mockapi.io/api/v1'


# ---------------------------------------------------------------
# GET: ყველა მომხმარებლის წამოღება და თითოეულის დაბეჭდვა
# ---------------------------------------------------------------
response = requests.get(f'{BASE_URL}/users')

for user in response.json():
    print(user)


# ---------------------------------------------------------------
# GET: ერთი კონკრეტული მომხმარებლის წამოღება id-ით
# და Pydantic მოდელით ვალიდაცია
# ---------------------------------------------------------------
user_id = 3
response = requests.get(f'{BASE_URL}/users/{user_id}')

print(response.json())

pydantic_model = MockAPIResponse.model_validate(response.json())
print(pydantic_model)


# ---------------------------------------------------------------
# POST: ახალი მომხმარებლის შექმნა
# ---------------------------------------------------------------
new_user = {'email': 'test3@example.com', 'password': 'MyStrongestPassword123$'}

response = requests.post(f'{BASE_URL}/users', json=new_user)


# ---------------------------------------------------------------
# PUT: არსებული მომხმარებლის (id=2) მონაცემების განახლება
# ---------------------------------------------------------------
updated_data = {'password': 'ChangedPassword123'}

response = requests.put(f'{BASE_URL}/users/2', json=updated_data)


# ---------------------------------------------------------------
# DELETE: მომხმარებლის (id=1) წაშლა შეცდომების დამუშავებით
# ---------------------------------------------------------------
try:
    response = requests.delete(f'{BASE_URL}/users/1', timeout=10)
    response.raise_for_status()

    print(response)
except requests.exceptions.HTTPError as err:
    print(err)
