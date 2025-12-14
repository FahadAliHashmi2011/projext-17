class StringReverser:
    def __init__(self, text):
        self.text = text

    def reverse_words(self):
        words = self.text.split()
        reversed_words = words[::-1]
        return " ".join(reversed_words)

sample_text = "This is a test string"
reverser = StringReverser(sample_text)
result = reverser.reverse_words()
print(result)
##########################################################
class BMW:
    def model(self):
        print("Model: 3 Series")
    def max_speed(self):
        print("Max Speed: 250 km/h")

class Ferrari:
    def model(self):
        print("Model: Roma")
    def max_speed(self):
        print("Max Speed: 320 km/h")

def show_car_details(car):
    car.model()
    car.max_speed()

car1 = BMW()
car2 = Ferrari()

show_car_details(car1)
show_car_details(car2)
##########################################################