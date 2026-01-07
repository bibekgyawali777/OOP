
class car():
    def __init__(self):
        print("car start")
        
    def speed(self):
        print("max speed 150 kmph")

    def brake(self):
        user_input= input("enter brake")
        if user_input == "brake":
            print("car stop")

    def sidelight(self):
        user_input= input("left or right side")
        if user_input == "left":
            print("left side light on")
        else:
            print("right side light on")

bmw=car()
bmw.speed()
bmw.brake()
bmw.sidelight()