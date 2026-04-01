# tools/browser.py
from playwright.sync_api import sync_playwright

class BrowserTool:
    def __init__(self):
        self.p = sync_playwright().start()
        self.browser = self.p.chromium.launch(headless=False)
        self.page = self.browser.new_page()

    def go(self, url):
        self.page.goto(url)

    def click(self, selector):
        self.page.click(selector)

    def type(self, selector, text):
        self.page.fill(selector, text)

    def get_text(self):
        return self.page.content()
    
    # tools/browser.py
    def get_dom(self):
        return self.page.content()
    
    # tools/browser.py

    # tools/browser.py

    def observe(self):
        return self.page.evaluate("""
    () => {
        return {
            url: window.location.href,
            title: document.title,

            inputs: Array.from(document.querySelectorAll('input')).map(el => ({
                placeholder: el.placeholder || "",
                type: el.type || "",
                name: el.name || "",
                id: el.id || ""
            })),

            buttons: Array.from(document.querySelectorAll('button')).map(b => ({
                text: b.innerText || ""
            }))
        }
    }
    """)

    def get_form_elements(self):
        return self.page.evaluate("""
        () => {
            const inputs = Array.from(document.querySelectorAll('input, textarea, select'));

            return inputs.map(el => ({
                tag: el.tagName,
                type: el.type || null,
                name: el.name || null,
                placeholder: el.placeholder || null,
                id: el.id || null,
                aria: el.getAttribute("aria-label") || null
            }));
        }
        """)