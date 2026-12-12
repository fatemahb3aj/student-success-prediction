from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")

db = client["student_success"]

students = db["students"]
predictions = db["predictions"]

if __name__ == "__main__":
    client.admin.command("ping")
    print("Connected to MongoDB successfully!")