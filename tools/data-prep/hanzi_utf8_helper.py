# 假设有一个包含中文字符的字符串
s = "你好abc"

# 使用encode()方法输出UTF-8编码
utf8_encoded = s.encode('utf-8')


# 输出为0xXX形式
print(''.join(['0x{:02x},'.format(b) for b in utf8_encoded]))
