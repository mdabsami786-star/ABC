from bs4 import BeautifulSoup
import pandas as pd

with open("page.html","r",encoding="utf-8") as file:
    soup=BeautifulSoup(file,"html.parser")
    questions=soup.find_all(class_="question")
    for question in questions:
        print(question.getText().strip())

