from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.core.window import Window

Window.clearcolor = (0.08, 0.10, 0.18, 1)

class FlowerAI(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)
        title = Label(text='AI Flower Predictor', font_size=28, size_hint_y=0.15)
        layout.add_widget(title)
        self.inputs = []
        names = ['Sepal Length', 'Sepal Width', 'Petal Length', 'Petal Width']
        for name in names:
            box = TextInput(hint_text=name, multiline=False, input_filter='float', font_size=20, size_hint_y=0.12)
            self.inputs.append(box)
            layout.add_widget(box)
        btn = Button(text='Predict Karo', font_size=22, size_hint_y=0.15)
        btn.bind(on_press=self.predict)
        layout.add_widget(btn)
        self.result = Label(text='Number daal ke Predict dabao', font_size=22, size_hint_y=0.2)
        layout.add_widget(self.result)
        return layout

    def predict(self, instance):
        try:
            values = [float(box.text) for box in self.inputs]
            petal_length = values[2]
            petal_width = values[3]
            if petal_length < 2.5:
                flower = 'setosa'
            elif petal_width < 1.75:
                flower = 'versicolor'
            else:
                flower = 'virginica'
            self.result.text = 'Ye flower hai: ' + flower
        except:
            self.result.text = 'Charo number sahi daalo'

if __name__ == '__main__':
    FlowerAI().run()
