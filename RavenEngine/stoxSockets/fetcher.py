from abc import ABC
import requests
import pandas as pd
import gzip
from Auth.stockSecrets import Secrets
from io import BytesIO

class instruments(ABC):

    file_path = "stoxAPI/instruments/allInstruments.csv"
    complete_url = "https://assets.upstox.com/market-quote/instruments/exchange/complete.csv.gz"
    nse_url = "https://assets.upstox.com/market-quote/instruments/exchange/NSE.csv.gz"
    bse_url = "https://assets.upstox.com/market-quote/instruments/exchange/BSE.csv.gz"
    mcx_url = "https://assets.upstox.com/market-quote/instruments/exchange/MCX.csv.gz"
    url = ""

    keys = []

    # Refresh around 6AM
    @classmethod
    def fetchAllInstruments(cls):
        cls.keys.clear()
        # cls.fetcher(csv_url= cls.complete_url)
        # Not needed when calling complete
        # cls.fetcher(csv_url= cls.nse_url)
        # cls.fetcher(csv_url= cls.bse_url)
        cls.fetcher(csv_url= cls.mcx_url)
    
    @classmethod
    def fetcher(cls, csv_url:str):
        try:
            if(csv_url==cls.complete_url):
                print(f"Fetching instruments from: Complete")
            elif(csv_url == cls.nse_url):
                print(f"Fetching instruments from: NSE")
            elif(csv_url == cls.bse_url):
                print(f"Fetching instruments from: BSE")
            elif(csv_url == cls.mcx_url):
                print(f"Fetching instruments from: MCX")
            else:
                ValueError()
            # Send an HTTP GET request to the URL
            response = requests.get(csv_url)
            
            # Check if the request was successful (status code 200)
            if response.status_code == 200:
                # Create a BytesIO object from the content of the response
                gzip_content = BytesIO(response.content)
                
                # Decompress the Gzipped content and read it as a CSV using pandas
                with gzip.GzipFile(fileobj=gzip_content) as gz:
                    df = pd.read_csv(gz, low_memory= False)
                instrument_keys = df["instrument_key"].tolist()
        
                # Print the extracted instrument keys
                for key in instrument_keys:
                    if(key not in cls.keys):
                        cls.keys.append(key)
                    else:
                        print(f"{key} already in list.")
            else:
                print(f"Failed to download the file. Status code: {response.status_code}")
        except Exception as e:
            print(f"An error occurred: {e}")

    @classmethod
    def getHistoricalData(key:str, date:str):
        response = requests.request("GET", Secrets.getHistUrl(key, date),
                                     headers=Secrets.getHistHeader(), data=Secrets.getHistData())
        print(response.text)

    @classmethod
    def getKeys(cls):
        return cls.keys
    
    @classmethod
    def getAllHistoricalData():
        pass

instruments.fetchAllInstruments()
# print(len(instruments.getKeys()))
for key in instruments.getKeys():
    print(f"{key}\n")