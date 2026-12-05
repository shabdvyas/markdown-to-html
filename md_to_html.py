"""Markdown to HTML — by Shabd Vyas. Needs: pip install markdown"""
import sys

def convert(md_path, html_path):
    try:
        import markdown
    except ImportError:
        print("Install first: pip install markdown"); return
    html = markdown.markdown(open(md_path, encoding="utf-8").read())
    open(html_path, "w", encoding="utf-8").write(html)
    print("Saved:", html_path)

if __name__ == "__main__":
    if len(sys.argv) >= 3:
        convert(sys.argv[1], sys.argv[2])
    else:
        print("Usage: python md_to_html.py input.md output.html")
