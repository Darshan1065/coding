class bird:
    def intro(self):
        print("They are many birds are there")
    def flaigt(self):
        print("Most of the birds can fly but some birds are not fly")
class parrot(bird):
    def flaigt(self):
        print('parrots can fly')
class penguin(bird):
    def flaigt(self):
        print("penguin can fly")
obj_bird=bird()
obj_parrot=parrot()
obj_penguin=penguin()

obj_bird.intro()
obj_bird.flaigt()

obj_parrot.intro()
obj_parrot.flaigt()

obj_penguin.intro()
obj_penguin.flaigt()