import json
#food_ratings = {"organic dog food":2, "human food":10}
#json.dumps(food_ratings)
#print(food_ratings)

'''person ={
    "name": "Pranay",
    "isTall": True,
    "hobbies": ["eating", "sleeping", "traveling"],
    "age": 8,
    "address": {
        "work": None,
        "home": ["India","Delhi"]
    },
    "friends": [
        {
            "name": "Ganesh",
            "hobbies": ["eating","sleeping","reading"]
        },
        {
            "name": "Kiran",
            "hobbies": ["running","swimming"]
        }
    ]
}

with open("hello_person.json", mode="w",encoding="utf-8") as write_file:
    json.dump(person,write_file)'''

json_var ="""
{
    "country": {
        "name": "INDIA",
        "Languages_spoken": [
            {
                "names":["Marathi","English","Hindi","Telugu"]
            }
         ]
      }
}"""

var=json.loads(json_var)
print(var)