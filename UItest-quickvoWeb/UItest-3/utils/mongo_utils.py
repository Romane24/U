from pymongo import MongoClient

#获取查询数据的集合
def get_mongo_collection(db_name,collection_name,host='127.0.0.1',port=27017):
    uri = f"mongodb://{host}:{port}/{db_name}"
    client = MongoClient(uri)
    db = client[db_name]
    return db[collection_name]
#获取所有集合
def find_one(db_name,collection_name,query,**kwargs):
    collection = get_mongo_collection(db_name,collection_name)
    return collection.find_one(query,**kwargs)

def find_many(db_name,collection_name,query,**kwargs):
    collection = get_mongo_collection(db_name,collection_name)
    return collection.find(query,**kwargs)