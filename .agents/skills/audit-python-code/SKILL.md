---
name: audit-python-code
description: Audytuj kod Python analizatora cen lotów na żądanie przeglądu kodu, obliczeń, obsługi błędów, dostępu Google Sheets oraz kompletności i poufności logów.
---

# Audyt kodu analizatora

Przeczytaj aktualny `AGENTS.md`, wskazane pliki Python oraz powiązane testy i konfigurację logowania. Audytuj implementację i osiągalne ścieżki wykonania, nie tylko deklaracje. Sam audyt nie oznacza zlecenia napraw ani zmiany konfiguracji konta Google.

## Obliczenia i błędy

- Sprawdź grupowanie po parze trasa–data wylotu oraz dniu odczytu. Uwzględnij wszystkie loty, rozróżniaj kody lotnisk i daty wylotu.
- Zweryfikuj użycie `Cena łącznie`, PLN, dokładnej arytmetyki pieniężnej i minimum wśród poprawnych ofert. Sprawdź odrzucanie cen niedodatnich, NaN, nieskończoności i innych walut.
- Sprawdź sumowanie wyłącznie dla wspólnego dnia, zachowanie braków i ciągłość zakresu dat. Przelicz statystyki względem pierwszej i ostatniej dostępnej ceny.
- Oceń obsługę pustych danych, brakujących kolumn, uszkodzonych wierszy, błędów dat i cen oraz awarii odczytu/zapisu plików, OAuth, sieci i API. Błąd nie może prowadzić do komunikatu o sukcesie ani ukrytego pominięcia istotnych danych.
- Wykorzystaj istniejące testy. Gdy potrzebne jest potwierdzenie, użyj małych danych syntetycznych i atrap API w katalogu tymczasowym. Nie uruchamiaj logowania ani odczytu rzeczywistego arkusza, jeśli nie jest to potrzebne do zleconego audytu. Audyt raportu na rzeczywistych danych wykonuj według `../audit-price-history/SKILL.md`.

## Google Sheets tylko do odczytu

- Sprawdź zakresy OAuth: aplikacja powinna żądać `https://www.googleapis.com/auth/spreadsheets.readonly`, bez zakresów zapisu do Sheets lub Drive.
- Prześledź wywołania klienta API oraz pomocnicze ścieżki HTTP. Zgłoś operacje zmieniające arkusz, np. update, append, clear, batchUpdate, tworzenie i usuwanie.
- Odróżniaj odczyt arkusza od dozwolonego lokalnego zapisu raportów i tokena. Nie odczytuj ani nie wyświetlaj wartości z `credentials.json` lub `token.json`; jeżeli kontrola metadanych tokena jest konieczna, zwróć jedynie wynik kontroli zakresów bez sekretów.

## Kompletność logowania

Sprawdź, czy kod zapisuje co najmniej:

- rozpoczęcie analizy i wybór źródła;
- rozpoczęcie, sukces i porażkę pobrania danych, z liczbą wierszy;
- odrzucenie wiersza z numerem i przyczyną, bez surowej zawartości;
- wybór minimum przy duplikatach, z identyfikatorem serii i dniem;
- wykrycie braków i liczbę poprawnych obserwacji;
- sukces lub porażkę zapisu tabeli, podsumowania i wykresu;
- zakończenie analizy i nieobsłużone błędy na granicy programu.

Nie wymagaj logowania każdego wiersza poprawnych danych ani każdej instrukcji Pythona. Dla istotnych zdarzeń sprawdź czas, poziom i kontekst pozwalający ustalić wynik operacji. Sam `print` o końcowym sukcesie nie dowodzi kompletnego logowania. Uwagi w raporcie nie zastępują logów wykonania.

## Poufność logów

- Prześledź argumenty przekazywane do loggerów, `print`, stderr i komunikatów wyjątków. Uwzględnij biblioteki HTTP/OAuth i ich poziomy debug.
- Logi nie mogą ujawniać haseł, client_secret, access/refresh/id tokenów, kodów autoryzacji, nagłówków Authorization, ciasteczek ani treści plików poświadczeń.
- Nie zapisuj pełnych URL logowania, parametrów zapytań ani surowych odpowiedzi API i reprezentacji obiektów credentials. Sprawdź również tracebacki i formatowanie wyjątków, które mogą zawierać URL lub treść odpowiedzi.
- Jeżeli testujesz maskowanie, używaj wyłącznie fikcyjnych sekretów i przechwyconego wyjścia. Nie kopiuj rzeczywistych logów z sekretami do odpowiedzi; wskaż lokalizację problemu i rodzaj danych bez wartości.

## Wynik

Podaj ustalenia według wpływu: lokalizacja w kodzie, konkretny warunek wyzwalający, skutek i zalecana poprawka. Dla każdego z czterech obszarów oznacz wynik jako spełniony, niespełniony lub niezweryfikowany. Wymień wykonane kontrole i ograniczenia; brak testu wykonania nie jest dowodem poprawnego zachowania. Nie deklaruj, że logowanie istnieje, jeśli kod go nie implementuje.
