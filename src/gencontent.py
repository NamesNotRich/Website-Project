import os

from block_markdown import markdown_to_html_node


def extract_title(markdown):
    lines = markdown.split("\n")
    for line in lines:
        if line.startswith("# "):
            return line[2:]
    raise Exception("invalid markdown")

def generate_page(from_path: str, template_path: str, dest_path: str, basepath: str) -> None:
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
        template_content = template_content.replace('href="/', f'href="{basepath}')
        template_content = template_content.replace('src="/', f'src="{basepath}')
        f.write(template_content)

def generate_pages_recursive(dir_path_content: str, template_path: str, dest_dir_path: str, basepath: str) -> None:
    for item in os.listdir(dir_path_content):
        content_full_path = os.path.join(dir_path_content, item)
        dest_full_path = os.path.join(dest_dir_path, item)
        if os.path.isfile(content_full_path):
            if content_full_path.endswith(".md"):
                new_path = dest_full_path.removesuffix(".md") + ".html"
                generate_page(content_full_path, template_path, new_path, basepath)
        elif os.path.isdir(content_full_path):
            os.makedirs(dest_full_path, exist_ok=True)
            generate_pages_recursive(content_full_path, template_path, dest_full_path, basepath)
