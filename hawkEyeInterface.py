import HawkEyeEngine.liveNewsFetcher as fetcher
import asyncio

class hawkEyeInterface:

    liveNews = None
    
    def __init__(self):
        hawkEyeInterface.liveNews = fetcher.liveNewsFetcher()

    async def fetch(self):
        return await self.liveNews.bLine()
    
    def terminate():
        hawkEyeInterface.liveNews.terminate()
    
# engine = hawkEyeInterface()
# result = asyncio.run(engine.fetch())
# print(f"Result: {result} Length:{len(result)}")

# Execution time: 20.5 mins (5G - Almost)