import urllib.request
import json

# API URL
url = "https://jsonplaceholder.typicode.com/posts/1"

print("===== API INTEGRATION PROJECT =====")

try:
    # Connect to API
    response = urllib.request.urlopen(url)

    # Read API response
    data = json.loads(response.read().decode("utf-8"))

    # Display API data
    print("\nAPI Data Received Successfully!")
    print("User ID:", data["userId"])
    print("Post ID:", data["id"])
    print("Title:", data["title"])
    print("Body:", data["body"])

    # Save response into JSON file
    with open("api_response.json", "w") as file:
        json.dump(data, file, indent=4)

    print("\nJSON response saved successfully!")

except Exception as e:
    print("Error:", e)
