class CuentaBancaria:
    def __init__(self, nombre_titular, password, pin):
        self.nombre_titular = nombre_titular
        self.password = password
        self.pin = pin


newAccoun = CuentaBancaria("Yhonder aguero", "maria*30*", 7102)

print(newAccoun)
