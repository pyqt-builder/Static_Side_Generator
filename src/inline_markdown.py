from textnode import TextNode, TextType
import re


def split_nodes_delimiter(old_nodes: list [TextNode], delimiter:str, text_type: TextType) -> list [TextNode]:
    new_nodes = []
    for node in old_nodes:
        if not node.text_type == TextType.TEXT:
            new_nodes.append(node)
            continue
        parts = node.text.split(delimiter)
        if not len(parts) % 2 == 1:
              raise Exception("Invalid Markdown: missing closing delimiter.")
         
        for i, part in enumerate(parts):
            if part =="":
                continue
            if i % 2 == 1:
                new_nodes.append(TextNode(part, text_type))
            else:
                 new_nodes.append(TextNode(part, TextType.TEXT))  
            
    return new_nodes

def extract_markdown_images(text):
    pattern = r"!\[([^\[\]]*)\]\(([^\(\)]*)\)"
    matches = re.findall(pattern, text)
    return matches

def extract_markdown_links(text):
    pattern =r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)"
    matches = re.findall(pattern, text)
    return matches

def split_nodes_images(old_nodes: list [TextNode]) -> list [TextNode]:
    new_nodes = []
    for node in old_nodes:
        if not node.text_type == TextType.TEXT:
            new_nodes.append(node)
            continue
        parts = extract_markdown_images(node.text)
        if not parts:
            new_nodes.append(node)
            continue
        last_index = 0
        for match in re.finditer(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", node.text):
            start, end = match.span()
            if start > last_index:
                new_nodes.append(TextNode(node.text[last_index:start], TextType.TEXT))
            alt_text, url = match.groups()
            new_nodes.append(TextNode(alt_text, TextType.IMAGE_ALT))
            new_nodes.append(TextNode(url, TextType.IMAGE_URL))
            last_index = end
        if last_index < len(node.text):
            new_nodes.append(TextNode(node.text[last_index:], TextType.TEXT))
    return new_nodes


def split_nodes_links(old_nodes: list [TextNode]) -> list [TextNode]:
    new_nodes = []                  
    for node in old_nodes:       
        if not node.text_type == TextType.TEXT: 
            new_nodes.append(node)
            continue
        parts = extract_markdown_links(node.text) 
        if not parts:
            new_nodes.append(node)
            continue
        last_index = 0
        for match in re.finditer(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", node.text):
            start, end = match.span()
            if start > last_index:
                new_nodes.append(TextNode(node.text[last_index:start], TextType.TEXT))
            link_text, url = match.groups()
            new_nodes.append(TextNode(link_text, TextType.LINK_TEXT))
            new_nodes.append(TextNode(url, TextType.LINK_URL))
            last_index = end
        if last_index < len(node.text):
            new_nodes.append(TextNode(node.text[last_index:], TextType.TEXT))
    return new_nodes


def text_to_textnodes(text:str) -> list[TextNode]:
    nodes = [TextNode(text, TextType.TEXT)]
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "*", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.Code_text)
    nodes = split_nodes_images(nodes)
    nodes = split_nodes_links(nodes)
    return nodes

def test_text_to_textnodes():
    text = "This is **bold** text, *italic* text, `code` text, ![alt](image_url) and [link](link_url)."
    nodes = text_to_textnodes(text)
    for node in nodes:
        print(node)

def test_text_to_textnodes_with_nested():
    text = "This is **bold and *italic* text** with `code` and ![alt](image_url) and [link](link_url)."
    nodes = text_to_textnodes(text)
    for node in nodes:
        print(node)

def test_text_to_textnodes_with_unmatched_delimiters():
    text = "This is **bold and *italic* text with unmatched delimiters."
    try:
        nodes = text_to_textnodes(text)
        for node in nodes:
            print(node)
    except Exception as e:
        print(f"Error: {e}")

def test_text_to_textnodes_with_multiple_links_and_images():
    text = "This is a [link1](url1) and ![image1](img_url1), and another [link2](url2) and ![image2](img_url2)."
    nodes = text_to_textnodes(text)
    for node in nodes:
        print(node)

def test_text_to_textnodes_with_no_markdown():
    text = "This is a plain text with no markdown."
    nodes = text_to_textnodes(text)
    for node in nodes:
        print(node)

def test_text_to_textnodes_with_multiple_formats():
    text = "This is **bold**, *italic*, `code`, ![alt](image_url), and [link](link_url) all in one."
    nodes = text_to_textnodes(text)
    for node in nodes:
        print(node)