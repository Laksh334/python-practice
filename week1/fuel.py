def main():
    percent = get_function()
    if percent <= 1:
        print("E")
    elif percent >= 99:
        print("F")
    else:
        print(f"{percent}%")
def get_function():
    while True:
        try:
            x,y = input("Enter a fraction: ").split("/")
            x = int(x)
            y = int(y)
            if x > y:
                continue
            return round(x / y * 100)
        except (ValueError, ZeroDivisionError):
            pass
main()