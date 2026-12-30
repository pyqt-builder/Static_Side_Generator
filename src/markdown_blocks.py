from htmlnode import LeafNode, ParentNode
from inline_markdown import text_to_textnodes
from textnode import BlockType, TextNode, TextType, text_node_to_html_node


def markdown_to_blocks(markdown):
    blocks = []
    current_block = []

    for line in markdown.splitlines():
        if line.strip() == "":
            if current_block:
                blocks.append("\n".join(current_block).strip())
                current_block = []
        else:
            current_block.append(line)

    if current_block:
        blocks.append("\n".join(current_block).strip())

    return blocks


def block_to_block_type(markdown_block):
    if markdown_block.startswith(("# ", "## ", "### ", "#### ", "##### ", "###### ")):
        return BlockType.HEADING
    if markdown_block.startswith("```\n") and markdown_block.endswith("```"):
        return BlockType.CODE

    lines = markdown_block.splitlines()
    if all(line.startswith(">") for line in lines):
        return BlockType.QUOTE
    if all(line.startswith("- ") for line in lines):
        return BlockType.UNORDERED_LIST
    if all(line.startswith(f"{index}. ") for index, line in enumerate(lines, start=1)):
        return BlockType.ORDERED_LIST
    return BlockType.PARAGRAPH


def text_to_children(text):
    return [text_node_to_html_node(node) for node in text_to_textnodes(text)]


def _heading_node(block):
    level = len(block) - len(block.lstrip("#"))
    return ParentNode(f"h{level}", text_to_children(block[level + 1:]))


def _list_node(block, ordered=False):
    items = []
    for line in block.splitlines():
        item_text = line[3:] if ordered else line[2:]
        items.append(ParentNode("li", text_to_children(item_text)))
    return ParentNode("ol" if ordered else "ul", items)


def markdown_to_html_node(markdown):
    block_nodes = []

    for block in markdown_to_blocks(markdown):
        block_type = block_to_block_type(block)

        if block_type == BlockType.HEADING:
            block_nodes.append(_heading_node(block))
        elif block_type == BlockType.CODE:
            code = block.removeprefix("```\n").removesuffix("```")
            block_nodes.append(ParentNode("pre", [text_node_to_html_node(TextNode(code, TextType.TEXT))]))
        elif block_type == BlockType.QUOTE:
            quote_text = "\n".join(line[1:].lstrip() for line in block.splitlines())
            block_nodes.append(ParentNode("blockquote", text_to_children(quote_text)))
        elif block_type == BlockType.UNORDERED_LIST:
            block_nodes.append(_list_node(block))
        elif block_type == BlockType.ORDERED_LIST:
            block_nodes.append(_list_node(block, ordered=True))
        else:
            block_nodes.append(ParentNode("p", text_to_children(block)))

    return ParentNode("div", block_nodes)
