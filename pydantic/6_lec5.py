#export pydantic model
# also called serialization

from pydantic import BaseModel

# Child model
class Address(BaseModel):
    city: str
    state: str
    pin: int

# Parent model
class Patient(BaseModel):
    name: str
    gender: bool
    age: int
    address: Address

# Create child object
add_dict = {
    'city': 'ab',
    'state': 'xyz',
    'pin': 123
}

add1 = Address(**add_dict)

# Create parent object using child object
pat_dict = {
    'name': 'qw',
    'gender': True,
    'age': 12,
    'address': add1
}

pat1 = Patient(**pat_dict)

print(pat1)

# Access nested fields
print(pat1.address.city)
print(pat1.address.state)
print(pat1.address.pin)

temp = pat1.model_dump()
print(temp)
print(type(temp))

t2 = pat1.model_dump_json()
print(temp)
print(type(temp))
