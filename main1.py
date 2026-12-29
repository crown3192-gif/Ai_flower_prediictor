from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.core.window import Window

from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier

Window.clearcolor = (0.08, 0.10, 0.18, 1)


class FlowerAI(App):

    def build(self):

        iris = load_iris()

        self.model = DecisionTreeClassifier(
            random_state=42
        )

        self.model.fit(iris.data, iris.target)

        self.names = iris.target_names

        main = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=12
        )

        title = Label(
            text="[b]AI FLOWER PREDICTOR[/b]",
            markup=True,
            font_size=25,
            size_hint_y=None,
            height=60
        )

        main.add_widget(title)

        self.inputs = []

        fields = [
            "Sepal Length",
            "Sepal Width",
            "Petal Length",
            "Petal Width"
        ]

        for field in fields:

            label = Label(
                text=field,
                font_size=17,
                size_hint_y=None,
                height=30
            )

            box = TextInput(
                hint_text="Enter " + field,
                multiline=False,
                input_filter="float",
                size_hint_y=None,
                height=48
            )

            self.inputs.append(box)

            main.add_widget(label)
            main.add_widget(box)

        predict_btn = Button(
            text="PREDICT FLOWER",
            background_color=(0.1, 0.5, 1, 1),
            size_hint_y=None,
            height=55
        )

        predict_btn.bind(on_press=self.predict)

        main.add_widget(predict_btn)

        clear_btn = Button(
            text="CLEAR",
            size_hint_y=None,
            height=45
        )

        clear_btn.bind(on_press=self.clear)

        main.add_widget(clear_btn)

        self.result = Label(
            text="AI RESULT WILL APPEAR HERE",
            font_size=18
        )

        main.add_widget(self.result)

        return main

    def predict(self, instance):

        try:

            values = [
                float(box.text)
                for box in self.inputs
            ]

            if len(values) != 4:
                raise ValueError()

            prediction = self.model.predict([values])[0]

            probability = self.model.predict_proba(
                [values]
            )[0]

            flower = self.names[prediction]

            confidence = max(probability) * 100

            self.result.text = (
                f"Flower: {flower}\\n"
                f"Confidence: {confidence:.2f}%"
            )

        except ValueError:

            self.result.text = (
                "Please enter all 4 valid numbers!"
            )

    def clear(self, instance):

        for box in self.inputs:
            box.text = ""

        self.result.text = "AI RESULT WILL APPEAR HERE"


FlowerAI().run()
