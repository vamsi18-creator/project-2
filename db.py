from pymongo import MongoClient

client = MongoClient(
    "mongodb+srv://vamsi271006:123456789abd@cluster0.01dywpv.mongodb.net/?appName=Cluster0"
)

db = client["e-com"]