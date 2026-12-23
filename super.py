#super ()
class parent() :
    def __init__(self, name) :
        self.name=name
        print("parent constructor")
class child(parent):
    def __init__(self, name, city) :
        super ().__init__(name)
        self.city=city
        print("child constructor")
a=child("Arshi", "vij")
print(a.name)
print(a.city)
