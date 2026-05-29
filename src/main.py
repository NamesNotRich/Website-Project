from textnode import TextType, TextNode



def main():
    dummy = TextNode("This should be bold", TextType.BOLD_TEXT, "https://www.boot.dev")
    print(dummy)

main()
