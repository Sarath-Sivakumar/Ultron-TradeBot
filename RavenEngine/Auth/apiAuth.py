from Auth.stockSecrets import Secrets
from Auth.userModel import Model
import requests
import webbrowser

class apiAuth():

    result = "Nothing to show here..."

    def __init__(self):
        super().__init__()


def login():
    webbrowser.open(Secrets.getUri())

def logout():
    response = requests.request("DELETE", Secrets.getLogOutUrl,
                                 headers=Secrets.getLogOutHeader(), data=Secrets.getLogOutData())
    apiAuth.result = response.text

def codeGetter():
    return Model.getCode()

def tokenGetter():
    return Model.getToken()

def codeSetter(c):
    Model.setCode(c)
    print(f"Code set to: {codeGetter()}")

def tokenSetter(c):
    Model.setToken(c)
    print(f"Token set to: {tokenGetter()}")

def getToken():
    response = requests.post(Secrets.getTokenUrl(), headers=Secrets.getTokenHeader(), data=Secrets.getTokenData())
    json_response = response.json()
    Model.setToken(json_response['access_token'])
    apiAuth.result = f"Access token set to: {Model.getToken()}"
    print(f"Token set to: {tokenGetter()}")

def getInstruments():
    response = requests.request("GET", Secrets.iUrl, headers=Secrets.iHeaders, data=Secrets.iData)
    apiAuth.result = response.text

def getResult():
    return apiAuth.result