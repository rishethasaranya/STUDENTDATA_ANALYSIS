from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")

# Create / Use Database
db = client["student_management"]

# Create / Use Collection
collection = db["students"]


# ---------------- Insert Student ----------------
def insert_student(data):
    collection.insert_one(data)


# ---------------- Get All Students ----------------
def get_students():
    return list(collection.find())


# ---------------- Update Student ----------------
def update_student(student_id, updated_data):
    collection.update_one(
        {"_id": student_id},
        {"$set": updated_data}
    )
