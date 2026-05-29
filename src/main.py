from textnode import TextType, TextNode


def main() -> None:
    node = TextNode("This should be bold", TextType.BOLD, "https://www.boot.dev")
    print(node)

main()
