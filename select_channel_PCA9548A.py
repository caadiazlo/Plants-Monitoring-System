from machine import I2C, Pin

def seleccionar_canal_mux(i2c, MUX_ADDR, canal):
    if 0 <= canal <= 7:
        # bits mask for only the chosen channel
        i2c.writeto(MUX_ADDR, bytearray([1 << canal]))