import webbrowser

class WebPage:
    def __init__(self, title, url):
        self.title = title.lower()
        self.url = url
        self.prev = None
        self.next = None

class WebBrowser:
    def __init__(self):
        self.head = None
        self.current = None

    def open_current(self):
        print(f"Opening: {self.current.title.title()} ({self.current.url})")
        webbrowser.open(self.current.url)

    def go_to(self, title):
        title = title.lower()
        node = self.head
        while True:
            if node.title == title:
                self.current = node
                self.open_current()
                return
            node = node.next
            if node == self.head:
                print("Page not found!")
                return

    def next_page(self):
        self.current = self.current.next
        self.open_current()

    def prev_page(self):
        self.current = self.current.prev
        self.open_current()

    def show_all_pages(self):
        node = self.head
        while True:
            print(f"{node.title.title()} -> {node.url}")
            node = node.next
            if node == self.head:
                break



p1 = WebPage("Google", "https://www.google.com")
p2 = WebPage("YouTube", "https://www.youtube.com")
p3 = WebPage("Wikipedia", "https://www.wikipedia.org")
p4 = WebPage(" hello GitHub", "https://www.github.com")
p5 = WebPage("Reddit", "https://www.reddit.com")

p1.next, p1.prev = p2, p5
p2.next, p2.prev = p3, p1
p3.next, p3.prev = p4, p2
p4.next, p4.prev = p5, p3
p5.next, p5.prev = p1, p4

browser = WebBrowser()
browser.head = p1
browser.current = p1

print("Pages in the browser:")
browser.show_all_pages()

while True:
    cmd = input("\nEnter  the command (go <title> / next / prev / list / exit): ").strip().lower()

    if cmd.startswith("go "):
        title = cmd[3:].strip()
        browser.go_to(title)
    elif cmd == "next":
        browser.next_page()
    elif cmd == "prev":
        browser.prev_page()
    elif cmd == "list":
        browser.show_all_pages()
    elif cmd == "exit":
        print("Closing browser...")
        break
    else:
        print("Invalid command! Try again.")
