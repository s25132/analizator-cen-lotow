# Zasady projektu

- Używaj Google Sheets API w trybie tylko do odczytu.
- Traktuj każdą parę trasa–data wylotu jako osobną serię i uwzględniaj wszystkie serie z arkusza Google Sheets. Rozróżniaj kody lotnisk, np. WMI i WAW.
- Używaj ceny z kolumny Cena łącznie. Porównuj kwoty w PLN.
- Dla kilku poprawnych ofert tej samej pary trasa–data wylotu z tego samego dnia odczytu wybierz najniższą cenę.
- Sumę wszystkich lotów obliczaj wyłącznie dla dni odczytu, w których każda seria ma poprawną cenę. Brak dowolnej ceny oznacza brak sumy. Wyraźnie zaznacz, że suma obejmuje również alternatywne połączenia i nie oznacza ceny jednego planu podróży.
- Zachowuj braki w tabeli i jako przerwy w liniach wykresu. Nie zastępuj ich zerami ani cenami z innych dni.
- Generuj jeden czytelny wykres wszystkich lotów dla całego zakresu dat odczytu. Rozróżniaj serie w legendzie według trasy i daty wylotu. Sumę wszystkich lotów prezentuj w tabeli i podsumowaniu.
- Przy audycie raportu zastosuj procedurę z `.agents/skills/audit-price-history/SKILL.md`.
- Przy audycie kodu Python zastosuj procedurę z `.agents/skills/audit-python-code/SKILL.md`.
- Przy każdej zmianie kodu zastosuj procedurę z `.agents/skills/audit-python-code/SKILL.md`.
- Przy diagnozowaniu problemów z uruchomieniem analizatora, zależnościami, OAuth, odczytem arkusza lub generowaniem raportu zastosuj procedurę z `.agents/skills/diagnose-analyzer/SKILL.md`.
- Przy przygotowaniu projektu do publikacji lub aktualizacji na GitHub zastosuj procedurę z `.agents/skills/prepare-github-release/SKILL.md`. Publikuj zmiany tylko wtedy, gdy obejmuje to polecenie użytkownika.
