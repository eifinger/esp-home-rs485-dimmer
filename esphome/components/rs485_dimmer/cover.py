import esphome.codegen as cg
import esphome.config_validation as cv
from esphome.components import cover, uart
from esphome import pins

CODEOWNERS = ["@eifinger"]
DEPENDENCIES = ["uart"]

rs485_dimmer_ns = cg.esphome_ns.namespace("rs485_dimmer")
RS485Dimmer = rs485_dimmer_ns.class_(
    "RS485Dimmer", cover.Cover, cg.Component, uart.UARTDevice
)

CONF_TX_ENABLE_PIN = "tx_enable_pin"
CONF_DEBUG = "debug"

CONFIG_SCHEMA = (
    cover.cover_schema(RS485Dimmer)
    .extend(
        {
            cv.Required(CONF_TX_ENABLE_PIN): pins.gpio_output_pin_schema,
            cv.Optional(CONF_DEBUG, default=False): cv.boolean,
        }
    )
    .extend(uart.UART_DEVICE_SCHEMA)
)


async def to_code(config):
    var = await cover.new_cover(config)
    await cg.register_component(var, config)
    await uart.register_uart_device(var, config)

    tx_enable_pin = await cg.gpio_pin_expression(config[CONF_TX_ENABLE_PIN])
    cg.add(var.set_tx_enable_pin(tx_enable_pin))
    cg.add(var.set_debug(config[CONF_DEBUG]))
