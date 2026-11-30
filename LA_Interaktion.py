from MC33926 import MC33926
from empfanger import Empfanger
import time
import machine

# ---- Konfiguration ----
INTERAKTIONS_ZEIT = 30000  # [ms]

# ---- PWM ----
DUTY_CYCLE = 2 ** 16 - 1
FREQ = 4000  # [1/s]

class LAInteraktion:

    def __init__(self,motor, empfänger=None):
        """

        """
        self.motor = motor
        self.empfänger = empfänger

    def motor_interaktion(self) -> None:
        """
        Steuert gesamte Motor interaktion: Hochfahren und Runterfahren.

        Args
        ----
        motor L289NMotor : Treiber, der die Motor Spannungsversorgung regelt.

        Returns
        -------
        None
        """
        print("Motor interaktion statartet...")
        self.motor.setup(DUTY_CYCLE, FREQ)

        # ----Konfiguration für Vorwärts einstellen----
        if self.motor.ansteuerung(vorwärts=True):
            self.motor.ruhe()

        # ----INTERAKTIONS-LOOP----
        start = time.ticks_ms()
        while time.ticks_diff(time.ticks_ms(), start) < INTERAKTIONS_ZEIT:
            # motor.motor_strom_monitoring()
            time.sleep_ms(500)

        # ---- Motor runterfahren ----
        if self.motor.ansteuerung(vorwärts=False):
            self.motor.ruhe()

        print("Motorinteraktion beendet, deinitialisiere den Motor")
        self.motor.deinitialise()

    def _handle_signal(self, mac, msg):
        """Callback-Funktion: Wird automatisch aufgerufen, sobald ein Signal eingeht."""
        print(f"Signal empfangen von {mac}: {msg}")

        # ---- Interaktion ----
        self.motor_interaktion()
        self._empfänger_leeren()

    def empfänger_einstellen(self):
        try:
            if not self.empfänger:
                self.empfänger = Empfanger(on_receive_callback=self._handle_signal)
                self.empfänger.mac_anzeigen()

        except OSError as e:
            print(f"Fehler bei der Initialisierung des Empfängers: {e}")
            print("Gehe in 5 Minuten Sicherheits-Schlaf...")
            machine.deepsleep(300000)

    def _empfänger_leeren(self):
        if self.empfänger:
            self.empfänger.puffer_leeren()