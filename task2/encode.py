# 第三步：编码器加 d 写法，宽高从头部自己读
f = open("differences_small.ppm", "rb")
magic = f.readline()      # 第一行：P6，读一行，书签就往后挪一行
size = f.readline()       # 第二行：宽 高
maxval = f.readline()     # 第三行：255
pixels = f.read()         # 剩下的全是像素
f.close()

width, height = size.split()   # "12 10" 拆成两个词
width = int(width)
height = int(height)

print("宽:", width, "高:", height, "像素字节数:", len(pixels))

out = open("output.okti", "w")
out.write("okti\n")
out.write(str(width) + " " + str(height) + "\n")

prev_r = 0    # 上一个像素，开始是黑色
prev_g = 0
prev_b = 0
count_d = 0
count_p = 0

for k in range(0, len(pixels), 3):
    r = pixels[k]
    g = pixels[k + 1]
    b = pixels[k + 2]
    dr = r - prev_r    # 这个像素和上一个差多少
    dg = g - prev_g
    db = b - prev_b
    if -8 <= dr <= 7 and -8 <= dg <= 7 and -8 <= db <= 7:
        # 三个差都在 -8 到 7 之间，就只写差
        line = "d" + format(dr + 8, "01x") + format(dg + 8, "01x") + format(db + 8, "01x")
        count_d = count_d + 1
    else:
        # 差太大写不下，就写完整颜色
        line = "p" + format(r, "02x") + format(g, "02x") + format(b, "02x")
        count_p = count_p + 1
    out.write(line + "\n")
    prev_r = r
    prev_g = g
    prev_b = b

out.close()
print("写好了，一共", width * height, "个像素：d 写了", count_d, "个，p 写了", count_p, "个")
