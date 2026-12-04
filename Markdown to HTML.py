#69th github project --> Markdown to HTML
print('----------Markdown to HTML----------')
import re


def parse_markdown(md_text):
    lines = md_text.split('\n')
    html_lines = []

    for line in lines:
        line = line.strip()
        if not line:
            continue

        heading = re.match(r'^(#{1,6})\s+(.*)', line)
        if heading:
            level = len(heading.group(1))
            text = heading.group(2)
            html_lines.append(f"<h{level}>{text}</h{level}>")
            continue

        line = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', line)
        line = re.sub(r'\*(.*?)\*', r'<em>\1</em>', line)
        line = re.sub(r'`(.*?)`', r'<code>\1</code>', line)
        line = re.sub(r'\[(.*?)\]\((.*?)\)', r'<a href="\2">\1</a>', line)

        html_lines.append(f"<p>{line}</p>")

    return '\n'.join(html_lines)


def main():
    print("MARKDOWN TO HTML")

    filename = input("Enter a .md file name: ").strip()
    if not filename.endswith(".md"):
        filename += ".md"

    try:
        with open(filename, "r", encoding="utf-8") as f:
            md_text = f.read()
    except FileNotFoundError:
        print(f"Error: Could not find '{filename}'.")
        return

    html_text = parse_markdown(md_text)
    
    out_file = filename.replace(".md", ".html")
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(html_text)

    print(f"Successfully converted to '{out_file}'.")


main()