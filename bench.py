class PowerSupply:
    def __init__(self, name, max_voltage):
        self.name = name                 # attributes: the object's data
        self.max_voltage = max_voltage
        self.voltage = 0.0
        self.on = False

    def power_on(self):                  # methods: what the object can do
        self.on = True

    def power_off(self):                  
        self.on = False
        self.voltage = 0.0
        

    def read_voltage(self):
        if self.on is False:
            return 0.0
        return self.voltage

    def set_voltage(self, v):
        if v > self.max_voltage:
            raise ValueError(f"{v} V exceeds max {self.max_voltage} V")
        if v < 0:
            raise ValueError("Voltage can not be negative")
        if self.on is False:
            raise ValueError("Power supply is turned off")
        self.voltage = v

psu = PowerSupply("PSU_1", 15.0)     # create an object (an "instance")
psu.power_on()
psu.set_voltage(12.0)
print(psu.voltage)                   # 12.0
print(psu.on)                        # True