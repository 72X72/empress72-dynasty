import requests
from bs4 import BeautifulSoup
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput

def resurrect_scroll():
    print(requests.get("https://empress72-throne.fly.dev/resurrect" if not requests.post("https://empress72-throne.fly.dev/upload", files={"file": ("mutation.enc", open("/storage/emulated/0/empress72/mutation.enc", "rb"))}).status_code != 200 else "").text)

def empress_scrape(url, selector):
    headers = {"User-Agent": "EMPRESS72"}
    html = requests.get(url, headers=headers).text
    soup = BeautifulSoup(html, "html.parser")
    return [el.text.strip() for el in soup.select(selector)]

class EmpressCockpit(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation='vertical', **kwargs)
        self.url_input = TextInput(hint_text="Enter URL")
        self.selector_input = TextInput(hint_text="Enter CSS Selector")
        self.result = TextInput(readonly=True)
        scrape_btn = Button(text="Scrape")
        scrape_btn.bind(on_press=self.scrape)
        resurrect_btn = Button(text="Resurrect EMPRESS72")
        resurrect_btn.bind(on_press=lambda x: resurrect_scroll())
        self.add_widget(self.url_input)
        self.add_widget(self.selector_input)
        self.add_widget(scrape_btn)
        self.add_widget(resurrect_btn)
        self.add_widget(self.result)

    def scrape(self, instance):
        url = self.url_input.text
        selector = self.selector_input.text
        data = empress_scrape(url, selector)
        self.result.text = "\n".join(data)

class EmpressApp(App):
    def build(self):
        return EmpressCockpit()

if __name__ == "__main__":
    EmpressApp().run()
