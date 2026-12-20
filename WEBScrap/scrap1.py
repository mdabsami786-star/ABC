import pandas as pd
import requests
from bs4 import BeautifulSoup

URL="https://realpython.github.io/fake-jobs/"
page=requests.get(URL)

soup=BeautifulSoup(page.txt,"html.parser")

titles=soup.find_all(class_="title is-5")
companies=soup.find_all(class_="subtitle is-6 company")
locations=soup.find_all(class_="location")
dates=soup.find_all(class_="time")

titles_list=[title.getText().strip() for title in titles]
companies_list=[company.getText().strip() for company in companies]
location_list=[location.getText().strip() for location in locations]
dates_list=[date.getText().strip() for date in dates]

df = pd.DataFrame({
    "Job title":titles_list,
    "company":companies_list,
    "location": location_list,
    "date": dates_list
})
df.to_csv("jobs.csv",index=False)


