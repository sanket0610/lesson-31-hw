class v:
    def ms(self):
        pass

class B(v):
    def ms(self):
        return "BMW MAX SPEED IS 155 MPH"

class F(v):
    def ms(self):
        return "FERRARI MAX SPEED IS 250 MPH"

o=[B(), F()]
for v in o:
    print(v.ms())