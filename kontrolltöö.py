
import requests



respone = requests.get("https://dummyjson.com/users")

pikim_nimi=0
koige_pikem_kasutaja = None
admins=0
if respone.status_code == 200:
    data = respone.json()
    for kasutaja in data["users"]:
        #Leia, kui palju adminne
        print(kasutaja["role"])
        if kasutaja["role"]=="admin":
            admins +=1
        print(f"Adminne kokku: {admins}")
#kuva kasutajate nimed ja emailid

        #print(f"{kasutaja['firstName']} - {kasutaja['email']}")
       
#Filtreeri kasutajad, kelle age >30
    if kasutaja["age"] > 30:
            #print(f"{kasutaja['firstName']} - {kasutaja['email']} (vanus: {kasutaja['age']})")

#Leia kasutaja, kellel on kõige pikem nimi
            taisnimi= f"{kasutaja['firstName']}"

            if len(taisnimi) > pikim_nimi:
                pikim_nimi= len(taisnimi)
                koige_pikem_kasutaja = kasutaja
            if koige_pikem_kasutaja:
              #  print(f"Kõige pikem nimi on: {koige_pikem_kasutaja['firstName']}")
            #Leia, kui palju admine
        
           #print(f"{kasutaja['role']}")
                print(f"Adminne kokku: {admins}")