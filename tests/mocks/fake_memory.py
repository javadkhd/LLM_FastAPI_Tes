class FakeMessage:
    def __init__(self, session_id, user_message, llm_response):
        self.session_id = session_id
        self.user_message = user_message
        self.llm_response = llm_response



class FakeMemoryTool:
    def __init__(self):
        self.saved_messages = []

    def save_message(self, session_id, user_message, llm_response):
        self.saved_messages.append(
            FakeMessage(
                session_id=session_id,
                user_message=user_message,
                llm_response=llm_response
            )
        )

    def load_messages(self, session_id):
        return [
            msg for msg in self.saved_messages
            if msg.session_id == session_id
        ]
