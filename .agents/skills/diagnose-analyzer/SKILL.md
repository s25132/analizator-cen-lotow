---
name: diagnose-analyzer
description: Diagnozuj problemy z uruchomieniem analizatora cen lotów, środowiskiem Python, zależnościami, OAuth, odczytem Google Sheets i generowaniem raportu.
---

# Diagnostyka analizatora

Przeczytaj aktualny `AGENTS.md`, `README.md` i kod związany z objawem. Ustal etap awarii na podstawie komunikatu i kodu wyjścia, zamiast ponownie konfigurować cały projekt.

- Sprawdź obecność `.venv/Scripts/python.exe` na Windows lub `.venv/bin/python` na innych systemach. Użyj interpretera projektu; sprawdź wersję i zgodność zależności z `requirements.txt` przez `python -m pip check`.
- Sprawdź istnienie potrzebnych plików i możliwość zapisu raportu. Nie wyświetlaj zawartości `credentials.json`, `token.json`, nagłówków autoryzacji ani pełnych adresów OAuth. W diagnostyce podawaj jedynie obecność plików, typ błędu i niesekretne metadane.
- Dla problemów OAuth rozróżnij brak użytkownika testowego, niewłaściwe konto, niepoprawnego klienta i wygasłą lub cofniętą autoryzację. Dla błędów API rozróżnij wyłączone Sheets API, brak dostępu do arkusza, błędny identyfikator/zakres, limit i awarię sieci. Nie traktuj każdego błędu 403 jako tej samej przyczyny. Aktualne kroki w konsoli Google sprawdzaj w oficjalnej dokumentacji, gdy ich potrzebujesz.
- Google Sheets odczytuj wyłącznie w trybie readonly. Nie rozszerzaj zakresów OAuth do zapisu, nie zmieniaj uprawnień arkusza ani ustawień konta w ramach samej diagnozy. Nie usuwaj tokena jako pierwszego kroku; zachowaj możliwość odtworzenia stanu.
- Jeśli problem dotyczy danych lub obliczeń, odtwórz go małym lokalnym CSV w katalogu tymczasowym. Przy potrzebie audytu kodu zastosuj [audit-python-code](../audit-python-code/SKILL.md), a przy weryfikacji raportu względem źródła [audit-price-history](../audit-price-history/SKILL.md).
- Uruchamiaj wyłącznie kroki potrzebne do ustalenia przyczyny; unikaj powtarzania identycznych prób bez zmiany warunków. Jeśli potrzebne jest zalogowanie lub zmiana ustawień przez użytkownika, podaj konkretną czynność i kontynuuj po jej wykonaniu.
- Jeśli zadanie obejmuje naprawę, wykonaj ją w zakresie polecenia. Po zmianie kodu zastosuj audyt kodu wymagany przez `AGENTS.md`. Weryfikuj naprawę na danych syntetycznych, a rzeczywisty odczyt wykonaj, gdy jest potrzebny i objęty zadaniem. Zapisuj wyniki prób do katalogu tymczasowego, aby nie nadpisać właściwego raportu.

W odpowiedzi podaj potwierdzoną przyczynę albo hipotezę z brakującym dowodem, wykonane kontrole, wynik naprawy i ewentualny krok wymagany od użytkownika. Nie deklaruj sukcesu na podstawie samego uruchomienia procesu.
