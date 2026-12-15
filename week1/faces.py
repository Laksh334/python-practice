def main():
        text = input("enter the text ")
        print(covertertext(text))
def covertertext(text):
        text = text.replace(":)", "🙂")
        text = text.replace(":(", "🙁")
        return(text)
main()