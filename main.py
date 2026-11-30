from LA_Interaktion import LAInteraktion
from MC33926 import MC33926
import machine

"""
Main des ESP32  WROVER für die Kisten Ansteuerung. 
"""

# ---- Konfiguration ----
INTERAKTIONS_ZEIT = 30000  # [ms]

# ---- PWM ----
DUTY_CYCLE = 2 ** 16 - 1
FREQ = 4000  # [1/s]

# ---- Motor Treiber L298N----
in_1 = 21
in_2 = 4
en = 7
d2 = 5
d1 = 6
fb = 3


def main() -> None:
    print("ESP32 Wake-Up Routine gestartet ---")

    try :
        motor = MC33926(in_1, in_2, en, d2, d1, fb)
        la = LAInteraktion(motor)
        la.empfänger_einstellen()

    except OSError as e:
        print(f"Fehler bei der Initialisierung des Empfängers: {e}")
        print("Gehe in 5 Minuten Sicherheits-Schlaf...")
        machine.deepsleep(300000)

        # Ereignisschleife: CPU schläft bis zum nächsten Interrupt
    while True:
        machine.idle()

if __name__ == "__main__":
    main()