from collections.abc import Sequence

from ..hal import ModBus, RegisterMap
from ._base import ControllerBase


_CHARGE_STATE_NAMES = {
    0: "Start",
    1: "Night Check",
    2: "Disconnect",
    3: "Night",
    4: "Fault",
    5: "MPPT",
    6: "Absorption",
    7: "Float",
    8: "Equalize",
    9: "Slave",
}


class ChargeController(ControllerBase):
    """Controller for charge-controller operating conditions.

    The controller exposes LED state, charge state, heat-sink temperature,
    resettable amp hours, and resettable kilowatt hours.
    """

    def __init__(self, host: str, port: int, *, debug: bool = False):
        """
        Initialize a ChargeController controller.

        Args:
            host: TS-MPPT-60 host address like "192.168.1.20"
            port: TS-MPPT-60 port number like 80
            debug: Enable debug logging when ``True``.
        """
        ControllerBase.__init__(
            self,
            ModBus(host, port=port, debug=debug),
            self.__class__.__name__,
            [
                RegisterMap.LED_STATE,
                RegisterMap.CHARGE_STATE,
                RegisterMap.HEATSINK_TEMP,
                RegisterMap.AH_CHARGE_RESETABLE,
                RegisterMap.KWH_CHARGE_RESETABLE,
            ],
            debug=debug,
        )

    def get(self, *, target_labels: Sequence[str] | None = None) -> dict[str, dict[str, dict[str, float | str]]]:
        """Return the selected status data, including the name of the charge state."""
        status = super().get(target_labels=target_labels)
        if (charge_state := status[self.group].get(RegisterMap.CHARGE_STATE.label)) is not None:
            charge_state["name"] = _CHARGE_STATE_NAMES.get(charge_state["value"], "Unknown")
        return status
