from textnode import TextNode, TextType

def main():
    node1 = TextNode("Hello, world!", TextType.PLAIN)
    node2 = TextNode("Hello, world!", TextType.PLAIN)
    print(node1 == node2)  # Should print True
    print(node1)  # Should print TextNode(text=Hello, world!, text_type=plain, url=None)

if __name__ == "__main__":
    main()