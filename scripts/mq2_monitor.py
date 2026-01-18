# scripts/mq2_monitor.py

from gpiozero import LED, DigitalInputDevice

# Khai báo chân
mq2_do = DigitalInputDevice(17)      # DO từ MQ2
led_red = LED(22)
led_green = LED(27)

def check_gas_and_control_led():
    if mq2_do.value == 0:
        # Có khí gas
        led_red.on()
        led_green.off()
        return True
    else:
        # Không có khí
        led_green.on()
        led_red.off()
        return False

def cleanup():
    led_red.off()
    led_green.off()
