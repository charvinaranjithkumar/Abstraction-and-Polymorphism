class India:
    def capital(self):
        print("My capital is New Delhi!")
    def language(self):
        print("My official language is Hindi")
    def type(self):
        print("I am a developing nation moving forward to become medcs(Most developed country!)")
class USA:
    def capital(self):
        print("My capital is Washington DC!")
    def language(self):
        print("My official language is English")
    def type(self):
        print("I am one of most developed country belonging to medcs(Most developed countries!) ")
countries=India()
country2=USA()
for i in (countries,country2):
    i.capital()
    i.language()
    i.type()
