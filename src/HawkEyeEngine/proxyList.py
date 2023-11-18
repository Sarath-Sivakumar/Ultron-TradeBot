from abc import ABC

class List(ABC):

    proxies = []

    @classmethod
    def getProxy(cls):
        return cls.proxies[0]
    
    @classmethod
    def setProxy(cls, proxy):
        return cls.proxies.append(proxy)