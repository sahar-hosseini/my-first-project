def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "خطا: تقسیم بر صفر مجاز نیست"
    return a / b

if __name__ == "__main__":
    print("ماشین‌حساب ساده پایتون")
    print("عملیات‌های ممکن: + , - , * , /")

    x = float(input("عدد اول: "))
    op = input("عملگر: ")
    y = float(input("عدد دوم: "))

    if op == "+":
        print("نتیجه:", add(x, y))
    elif op == "-":
        print("نتیجه:", subtract(x, y))
    elif op == "*":
        print("نتیجه:", multiply(x, y))
    elif op == "/":
        print("نتیجه:", divide(x, y))
    else:
        print("عملگر نامعتبر است")
