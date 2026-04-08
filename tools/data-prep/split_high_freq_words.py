#输出高频词
#按行读取文件 单词2.txt
with open('高频词.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()
    for line in lines:
        word = line.split(" ")[0].split(".")[1]
        print(word+" ", end="")