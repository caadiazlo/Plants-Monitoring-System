# RFID INI version
from machine import Pin, SPI
import time

def readRegister(reg):
    ss.value(0)
    spi.write(bytearray([reg << 1 | 0x80]))
    response = spi.read(1)
    ss.value(1)
    return response[0]


ss = Pin(5, Pin.OUT, value=1) # start and active the slave
rst = Pin(4, Pin.OUT, value=1) # start and active the reset pin

spi = SPI(1,baudrate=1000000, polarity=0, phase=0, sck=Pin(18), mosi=Pin(23), miso=Pin(19))


version = readRegister(0x37)
print("Version: ", hex(version))