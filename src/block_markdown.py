def markdown_to_blocks(markdown: str) -> list[str]:
    blocks = markdown.split("\n\n")
    filtered_blocks = []
    for block in blocks:
        if block == "":
            continue
        stripped_block = block.strip()
        filtered_blocks.append(stripped_block)
    return filtered_blocks
