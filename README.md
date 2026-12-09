# Analizator cen lotów

Program w Pythonie odczytuje zakładkę `Odczyty` z arkusza „Historia cen lotów – Cypr i Grecja 2027”. Analizuje wszystkie loty w arkuszu. Osobną serią jest każda para trasa i data wylotu.

## Uruchomienie lokalne

Wymagany jest Python 3.10 lub nowszy.

```bash
python -m pip install -r requirements.txt
```

W projekcie Google Cloud włącz Google Sheets API, skonfiguruj ekran zgody OAuth i utwórz klienta OAuth typu **Desktop app**. Jeśli aplikacja jest w trybie testowym, dodaj swoje konto jako użytkownika testowego. Pobierz konfigurację klienta do katalogu projektu pod nazwą `credentials.json`.

```bash
python analyzer.py
```

Przy pierwszym uruchomieniu zaloguj się w przeglądarce na konto mające dostęp do arkusza. Program prosi o zakres `spreadsheets.readonly` i zapisuje lokalny `token.json`. Instrukcja konfiguracji jest w [dokumentacji Google](https://developers.google.com/workspace/sheets/api/quickstart/python).

Alternatywnie pobierz zakładkę jako CSV i uruchom `python analyzer.py --csv Odczyty.csv`. Program używa kolumn Data odczytu, Trasa, Data wylotu, Cena łącznie i Waluta.

## Wynik

W katalogu `raport/` powstaje jeden wspólny wykres `wszystkie-loty.png` dla wszystkich par trasa–data wylotu w całym zakresie obserwacji, tabela dzienna CSV i podsumowanie Markdown. Serie wyróżniają kolory, znaczniki i style linii; legenda zawiera trasy i daty wylotu. Identyczne serie są opisane nad wykresem. Jeśli jednego dnia jest kilka ofert na dany odcinek, program bierze najniższą poprawną zapisaną cenę. Brak ceny przerywa linię wykresu. Suma pozostaje w tabeli i podsumowaniu: obejmuje najniższą cenę każdej pary trasa–data wylotu z tego samego dnia odczytu. Brak dowolnej ceny oznacza brak sumy. Zestawienie obejmuje również alternatywne połączenia i nie oznacza ceny jednego planu podróży. Plik wykresy.json zawiera listę aktualnych wykresów.

## Praca z asystentem

`AGENTS.md` zawiera reguły projektu, a `.agents/skills/audit-price-history/SKILL.md` opisuje audyt raportu. W Codex otwórz katalog projektu. W zwykłym ChatGPT załącz pliki i wskaż procedurę audytu. Analizator uruchamia się jako zwykły program w Pythonie.

