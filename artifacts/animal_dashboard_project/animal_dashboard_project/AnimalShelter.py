
from pymongo import MongoClient
from bson.objectid import ObjectId

class AnimalShelter(object):
    

    def __init__(self):
       # Connect to local MongoDB instance
        try:
            self.client = MongoClient(
            'mongodb://localhost:27017/',
            serverSelectionTimeoutMS=3000,
            socketTimeoutMS=30000,
            connectTimeoutMS=30000
            )
            self.client.server_info()  # Test connection
            self.database = self.client['AAC']
            self.collection = self.database['animals']
        except Exception as e:
            raise ConnectionError(f"MongoDB connection failed: {str(e)}")
        self.ensure_geospatial_index()


    def create(self, data): # TODO: add schema validation to make interactive
        if data is not None and isinstance(data, dict):
            self.collection.insert_one(data)
            return True
        else:
            raise Exception("Nothing to save, because data parameter is empty or not a dictionary.")

    def read(self, query):
        if query is not None:
            return list(self.collection.find(query))
        else:
            return []
            
     # UPDATE
    def update(self, query, new_values):
        if query is not None and new_values is not None:
            result = self.collection.update_many(query, {'$set': new_values})
            return result.modified_count
        else:
            raise Exception("Missing query or new_values parameters.")

    # DELETE
    def delete(self, query):
        if query is not None:
            result = self.collection.delete_many(query)
            return result.deleted_count
        else:
            raise Exception("Missing query parameter.")
        
    # Create geospatial index on 'location' field
    def ensure_geospatial_index(self):
        try:
            self.database.animals.create_index([("location", "2dsphere")])
            print("✅ Geospatial index ensured.")
        except Exception as e:
            print(f"❌ Error creating geospatial index: {e}")

# Query animals near a given coordinate (longitude, latitude)
    def find_nearby_animals(self, longitude, latitude, max_distance=5000):
        try:
         query = {
            "location": {
                "$near": {
                    "$geometry": {"type": "Point", "coordinates": [longitude, latitude]},
                    "$maxDistance": max_distance
                }
            }
        }
         return list(self.database.animals.find(query))
        except Exception as e:
         print(f"❌ Geospatial query failed: {e}")
         return []
        



