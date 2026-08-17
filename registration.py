from pymongo import MongoClient
client=MongoClient("mongodb://localhost:27017/")
db=client["Registration"]
db.Userportal.drop()
student={
        "$jsonSchema":{
            "bsonType":"object",
            "required":["username","email","age","role","password_hash"],
            "properties":{
                "username":{
                    "bsonType":"string",
                    "minLength":3,
                    "maxLength":20,
                    "description":"Username must be a string with length from 3 to 20"
                },
                "email":{
                "bsonType":"string",
                "pattern":"^.+@.+$",
                "description":"Email must be according to the pattern"

            },
                "age":{
                    "bsonType":"int",
                    "minimum":16,
                    "maximum":60,
                    "description":"age must be between 16 and 60"

                },
                "role":{
                    "enum":["student", "faculty", "admin"],
                    "description":"select any one from the list"

                },
                "password_hash":{
                    "bsonType":"string",
                    "description":"the hash should be a string"
                }
            }
        }
    }

db.create_collection("Userportal",validator=student,validationLevel="strict",
    validationAction="error"
)  
db.Userportal.insert_one({
    "username":"nivetha",
    "email":"nivetha@gmail.com",
    "age":54,
    "role":"faculty",
    "password_hash":"rgstc"
})
print("successfully registered")