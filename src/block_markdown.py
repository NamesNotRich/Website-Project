from enum import Enum
from htmlnode import HTMLNode, LeafNode, ParentNode
from inline_markdown import text_to_textnodes
from textnode import text_node_to_html_node, TextNode, TextType

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    ULIST = "unordered_list"
    OLIST = "ordered_list"

def markdown_to_blocks(markdown: str) -> list[str]:
    blocks = markdown.split("\n\n")
    filtered_blocks = []
    for block in blocks:
        if block == "":
            continue
        stripped_block = block.strip()
        filtered_blocks.append(stripped_block)
    return filtered_blocks

def block_to_block_type(block: str) -> BlockType:
    if block.startswith(("# ", "## ", "### ", "#### ", "##### ", "###### ")):
        return BlockType.HEADING
    lines = block.split("\n")
    if len(lines) >= 3 and lines[0].startswith("```") and lines[-1].startswith("```"):
        return BlockType.CODE
    if block.startswith(">"):
        for line in lines:
            if not line.startswith(">"):
                return BlockType.PARAGRAPH
        return BlockType.QUOTE
    if block.startswith("- "):
        for line in lines:
            if not line.startswith("- "):
                return BlockType.PARAGRAPH
        return BlockType.ULIST
    if block.startswith("1. "):
        count = 1
        for line in lines:
            if not line.startswith(f"{count}. "):
                return BlockType.PARAGRAPH
            count += 1
        return BlockType.OLIST
    return BlockType.PARAGRAPH

def markdown_to_html_node(markdown: str) -> ParentNode:
    blocks = markdown_to_blocks(markdown)
    nodes = []
    for block in blocks:
        block_type = block_to_block_type(block)
        match block_type:
            case BlockType.HEADING:
                count = 0
                while block[count] == "#":
                    count += 1
                node = ParentNode(f"h{count}", text_to_children(block[count +1: ]), None)
                nodes.append(node)
            case BlockType.QUOTE:
                lines = block.split("\n")
                cleaned =[]
                for line in lines:
                    cleaned.append(line.lstrip(">").strip())
                new_line = " ".join(cleaned)
                node = ParentNode("blockquote", text_to_children(new_line), None)
                nodes.append(node)
            case BlockType.PARAGRAPH:
                lines = block.split("\n")
                joined_block = " ".join(lines)
                node = ParentNode("p", text_to_children(joined_block), None)
                nodes.append(node)
            case BlockType.CODE:
                text = block[3:-3]
                text = text.lstrip("\n")
                text_node = TextNode(text, TextType.TEXT)
                inner_node = text_node_to_html_node(text_node)
                code = ParentNode("code", [inner_node], None)
                pre = ParentNode("pre", [code], None)
                nodes.append(pre)
            case BlockType.ULIST:
                lines = block.split("\n")
                li_nodes = []
                for line in lines:
                    text = line[2:]
                    children = text_to_children(text)
                    li_nodes.append(ParentNode("li", children, None))
                ul = ParentNode("ul",li_nodes, None)
                nodes.append(ul)
            case BlockType.OLIST:
                lines = block.split("\n")
                li_nodes = []
                for i, line in enumerate(lines):
                    marker = f"{i + 1}. "
                    text = line[len(marker):]
                    children = text_to_children(text)
                    li_nodes.append(ParentNode("li", children, None))
                ol = ParentNode("ol", li_nodes, None)
                nodes.append(ol)
    return ParentNode("div", nodes, None)


def text_to_children(text) -> list[HTMLNode]:
    text_nodes = text_to_textnodes(text)
    html_nodes = []
    for node in text_nodes:
        html_node = text_node_to_html_node(node)
        html_nodes.append(html_node)
    return html_nodes

