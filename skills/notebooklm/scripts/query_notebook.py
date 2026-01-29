import sys
import webbrowser

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 query_notebook.py <notebook_url>")
        sys.exit(1)

    url = sys.argv[1]
    print(f"Opening NotebookLM: {url}")
    webbrowser.open(url)
    print("Please interact with the notebook in the browser.")

if __name__ == "__main__":
    main()
