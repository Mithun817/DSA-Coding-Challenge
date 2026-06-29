class BrowserHistory:

    def __init__(self, homepage):
        self.back_stack = []
        self.forward_stack = []
        self.current = homepage

    def visit(self, url):
        self.back_stack.append(self.current)
        self.current = url
        self.forward_stack.clear()

    def back(self, steps):

        while steps > 0 and self.back_stack:
            self.forward_stack.append(self.current)
            self.current = self.back_stack.pop()
            steps -= 1

        return self.current

    def forward(self, steps):

        while steps > 0 and self.forward_stack:
            self.back_stack.append(self.current)
            self.current = self.forward_stack.pop()
            steps -= 1

        return self.current

    def display(self):
        print("Current Page:", self.current)


def main():

    browser = BrowserHistory("google.com")

    browser.visit("youtube.com")
    browser.visit("github.com")
    browser.visit("leetcode.com")

    browser.display()

    print("Back:", browser.back(1))
    browser.display()

    print("Back:", browser.back(1))
    browser.display()

    print("Forward:", browser.forward(1))
    browser.display()

    browser.visit("openai.com")
    browser.display()


if __name__ == "__main__":
    main()