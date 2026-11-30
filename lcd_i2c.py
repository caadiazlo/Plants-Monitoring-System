import time
 
class LCD:
    def __init__(self, i2c, addr=0x27):
        self.i2c = i2c
        self.addr = addr
        self.enviar(0x03)
        self.enviar(0x03)
        self.enviar(0x03)
        self.enviar(0x02)
        self.enviar(0x28)
        self.enviar(0x0C)
        self.enviar(0x06)
        self.enviar(0x01)
 
    def enviar(self, datos, modo=0):
        altos = modo | (datos & 0xF0) | 0x08
        bajos = modo | ((datos << 4) & 0xF0) | 0x08
        self.i2c.writeto(self.addr, bytearray([altos]))
        self.disparo(altos)
        self.i2c.writeto(self.addr, bytearray([bajos]))
        self.disparo(bajos)
 
    def disparo(self, datos):
        time.sleep_us(500)
        self.i2c.writeto(self.addr, bytearray([datos | 0x04]))
        time.sleep_us(500)
        self.i2c.writeto(self.addr, bytearray([datos & ~0x04]))
        time.sleep_us(500)
 
    def limpiar(self):
        self.enviar(0x01)
        time.sleep_ms(2)
 
    def moverA(self, col, row):
        pos = col + (0x80 if row == 0 else 0xC0)
        self.enviar(pos)
 
    def escribir(self, texto):
        for char in texto:
            self.enviar(ord(char), modo=1)