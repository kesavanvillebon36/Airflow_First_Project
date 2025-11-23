
#https://public-api.meteofrance.fr/public/DPObs/v1

# Import Module
import requests
import json
from dotenv import dotenv_values

"""
    Get Bearer Token
"""


secrets = dotenv_values(".env")

def main():
    client_id = secrets["client_id"]
    client_secret = secrets["client_secret"]
    data = {
            "grant_type": "client_credentials",
            "client_id": f"{client_id}",
            "client_secret": f"{client_secret}"
    }
    response = requests.post("https://accounts.spotify.com/api/token", data=data)
    answer = response.json()
    token_bearer = answer['access_token']

    # Website URL
    URL = 'https://api.spotify.com/v1/artists/4zCH9qm4R2DADamUHMCa6O/top-tracks?market=US'


    # class list set
    class_list = set()

    headers = {
        "Authorization": f"Bearer {token_bearer}",
        "Accept": "application/json"
    }
    #response = requests.get("https://api.exemple.com/vms")
    # Page content from Website URL
    page = requests.get(URL, headers=headers )
    #print(page.status_code)
    #print(page.content)
    my_json = page.content.decode('utf8').replace("'", '"')
    print(my_json)
    print('- ' * 20)

    # Load the JSON to a Python list & dump it back out as formatted JSON
    data = json.loads(my_json)
    s = json.dumps(data, indent=4, sort_keys=True)
    print(s)

    with open("demofile.json", "w") as f:
        f.write(my_json)

if __name__ == "__main__":
   main()




