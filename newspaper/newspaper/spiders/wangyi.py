import scrapy


class WangyiSpider(scrapy.Spider):
    name = "wangyi"
    # allowed_domains = ["news.163.com"]
    start_urls = ["https://news.163.com/domestic/"]

    def parse(self, response):
        divs = response.xpath('.//div[@class="ndi_main"]/div')
        for div in divs:
            title = div.xpath('.//div[@class="news_title"]//a//text()').get()
            cn = div.xpath('.//span[@class="post_recommend_tie_icon icons"]//text()').get()
            href = div.xpath('.//div[@class="share-join clearfix"]/a/@href').get()
            hid = href.split('/')[-1].replace('.html','')
            curl = f'https://comment.api.163.com/api/v1/products/a2869674571f77b5a0867c3d71db5856/threads/{hid}/comments/hotList?ibc=newspc&limit=5&callback=jsonp_666'
            yield scrapy.Request(url=curl,callback=self.hot_comm,meta={'title':title,'cn':cn})


    def hot_comm(self, response):
        import re
        import json
        title = response.meta.get('title')
        cn = response.meta.get('cn')
        hc = ''
        tn = -1
        loc = ''
        res = re.search(r'\((.*)\)', response.text, re.S)
        re1 = json.loads(res.group(1))
        re2 = re1["comments"]
        for i in re2:
            id = re2[i]["user"]["userId"]
            location = re2[i]["user"]["location"]
            comments = re2[i]["content"]
            votes = re2[i]["vote"]
            if votes > tn:
                tn = votes
                hc = f'"{id}":{comments}"'
                loc = location
                item = ({
                    'title':title,
                    'cn':cn,
                    'hc':hc,
                    'tn':tn,
                    'loc':loc,
                })
        print(title,cn,hc,tn,loc)
        yield item