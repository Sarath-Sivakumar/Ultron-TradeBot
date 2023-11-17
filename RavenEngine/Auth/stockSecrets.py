import urllib.parse
from Auth.userModel import Model
from abc import ABC

class Secrets(ABC):
    #-Donot share--------------------------------
    key = "77bc97b6-2434-42f9-b3b5-d89168d18c6d"
    secret = "86ttd0p18r"
    #--------------------------------------------
    rUrl = urllib.parse.quote("https://127.0.0.1:5000/", safe="")
    uri = f"https://api-v2.upstox.com/login/authorization/dialog?response_type=code&client_id={key}&redirect_uri={rUrl}"
    rawUrl = "https://127.0.0.1:5000/"

    #-Token items------------------
    tUrl = 'https://api-v2.upstox.com/login/authorization/token'
    tHeaders = {
        'accept': 'application/json',
        'Api-Version': '2.0',
        'Content-Type': 'application/x-www-form-urlencoded'
    }
    #------------------------------

    logOutUrl = "https://api-v2.upstox.com/logout"

    logOutData={}
    logOutHeaders = {
    'Accept': 'application/json',
    'Api-Version': '2.0'
    }

    # Per Second
    requestLimit = 25

    iUrl = "https://api-v2.upstox.com/feed/market-data-feed"
    iHeaders = {}
    iData = {}
#----------------------------------------------------------------
# Historical data
    

    hData={}
    Hheaders = {
    'Accept': 'application/json',
    'Api-Version': '2.0'
    }
    @classmethod
    def getHistUrl(key:str, date:str):
        # 2023-11-09 date YYYY-MM-DD
        return f"https://api-v2.upstox.com/historical-candle/{key}/day/{date}"
    
    @classmethod
    def getHistData(cls):
        return cls.hData

    @classmethod
    def getHistHeader(cls):
        return cls.Hheaders
#----------------------------------------------------------------

    @classmethod
    def getLogOutUrl(cls):
        return cls.logOutUrl

    @classmethod
    def getLogOutData(cls):
        return cls.logOutData

    @classmethod
    def getLogOutHeader(cls):
        return cls.logOutHeaders

    @classmethod
    def getUri(cls):
        return cls.uri

    @classmethod
    def getTokenUrl(cls):
        return cls.tUrl

    @classmethod
    def getTokenHeader(cls):
        return cls.tHeaders
    
    @classmethod
    def getInstrumentUrl(cls):
        return cls.iUrl;

    @classmethod
    def getInstrumentHeaders(cls):
        return cls.iHeaders;

    @classmethod
    def getInstrumentData(cls):
        return cls.iData;

    @classmethod
    def getTokenData(cls):
        if(Model.getCode()!="Auth Code" or Model.getCode()!=""):
            return {
                    'code': Model.getCode(),
                    'client_id': cls.key,
                    'client_secret': cls.secret,
                    'redirect_uri': cls.rawUrl,
                    'grant_type': 'authorization_code'
                }
        else:
            return 0
        