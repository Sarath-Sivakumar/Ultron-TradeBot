import sqlite3

class DB:
    # Internal vars-----------
    conn = None
    cursor = None
    #-------------------------

    # Table names-------------
    news = 'news'
    #-------------------------

    # Table var names---------
    pubDate = 'publishedDate'
    title = 'title'
    tag = 'tag'
    article = 'article'
    sentiment = 'sentiment'
    #-------------------------

    def __init__(self):
        DB.conn = sqlite3.connect('stocky.db')
        DB.cursor = DB.conn.cursor()
        DB.checkNewsTable()

# Table create---------------------------------------------------

    def checkNewsTable(self):
        # publishedDate, title, tag, article, sentiment
        self.cursor.execute(f'''
            CREATE TABLE IF NOT EXISTS {self.news} (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                {self.pubDate} TEXT NOT NULL,
                {self.title} TEXT NOT NULL,
                {self.tag} TEXT NOT NULL,
                {self.article} TEXT NOT NULL,
                {self.sentiment} REAL
            )
        ''')

#-----------------------------------------------------------------
# Insert into-----------------------------------------------------

    def putNews(self,newsList:list):
        for article in newsList:
            t = article['title']
            senti = article['sentiment']

            count = self.redundancyCheck(tableName=self.news, checkItem1=t,checkItem2=senti,
                                checkItemName1=self.title, checkItemName2=self.sentiment)
            if count == 0:
                self.cursor.executemany(f'''INSERT OR IGNORE INTO {self.news} ({self.pubDate}, {self.title},
                                    {self.tag}, {self.article}, {self.sentiment}) VALUES (?, ?, ?, ?, ?)''', newsList)
        self.conn.commit()

#------------------------------------------------------------------
# Fetch from-------------------------------------------------------

    def getNewsByDate(self, date):
        # YYYY-MM-DD format
        return self.filterFetch(tableName=self.news, itemName=self.pubDate, filterData= date)

    def getAllNews(self):
            self.cursor.execute(f'SELECT * FROM {self.news}')
            return self.cursor.fetchall()
    
#------------------------------------------------------------------
# Utils------------------------------------------------------------
    @staticmethod
    def filterFetch(self, tableName, itemName, filterData):
        self.cursor.execute(f'SELECT * FROM {tableName} WHERE {itemName} = ?', (filterData))
        return self.cursor.fetchall()

    def redundancyCheck(self, tableName, checkItemName1, checkItemName2, checkItem1, checkItem2):
        # Check if the row already exists
        self.cursor.execute(f'''SELECT COUNT(*) FROM {tableName} WHERE {checkItemName1} = ?
                                AND {checkItemName2} = ?''', (checkItem1, checkItem2))
        return(self.cursor.fetchone()[0])

    def killDB(self):
        self.conn.commit()
        self.cursor.close()
        self.conn.close()
    