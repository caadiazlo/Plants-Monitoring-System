# Sistema de Monitoreo de Temperatura y Humedad V 3

from machine import I2C, Pin
from lcd_i2c import LCD
from select_channel_PCA9548A import seleccionar_canal_mux
from read_PCF8591 import leer_pcf8591
import time

i2c = I2C(0, scl=Pin(22), sda=Pin(21), freq=400000)

MUX_ADDR = 0x70 # PCA9548A address
LCD_ADDR = 0x27 # LCDs addresses
ADC_ADDR = 0x48 # PCF8591 address


# Inicializar LCD 1 en Canal 7
seleccionar_canal_mux(i2c, MUX_ADDR, 7)
lcd1 = LCD(i2c, addr=LCD_ADDR)

# Inicializar LCD 1 en Canal 6
seleccionar_canal_mux(i2c, MUX_ADDR, 6)
lcd2 = LCD(i2c, addr=LCD_ADDR)

while True:
    valor_crudo1 = leer_pcf8591(i2c, MUX_ADDR, ADC_ADDR, 0, 5)  # Lee la entrada AIN0
    voltaje1 = (valor_crudo1 / 255.0) * 5.0  # Convierte a voltios (si VCC = 5V)
#    voltaje1 = (valor_crudo1 / 255.0) * 4.7  # Convierte a voltios (si VCC = 4.70588V)
    temp1 = voltaje1 * 100
    
    valor_crudo2 = leer_pcf8591(i2c, MUX_ADDR, ADC_ADDR, 1, 5)  # Lee la entrada AIN1
    voltaje2 = (valor_crudo2 / 255.0) * 5.0  # Convierte a voltios (si VCC = 5V)
#    voltaje2 = (valor_crudo2 / 255.0) * 4.7  # Convierte a voltios (si VCC = 4.70588V)
    temp2 = voltaje2 * 100
    print(valor_crudo2)
    
#     valor_crudo3 = leer_pcf8591(i2c, MUX_ADDR, ADC_ADDR, 2, 5)  # Lee la entrada AIN2
#     voltaje1 = (valor_crudo1 / 255.0) * 5.0  # Convierte a voltios (si VCC = 5V)
#     
#     valor_crudo4 = leer_pcf8591(i2c, MUX_ADDR, ADC_ADDR, 3, 5)  # Lee la entrada AIN3
#     voltaje2 = (valor_crudo2 / 255.0) * 5.0  # Convierte a voltios (si VCC = 5V)
    
    # Cambiar al Canal 0 para mostrar el resultado en la LCD 1
    seleccionar_canal_mux(i2c, MUX_ADDR, 7)
    
    lcd1.limpiar()
    lcd1.moverA(0, 0)
    lcd1.escribir("Temp1: " + str(temp1) + "°C")
    lcd1.moverA(0, 1)
    lcd1.escribir("Voltaje: " + str(voltaje1))
    time.sleep(1)
    
    # Cambiar al Canal 0 para mostrar el resultado en la LCD 1
    seleccionar_canal_mux(i2c, MUX_ADDR, 6)
    
    lcd2.limpiar()
    lcd2.moverA(0, 0)
    lcd2.escribir("Temp2: " + str(temp2) + "°C")
    lcd2.moverA(0, 1)
    lcd2.escribir("Voltaje" + str(voltaje2))
    time.sleep(1)
    
    time.sleep(0.3)