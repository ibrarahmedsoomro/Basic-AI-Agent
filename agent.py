class Agent:
    def __init__(self, name):
        self.name = name

    def run(self, user_input):
        user_input = user_input.lower()

        if "weather" in user_input:
            return "🌤 Weather Tool Selected"

        elif "calculate" in user_input:
            return "🧮 Calculator Tool Selected"

        else:
            return "🤖 General Chat"