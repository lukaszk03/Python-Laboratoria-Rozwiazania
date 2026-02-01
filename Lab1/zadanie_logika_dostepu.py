# zadanie_logika_dostepu.py
jest_adminem = False
jest_czlonkiem_grupy = True
zasob_jest_zablokowany = False

if (jest_adminem or jest_czlonkiem_grupy) and not zasob_jest_zablokowany:
    print("Dostęp przyznany.")
else:
    print("Odmowa dostępu.")