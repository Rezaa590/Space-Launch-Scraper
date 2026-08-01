import pandas as pd
import requests
import re
import time 
import schedule
import os
import smtplib
from email.message import EmailMessage
from dotenv import load_dotenv
from bs4 import BeautifulSoup

load_dotenv()

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_APP_PASSWORD = os.getenv("EMAIL_APP_PASSWORD")

## styling 
pd.set_option("display.max_columns", None)   # show all columns, don't truncate
pd.set_option("display.width", None)          # don't wrap/cut off based on terminal width
pd.set_option("display.max_colwidth", None)   # don't truncate long text within a cell


headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

def send_email():
    msg=EmailMessage()
    msg['Subject']="Falcon 9 Launches Data"
    msg['From']=EMAIL_ADDRESS
    msg['To']=EMAIL_ADDRESS
    msg.set_content(" The attached file is the latest Falcon 9 launches data from Ai automation projects.")

## attaching the file 
    with open("falcon9_launches.csv", "rb") as f:
        file_data = f.read()
        file_name = f.name
    msg.add_attachment(file_data, maintype="application", subtype="octet-stream", filename=file_name)

# sending the email                    
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login(EMAIL_ADDRESS, EMAIL_APP_PASSWORD)
        smtp.send_message(msg)
    print("Email sent successfully.")

    


def scrape_and_save():
    response = requests.get(
    "https://en.wikipedia.org/wiki/List_of_Falcon_9_and_Falcon_Heavy_launches",
    headers=headers)

    soup = BeautifulSoup(response.text, "html.parser")
    tables = soup.find_all("table", class_="wikitable")
    print(f"Found {len(tables)} tables")
    launches= []
# extracting the data from the table 1
# first_table= tables[0]
# rows = first_table.find_all("tr")
    
# we extract the data from each table 
    for table in tables:
        rows = table.find_all("tr")

# combining all the data from all 4 tables
        for row in rows:
                cells= row.find_all("td")
                if len(cells)<4:
                    continue
        
                launch_data={
                    "date" : cells[0].get_text(separator=" ", strip=True),
                    "rocket" : cells[1].get_text(separator=" ", strip=True),
                    "site" : cells[2].get_text(separator=" ", strip=True),
                    "payload" : cells[3].get_text(separator=" ", strip=True),
                }
                launches.append(launch_data)
    print(f"Collected {len(launches)} launches total")
    print(launches[0])  
    print(launches[-1])

    df = pd.DataFrame(launches)

    # clean spacing 
    df["date"] = df["date"].str.replace(r"\[\s*\d+\s*\]", "", regex=True)
    df["date"] = df["date"].str.strip()
    #print(df['date'].head(10))

    df['site']= df['site'].str.replace(' ,',',', regex= False)
    df["site"] = df["site"].str.replace("\u2011", "-", regex=False)   # fix the special dash character
    df["site"] = df["site"].str.replace(" - ", "-", regex=False)      # remove spaces around it
    #print(df['site'].head(10))

    df["rocket"] = df["rocket"].str.replace("\u2011", "-", regex=False)   
    df["rocket"] = df["rocket"].str.replace(" - ", "-", regex=False)      
    #print(df['rocket'].head(10))

    df['payload'] = df['payload'].str.replace(' :',':', regex= False)
    df['payload'] = df['payload'].str.replace(r"\[\s*\d+\s*\]", "", regex=True)
    df["payload"] = df["payload"].str.strip()
    df["payload"] = df["payload"].str.replace("\u2011", "-", regex=False)   
    df["payload"] = df["payload"].str.replace(" - ", "-", regex=False)      
    #print(df['payload'].head(5))
    print(df.shape)

    # after cleaning we save to csv file
    df.to_csv("falcon9_launches.csv", index=False)
    print("Saved to falcon9_launches.csv")

    send_email() 

scrape_and_save() # dont remove untill the final finshing steps


schedule.every().day.at('19:00').do(scrape_and_save)

print("Scheduler started")
while True:
    schedule.run_pending()
    time.sleep(60)



    