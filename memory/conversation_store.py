conversation = []
MAX = 5

def add(role, message):
    conversation.append({"role": role, "content": message})
    if len(conversation) > MAX:
        conversation.pop(0)

def get():
    return conversation
