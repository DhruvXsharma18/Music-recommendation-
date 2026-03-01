
from model import recommend

song = input("Enter song name (Song1/Song2/Song3/Song4): ")
results = recommend(song)

print("\nRecommended Songs:")
print(results)
