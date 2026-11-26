'''
 Task1: Convert same to Hierarchical also make use of public,private,
along with classmethods,class variables usage


class Company:
    """Base Class"""

    company_name = "ABC Company"       # Class variable

    def __init__(self, name):
        self.name = name               # Public attribute
        self.__salary = 25000          # Private attribute

    @classmethod
    def show_company(cls):
        print("Company Name:", cls.company_name)

    def show_salary(self):
        print("Salary:", self.__salary)


# Child Class 1
class Developer(Company):

    def developer_work(self):
        print(self.name, "works as a Developer")


# Child Class 2
class Tester(Company):

    def tester_work(self):
        print(self.name, "works as a Tester")


# Creating objects
d1 = Developer("Rahul")
t1 = Tester("Priya")

# Public attribute
print("Employee Name:", d1.name)

# Private attribute using method
d1.show_salary()

# Class method
Company.show_company()

# Child class methods
d1.developer_work()
t1.tester_work()
'''
# Task-2: Another real-time scenario for Multiple Inheritance
# Scenario: A Smart Home Assistant is both a Voice Assistant and a WiFi Device

class VoiceAssistant:
    def __init__(self, wake_word):
        self.wake_word = wake_word

    def listen(self):
        return f"Listening for wake word: '{self.wake_word}'..."

    def speak(self, text):
        return f"Speaking: {text}"

class WiFiDevice:
    def __init__(self, ip_address):
        self.ip_address = ip_address

    def connect_to_internet(self):
        return f"Connected to WiFi with IP: {self.ip_address}"


class SmartAssistant(VoiceAssistant, WiFiDevice):
    def __init__(self, wake_word, ip_address, brand):
        # Initialize both parent classes
        VoiceAssistant.__init__(self, wake_word)
        WiFiDevice.__init__(self, ip_address)
        self.brand = brand

    def show_status(self):
        return f"{self.brand} Assistant | Wake Word: '{self.wake_word}' | IP: {self.ip_address}"


my_assistant = SmartAssistant("Hey Google", "192.168.1.10", "Google Nest")

print(my_assistant.show_status())
print(my_assistant.listen())               
print(my_assistant.speak("Good morning!")) 
print(my_assistant.connect_to_internet())  




































