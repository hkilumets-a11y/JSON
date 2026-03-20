import json
from urllib import response
import requests

yl="arved"
url= f"https://metshein.com/kordamine/json/arved.json"
response= requests.get(url)
#print(response)

#kategooriad= []
makstud_arved=0
maksmata_arved=0


if response.status_code == 200:
    data=response.json()
    #print(data['arved'][0]['nimi'])
    for arve in data['arved']:
        #print(arve['makstud'])
        if arve['makstud']:
            makstud_arved+=1
        else:
            maksmata_arved+=1

        #if arved['kategooria'] not in kategooriad:
            #kategooriad.append(arved['kategooria'])
else:
    print(response.status_code)
print(makstud_arved)
print(maksmata_arved)
#print(len(kategooriad))