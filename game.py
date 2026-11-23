import random

age = random.randint(1, 100)

print("猜年龄小游戏：年龄在 1 到 100 岁之间")

while True:
    try:
        guess = int(input("请输入你猜的年龄："))

        if guess > age:
            print("猜大了！")
        elif guess < age:
            print("猜小了！")
        else:
            print("恭喜你，猜对了！答案就是 {age} 岁。")
            break
    except ValueError:
        print("请输入有效的整数。")
        