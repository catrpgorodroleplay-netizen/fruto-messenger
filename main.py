from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.lang import Builder
from kivy.clock import Clock
import socketio

Builder.load_string('''
<LoginScreen>:
    BoxLayout:
        orientation: 'vertical'
        padding: 50
        spacing: 20
        
        Label:
            text: 'Telegram Clone'
            font_size: 32
            
        TextInput:
            id: phone
            hint_text: 'Phone number'
            
        Button:
            text: 'Login'
            on_press: root.login(phone.text)

<ChatsScreen>:
    BoxLayout:
        orientation: 'vertical'
        
        ScrollView:
            BoxLayout:
                id: chats_list
                orientation: 'vertical'
                size_hint_y: None
                height: self.minimum_height
                
        TextInput:
            id: message_input
            size_hint_y: 0.1
            hint_text: 'Message...'
            
        Button:
            text: 'Send'
            size_hint_y: 0.1
            on_press: root.send_message(message_input.text)
''')

class LoginScreen(Screen):
    def login(self, phone):
        if phone:
            self.manager.current = 'chats'

class ChatsScreen(Screen):
    def on_enter(self):
        self.load_chats()
    
    def load_chats(self):
        chats = ['User 1', 'User 2', 'User 3']
        for chat in chats:
            btn = Button(text=chat, size_hint_y=None, height=50)
            self.ids.chats_list.add_widget(btn)
    
    def send_message(self, text):
        if text:
            print(f"Message sent: {text}")

class TelegramClone(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(LoginScreen(name='login'))
        sm.add_widget(ChatsScreen(name='chats'))
        return sm

if __name__ == '__main__':
    TelegramClone().run()
