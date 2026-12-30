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

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue
        original_text = old_node.text
        images = extract_markdown_images(original_text)
        if len(images) == 0:
            new_nodes.append(old_node)
            continue
        for image in images:
            sections = original_text.split(f"![{image[0]}]({image[1]})", 1)
            if len(sections) != 2:
                raise ValueError("invalid markdown, image section not closed")
            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
            new_nodes.append(
                TextNode(
                    image[0],
                    TextType.IMAGE,
                    image[1],
                )
            )
            original_text = sections[1]
        if original_text != "":
            new_nodes.append(TextNode(original_text, TextType.TEXT))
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
            new_nodes.append(TextNode(link_text, TextType.LINK, url=url))
            last_index = end
        if last_index < len(node.text):
            new_nodes.append(TextNode(node.text[last_index:], TextType.TEXT))
    return new_nodes


def text_to_textnodes(text:str) -> list[TextNode]:
    nodes = [TextNode(text, TextType.TEXT)]
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "*", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.Code_text)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_links(nodes)
    return nodes



