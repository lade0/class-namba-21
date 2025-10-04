# generating facts for kids like you and me
import requests

url = "https://uselessfacts.jsph.pl/api/v2/facts/random"

def get_facts():
    response=requests.get(url)
    if response.status_code==200:
        fact_data=response.json()
        print(f"Did you know? {fact_data['text']}")
    else:
        print("failed to fetch data")

while True:
    user_input=input("press enter to get a random fact or if you're a quitter we can supply you with q")
    if user_input.lower()=='q':
        break
    get_facts()
