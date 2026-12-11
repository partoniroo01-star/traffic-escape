from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.widget import Widget
from kivy.clock import Clock
from kivy.graphics import Color, Rectangle
from kivy.core.window import Window
import random

Window.clearcolor = (0.06, 0.06, 0.09, 1)


class RoadGame(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.player_lane = 1
        self.enemies = []
        self.score = 0
        self.speed = 250
        self.running = False
        self.spawn_timer = 0
        self.bind(size=self.draw, pos=self.draw)
        Clock.schedule_interval(self.update, 1 / 60)

    def start(self):
        self.player_lane = 1
        self.enemies = []
        self.score = 0
        self.speed = 250
        self.spawn_timer = 0
        self.running = True
        self.draw()

    def move_left(self):
        if self.running:
            self.player_lane = max(0, self.player_lane - 1)
            self.draw()

    def move_right(self):
        if self.running:
            self.player_lane = min(2, self.player_lane + 1)
            self.draw()

    def update(self, dt):
        if not self.running:
            return

        self.spawn_timer += dt
        if self.spawn_timer > 1:
            self.spawn_timer = 0
            self.enemies.append([
                random.randint(0, 2),
                self.height + 70
            ])

        for enemy in self.enemies:
            enemy[1] -= self.speed * dt

            if enemy[1] < 100 and enemy[1] > 20:
                if enemy[0] == self.player_lane:
                    self.running = False

            if enemy[1] < -60:
                self.score += 1
                self.speed += 3

        self.enemies = [e for e in self.enemies if e[1] > -60]
        self.draw()

    def draw(self, *args):
        self.canvas.clear()

        w = self.width
        h = self.height
        if w <= 0 or h <= 0:
            return

        lane_width = w / 3

        with self.canvas:
            Color(0.12, 0.12, 0.15, 1)
            Rectangle(pos=self.pos, size=self.size)

            Color(0.22, 0.22, 0.25, 1)
            Rectangle(pos=(self.x + 5, self.y),
                      size=(w - 10, h))

            Color(1, 1, 1, 0.7)
            for i in range(1, 3):
                x = self.x + i * lane_width
                for y in range(int(self.y), int(self.y + h), 70):
                    Rectangle(pos=(x - 2, y), size=(4, 35))

            Color(0.1, 0.8, 1, 1)
            px = self.x + self.player_lane * lane_width + lane_width * 0.2
            Rectangle(pos=(px, self.y + 35),
                      size=(lane_width * 0.6, 65))

            for lane, ey in self.enemies:
                ex = self.x + lane * lane_width + lane_width * 0.2
                Color(1, 0.2, 0.15, 1)
                Rectangle(pos=(ex, self.y + ey),
                          size=(lane_width * 0.6, 65))


class TrafficEscapeApp(App):
    def build(self):
        self.layout = BoxLayout(
            orientation="vertical",
            padding=10,
            spacing=8
        )

        title = Label(
            text="فرار از ترافیک",
            font_size="30sp",
            size_hint=(1, 0.12)
        )
        self.layout.add_widget(title)

        credits = Label(
            text="سازنده: بهراد جاویدنیا\nدستیار: آراد جاویدنیا",
            font_size="17sp",
            size_hint=(1, 0.12)
        )
        self.layout.add_widget(credits)

        self.score_label = Label(
            text="امتیاز: ۰",
            font_size="22sp",
            size_hint=(1, 0.10)
        )
        self.layout.add_widget(self.score_label)

        self.game = RoadGame(size_hint=(1, 0.55))
        self.layout.add_widget(self.game)

        controls = BoxLayout(
            size_hint=(1, 0.12),
            spacing=10
        )

        left = Button(text="⬅ چپ", font_size="22sp")
        left.bind(on_press=lambda x: self.game.move_left())

        right = Button(text="راست ➡", font_size="22sp")
        right.bind(on_press=lambda x: self.game.move_right())

        controls.add_widget(left)
        controls.add_widget(right)
        self.layout.add_widget(controls)

        start_button = Button(
            text="شروع بازی / شروع دوباره",
            font_size="22sp",
            size_hint=(1, 0.12),
            background_color=(0.05, 0.65, 0.2, 1)
        )
        start_button.bind(on_press=self.start_game)
        self.layout.add_widget(start_button)

        Clock.schedule_interval(self.refresh_score, 0.2)
        return self.layout

    def start_game(self, instance):
        self.game.start()

    def refresh_score(self, dt):
        self.score_label.text = "امتیاز: " + str(self.game.score)
        if not self.game.running and self.game.score > 0:
            self.score_label.text += "  |  بازی تمام شد!"


if __name__ == "__main__":
    TrafficEscapeApp().run()
