import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://example.com/companies"
response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

companies = []

for company in soup.select(".company"):
    name = company.select_one(".name").text
    location = company.select_one(".location").text
    
    companies.append({
        "name": name,
        "location": location
    })

df = pd.DataFrame(companies)
df.to_csv("companies.csv", index=False)

print("Data saved to companies.csv")