from abc import ABC

class Model(ABC):

    saveList = ["",""]

    @classmethod
    def getCode(cls):
        return cls.saveList[0]
    
    @classmethod
    def getToken(cls):
        return cls.saveList[1]
    
    @classmethod
    def setCode(cls, code):
        cls.saveList[0] = code

    @classmethod
    def setToken(cls, token):
       cls.saveList[1] = token