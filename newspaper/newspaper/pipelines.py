# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter


class NewspaperPipeline:
    def __init__(self):
        import pymysql
        self.con = pymysql.connect(user='root',password='root',host='localhost',port=3306,database='pro_data',charset='utf8')
        self.cur = self.con.cursor()
        sql1='create table if not exists 新闻摘要热评(id int primary key auto_increment,标题 varchar(255) unique,评论数量 int,热评 varchar(255),点赞数 int,IP地址 varchar(255))'
        self.cur.execute(sql1)

    def process_item(self, item, spider):
        sql2 = f'insert ignore into 新闻摘要热评 values(NULL,%s,%s,%s,%s,%s)'
        self.cur.execute(sql2,(
                        item['title'],
                        item['cn'],
                        item['hc'],
                        item['tn'],
                        item['loc']
                        ))
        self.con.commit()
        return item

    def close_spider(self, spider):
        self.cur.close()
        self.con.close()