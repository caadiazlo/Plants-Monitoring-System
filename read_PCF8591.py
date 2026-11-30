from machine import I2C, Pin
from select_channel_PCA9548A import seleccionar_canal_mux

def leer_pcf8591(i2c, MUX_ADDR, ADC_ADDR, entrada_ain, canalPCF):
    # Seleccionar Canal 2 del multiplexor donde está el PCF8591
    seleccionar_canal_mux(i2c, MUX_ADDR, canalPCF)
    
    # Byte de control: 0x40 (habilita salida analógica) | canal (0 a 3)
    i2c.writeto(ADC_ADDR, bytearray([0x40 | (entrada_ain & 0x03)]))
    
    # El PCF8591 devuelve primero el dato de la conversión anterior;
    # se leen 2 bytes y se toma el segundo para obtener el valor actual.
    datos = i2c.readfrom(ADC_ADDR, 2)
    return datos[1]  # Valor de 0 a 255