import pyjokes


# print("Hello Amar F2")
# print("Hello Amar Main")

joke = pyjokes.get_joke()
print(joke)
''' 
print(""" winkle, twinkle, little star,

How I wonder what you are!

Up above the world so high,

pwd

Like a diamond in the sky.

Twinkle, twinkle, little star,

How I wonder what you are!""") 

'''

import pyttsx3
engine = pyttsx3.init()

# For Mac, If you face error related to "pyobjc" when running the `init()` method :
# Install 9.0.1 version of pyobjc : "pip install pyobjc>=9.0.1"

engine.say("I will speak this text")
engine.runAndWait()
