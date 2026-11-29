import jieba
from wordcloud import WordCloud
f = open ("党的二十大报告.txt","r",encoding = "UTF-8")
article_text = f.read()
f.close()
article = jieba.cut(article_text)
dic = {}
for word in article:
    if word not in dic:
        dic[word] = 1
    else:
        dic[word] += 1
    high_freq = {k: v for k, v in dic.items() if v >= 100}
    cloud_text = "".join(high_freq.keys())
    wc = WordCloud(
        font_path="C:/Windows/Fonts/simhei.ttf",
        width = 800,
        height = 600,
        background_color="white",
    )
    wc.generate(cloud_text)
    wc.to_file("wordcloud.png")
    print("finish")