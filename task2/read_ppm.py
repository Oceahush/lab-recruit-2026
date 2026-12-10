# 第一步：把 tiny.ppm 的像素读出来
f = open("tiny.ppm", "rb")       # rb 表示按二进制方式读，图片不是文本
data = f.read()                   # 一次性把整个文件读成一串字节
f.close()                         # 用完关文件，是规矩

print("文件总字节数:", len(data))
print("头部:", data[:11])         # 前 11 个字节是头部：P6、2 2、255

pixels = data[11:]                # 剩下的就是像素数据
print("像素字节数:", len(pixels))

for i in range(0, len(pixels), 3):   # 每 3 个字节是一组（红、绿、蓝）
    r = pixels[i]
    g = pixels[i + 1]
    b = pixels[i + 2]
    print("像素", i // 3, ":", r, g, b)