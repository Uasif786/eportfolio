import time
from AnimalShelter import AnimalShelter

# Initialize shelter
shelter = AnimalShelter()

# Benchmark geospatial query
start = time.time()
animals_near = shelter.find_nearby_animals(-97.7431, 30.2672)
end = time.time()
print(f"⏱️ Geospatial Query Time: {end - start:.4f} seconds")

# Benchmark read + sort
start = time.time()
all_animals = shelter.read({})
import pandas as pd
df = pd.DataFrame(all_animals)
df = df.sort_values(by='age_upon_outcome')
end = time.time()
print(f"⏱️ Sort Time: {end - start:.4f} seconds")
