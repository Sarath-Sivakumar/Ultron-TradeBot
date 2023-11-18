from src.HawkEyeEngine.sourceFetcher import SourceFetcher
from src.HawkEyeEngine.analyzer import Analyzer
import json

class liveNewsFetcher():

    bLineMarkets = "https://www.thehindubusinessline.com/topic/markets/?service=recommendationfeed"
    bLineEconomy = "https://www.thehindubusinessline.com/topic/economy/?service=recommendationfeed"
    bLineNational = "https://www.thehindubusinessline.com/topic/national/?service=recommendationfeed"
    bLineGlobal = "https://www.thehindubusinessline.com/topic/international/?service=recommendationfeed"
    bLineCurrentIssues = "https://www.thehindubusinessline.com/topic/current-issues/?service=recommendationfeed"

    fetcher = None
    sentiment = None
    summary = None

    marketsj:json = {}
    currentj:json = {}
    economyj:json = {}
    nationalj:json = {}
    globalj:json = {}

    finalMJs:list = []
    finalCJs:list = []
    finalEJs:list = []
    finalNJs:list = []
    finalGJs:list = []

    rList = []

    def __init__(self):
        liveNewsFetcher.analyzer = Analyzer()
        liveNewsFetcher.fetcher = SourceFetcher()
        liveNewsFetcher.fetcher.init()

    async def bLine(self):
        # Raw data
        await self.fetchRawData()
        # Filtered data
        await self.filterData()
   
        i = 0
        while i==0:
            if self.finalEJs and self.finalCJs and self.finalGJs and self.finalMJs and self.finalNJs:
                self.terminate()
                i = 1
                return self.rList
            # else:
            #     asyncio.sleep(2)

    def setter(self):
        self.rList.extend(self.finalMJs)
        self.rList.extend(self.finalCJs)
        self.rList.extend(self.finalEJs)
        self.rList.extend(self.finalNJs)
        self.rList.extend(self.finalGJs)
    
    async def fetchRawData(self):
        print("Fetching raw data")
        self.marketsj:json = await self.fetcher.fetchFormNet(self.bLineMarkets)
        self.currentj:json = await self.fetcher.fetchFormNet(self.bLineCurrentIssues)
        self.economyj:json = await self.fetcher.fetchFormNet(self.bLineEconomy)
        self.nationalj:json = await self.fetcher.fetchFormNet(self.bLineNational)
        self.globalj:json = await self.fetcher.fetchFormNet(self.bLineGlobal)
        print("Raw data fetch complete")
    
    async def filterData(self):
        print("Filtering raw data")
        self.finalMJs:list = await self.filter(self.marketsj)
        self.finalCJs:list = await self.filter(self.currentj)
        self.finalEJs:list = await self.filter(self.economyj)
        self.finalNJs:list = await self.filter(self.nationalj)
        self.finalGJs:list = await self.filter(self.globalj)
        print("Data filter complete")
        self.setter()

    def terminate(self):
        # Kills sellinium
        self.fetcher.kill()
        self.marketsj:json = {}
        self.currentj:json = {}
        self.economyj:json = {}
        self.nationalj:json = {}
        self.globalj:json = {}
        self.finalMJs:list = []
        self.finalCJs:list = []
        self.finalEJs:list = []
        self.finalNJs:list = []
        self.finalGJs:list = []
        
    async def filter(self, articles):
        finalJs:list = []
        tag = articles['tag']
        for j in articles['articles']:
            finalJs.append(await self.jsonCleaner(J=j, tag= tag))
        else:
            return finalJs

    @classmethod
    async def jsonCleaner(self,J, tag):
        article = J
        finalJson:json = {}
        date:str = article['publishedDate']
        finalJson['publishedDate'] = date.split(" ")[0] # "2023-11-17 21:41:02" to "2023-11-17"
        finalJson['title'] = article['title']
        finalJson['tag'] = tag
        print(f"Fetching Article at:{article['url']}")
        data = await self.fetcher.bLineArticleScrapper(article['url'])
        if data!=None:
            finalJson['article'] = data
            sentiments = await self.analyzer.analyze(data)
            finalJson['sentiment'] = sentiments
            print("Article fetch complete.")
        else:
            finalJson['article'] = article['leadText']
            print("Article fetch failed.")

        return finalJson