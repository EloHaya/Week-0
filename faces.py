def making_faces(text):
    return text.replace(":)","🙂").replace(":(","🙁")

user_input = input()
print(making_faces(user_input))
