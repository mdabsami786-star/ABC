from bs4 import BeautifulSoup

html_code=open('page.html').read()

soup=BeautifulSoup(html_code,'html.parser')

question=soup.findAll(class_='question')

for i in question:
    print(i.getText().strip())
