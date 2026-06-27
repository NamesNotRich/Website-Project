import os

from block_markdown import markdown_to_html_node
from htmlnode import HTMLNode, ParentNode, LeafNode


def extract_title(markdown):
    lines = markdown.split("\n")
    for line in lines:
        if line.startswith("# "):
            return line[2:]
    raise Exception("invalid markdown")

def generate_page(from_path, template_path, dest_path):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    with open(from_path) as f:
        md_content = f.read()

    with open(template_path) as f:
        template_content = f.read()

    html_node = markdown_to_html_node(md_content)
    title = extract_title(md_content)
    html_str = html_node.to_html()
    os.makedirs(os.path.dirname(dest_path), exist_ok=True)

    with open(dest_path,"w") as f:
        template_content = template_content.replace("{{ Title }}", title)
        template_content = template_content.replace("{{ Content }}", html_str)
        f.write(template_content)
