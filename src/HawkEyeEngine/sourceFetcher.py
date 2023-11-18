import requests
import random
import asyncio
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from fake_useragent import UserAgent
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
import json
from src.HawkEyeEngine.proxyList import List
# from abc import ABC

class SourceFetcher:

    driver = None

    def __init__(self):
        # print(f"Proxy set: {List.getProxy()}")
        print("Fetcher init complete")

    @classmethod
    async def proxy_init(self):
        # Get a proxy
        return SourceFetcher.get_proxy()
    
    @staticmethod
    def init():
        # Set up Chrome WebDriver with a random user-agent and a proxy
        chrome_options = Options()
        chrome_options.add_argument('--headless')
        chrome_options.add_argument('--disable-gpu')
        chrome_options.add_argument('--disable-extensions')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-software-rasterizer')
        chrome_options.add_argument('--disable-setuid-sandbox')

        chrome_options.add_argument(f'user-agent={UserAgent().random}')

        chrome_options.add_argument('--disable-extensions')
        chrome_options.add_argument('--disable-blink-features=AutomationControlled')
        chrome_options.add_argument('--disable-infobars')
        chrome_options.add_argument('--disable-web-security')

        chrome_options.add_argument('--ignore-certificate-errors')
        chrome_options.add_experimental_option("prefs", {"profile.default_content_setting_values.cookies": 2})
        # chrome_options.add_argument(f'--proxy-server={List.getProxy}')
        chrome_options.add_argument('--ignore-certificate-errors')

        # Use class name instead of self here.
        SourceFetcher.driver = webdriver.Chrome(options=chrome_options)

    @classmethod
    def measure_response_time(cls, proxy):
        try:
            start_time = datetime.now()
            response = requests.get('http://www.duckduckgo.com', proxies={'http': proxy, 'https': proxy}, timeout=3)
            end_time = datetime.now()
            response_time = (end_time - start_time).total_seconds()
            if proxy!=' ' or proxy!='':
                print(f"Got response from proxy: {proxy}")
                return proxy, response_time
            else:
                return None
        except requests.RequestException as e:
            # print("Broken proxy.")
            return None

    @classmethod
    def get_sorted_proxies(cls, proxy_list):
        print("Checking proxy.")
        with ThreadPoolExecutor() as executor:
            results = list(executor.map(cls.measure_response_time, proxy_list))

        # Filter out proxies that couldn't be connected
        valid_proxies = [result for result in results if result is not None]

        # Sort proxies based on response time
        sorted_proxies = sorted(valid_proxies, key=lambda x: x[1])
        sorted_proxies = [proxy for proxy, _ in sorted_proxies]
        return sorted_proxies

    @classmethod
    def get_proxy_list(cls):
        url = "https://www.proxy-list.download/api/v1/get?type=https"
        response = requests.get(url)
        proxy_list = response.text.split('\r\n')
        print("Proxies fetched!")
        return proxy_list

    @classmethod
    def get_proxy(self):
        print("Fetching proxies...")
        proxies = SourceFetcher.get_sorted_proxies(SourceFetcher.get_proxy_list())
        selectedProxy = random.choice(proxies)
        print(f"Selected Proxy: {selectedProxy}")
        List.setProxy(selectedProxy)

    @classmethod
    async def fetchFormNet(self, url):
        bLineMarkets = "https://www.thehindubusinessline.com/topic/markets/?service=recommendationfeed"
        bLineCurrentIssues = "https://www.thehindubusinessline.com/topic/current-issues/?service=recommendationfeed"
        bLineEconomy = "https://www.thehindubusinessline.com/topic/economy/?service=recommendationfeed"
        bLineNational = "https://www.thehindubusinessline.com/topic/national/?service=recommendationfeed"
        bLineGlobal = "https://www.thehindubusinessline.com/topic/international/?service=recommendationfeed"
        try:
            # Emulate random delays
            await asyncio.sleep(random.uniform(2, 5))

            # Navigate to the URL
            self.driver.get(url)
        
            # Content Filter
            if url == bLineMarkets:
                title = "return document.querySelectorAll('body');"
                titles = self.driver.execute_script(title)
                j:json = {}
                for t in titles: 
                    j = json.loads(t.text)
                    j['tag'] = 'Market'
                return(j)
            elif url == bLineCurrentIssues:
                title = "return document.querySelectorAll('body');"
                titles = self.driver.execute_script(title)
                j:json = {}
                for t in titles:    
                    j = json.loads(t.text)
                    j['tag'] = 'CurrentIssues'
                return(j)
            elif url == bLineEconomy:
                title = "return document.querySelectorAll('body');"
                titles = self.driver.execute_script(title)
                j:json = {}
                for t in titles:    
                    j = json.loads(t.text)
                    j['tag'] = 'Economy'
                return(j)
            elif url == bLineNational:
                title = "return document.querySelectorAll('body');"
                titles = self.driver.execute_script(title)
                j:json = {}
                for t in titles:    
                    j = json.loads(t.text)
                    j['tag'] = 'National'
                return(j)

            elif url == bLineGlobal:
                title = "return document.querySelectorAll('body');"
                titles = self.driver.execute_script(title)
                j:json = {}
                for t in titles:    
                    j = json.loads(t.text)
                    j['tag'] = 'International'
                return(j)
            else:
                return self.driver.page_source

        except Exception as e:
            self.kill()
            return(f"An error occurred at fetcher: {str(e)}")
        finally:
            # self.kill() might use this according to execution time
            print("Scrappe complete")


    async def bLineArticleScrapper(self, url):
        try:
            # Emulate random delays
            # await asyncio.sleep(random.uniform(2, 7))

            # Navigate to the URL
            self.driver.get(url)
            content = f"return document.querySelectorAll('p');"
            contents:list = self.driver.execute_script(content)
            finalList = []
            Article = ""
            i = 0
            r = 0
            for c in contents:
                if c.text == "COMMENTS":
                    r = 0
                if r == 1:
                    finalList.append(c.text)
                if c.text == "READ LATER":
                    r = 1    
                i = i+1
            else:
                for item in finalList:
                    Article = Article + item
                else:
                    return Article
        except Exception as e:
            self.kill()
            print(f"Fetcher error: {str(e)}")
            return None
        finally:
            # self.kill()
            print("bLine scrappe complete")
        
    @classmethod
    def kill(self):
        if self.driver:
                self.driver.delete_all_cookies()
                self.driver.quit()
                print("Sellinium Terminated.")
# Test
# if __name__ == "__main__":
#     url = "https://www.thehindubusinessline.com/topic/markets/?service=recommendationfeed"
#     fetcher = SourceFetcher()
#     j = asyncio.run(fetcher.scrape_website_selenium_with_proxy(url=url))
#     print(f"Articles: {j}")


# business line site handle
# lScript = "return document.querySelectorAll('.right-content');"
#                 links = driver.execute_script(lScript)
#                 Contents = []
#                 for c in links:
#                     if c.text!="":
#                         input_string = c.text
#                         data = input_string.replace('\n', ' ')
#                         Contents.append(data)
#                 print(f"Contents: {Contents}")

# Frontline current-issue handle
# subText = "return document.querySelectorAll('.sub-text');"
#                 title = "return document.querySelectorAll('.title');"
#                 titles = driver.execute_script(title)
#                 subTexts = driver.execute_script(subText)
#                 t = []
#                 st = []
#                 for c in titles:
#                     if c.text!="":
#                         input_string = c.text
#                         data = input_string.replace('\n', ' ')
#                         t.append(data)
#                 else:
#                     for a in subTexts:
#                         if a.text!="":
#                             input_string = a.text
#                             data = input_string.replace('\n', ' ')
#                             st.append(data)
#                     else:
#                         print(f"Sizes:\nt{len(t)}\nst:{len(st)}")
#                         final = []
#                         if len(t)>len(st):
#                             for i in range(len(st)):
#                                 final.append(t[i]+"\n"+st[i])
#                                 print(f">Appended:{i}")
#                         elif len(st)>len(t):
#                             for i in range(len(t)):
#                                 final.append(t[i]+"\n"+st[i])
#                                 print(f"<Appended:{i}")
#                         else:
#                             for i in range(len(t)):
#                                 final.append(t[i]+"\n"+st[i])
#                                 print(f"=Appended:{i}")
#                         for d in final:
#                             print(f"Data: {d}")