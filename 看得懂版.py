1# 看得懂版：只用「循环 + if + 列表」，对应你学过的 C 语言
# 列表 = C 里的数组，append = 往数组末尾放一个元素

# 一个本子，就是两个数组（像 C 里的 int hours[]）
names = []   # 存活动名字，names[0] 是第一个活动
hours = []   # 存时长，hours[0] 是第一个活动的时长

# while True = C 里的 while(1)，一直循环，除非遇到 break
while True:

    # 打印菜单，让用户选
    print("艾永祺的工作台：1 记一笔  2 看全部  3 算总时长  4 退出")
    choice = input("按几？")   # input = 等用户打字，读到的是文字

    # 按 1：记一笔
    if choice == "1":
        name = input("活动名：")
        h = input("几小时：")        # 输入的是文字 "4"
        h = float(h)                 # 转成数字 4.0，才能拿去加
        names.append(name)           # 往数组末尾加一个
        hours.append(h)
        print("记下了")

    # 按 2：看全部
    elif choice == "2":
        # range(len(names)) = 从 0 数到 数组长度-1，就是 C 的 for(i=0;i<n;i++)
        for i in range(len(names)):
            print(names[i], hours[i], "小时")

    # 按 3：算总和
    elif choice == "3":
        total = 0
        # 把 hours 数组里每个数依次取出来加到 total 上
        for h in hours:
            total = total + h
        print("一共", total, "小时")

    # 按 4：退出
    elif choice == "4":
        break                        # break = 跳出循环，程序结束
