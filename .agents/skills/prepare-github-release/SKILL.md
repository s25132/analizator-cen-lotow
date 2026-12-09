---
name: prepare-github-release
description: Przygotuj projekt analizatora do publikacji lub aktualizacji na GitHub, sprawdzając zakres zmian, testy, audyt kodu, dokumentację i wykluczenie sekretów oraz danych lokalnych.
---

# Przygotowanie publikacji GitHub

Przeczytaj aktualny `AGENTS.md`. Ustal z polecenia, czy chodzi tylko o przygotowanie zmian, czy także commit, push lub wydanie GitHub Release. Samo przygotowanie nie upoważnia do publikacji. Jeśli publikacja jest już zlecona, wykonaj ją po kontrolach bez ponownego pytania o to samo.

- Sprawdź repozytorium, gałąź, stan zmian i adres zdalny. Zweryfikuj cel publikacji i dostępne uprawnienia. Zachowaj istniejące zmiany użytkownika; nie resetuj katalogu ani nie nadpisuj historii. Nie twórz tagu lub GitHub Release, jeśli zadanie dotyczy tylko wysłania kodu.
- Przejrzyj dokładny zestaw publikowanych plików i diff. Sprawdź `.gitignore` oraz faktycznie śledzone pliki: `credentials.json`, `token.json`, `.venv`, `__pycache__`, raporty, kopie danych i lokalne logi mają pozostać poza publikacją. Sam wpis w `.gitignore` nie usuwa już śledzonego pliku.
- Kontroluj publikowaną treść i, gdy ma być wysyłana, historię commitów pod kątem tokenów, haseł, kluczy i danych lokalnych. Nie wypisuj znalezionych wartości. Jeśli sekret jest w historii, wstrzymaj publikację dotkniętych commitów i wskaż potrzebę unieważnienia sekretu oraz oczyszczenia historii; nie przepisuj jej samodzielnie.
- Uruchom testy odpowiednie do zmian w środowisku projektu. Nie wymagaj rzeczywistych poświadczeń Google ani odczytu arkusza do testów publikacji. Po zmianach kodu zastosuj [audit-python-code](../audit-python-code/SKILL.md). Dla samych zmian dokumentacji lub skillów sprawdź treść, ścieżki i odpowiednie walidatory; nie wykonuj niepowiązanego audytu programu.
- Sprawdź zgodność `README.md`, zależności i instrukcji uruchomienia z publikowaną wersją. Wymień znane problemy audytu i nie twierdź, że testy lub kontrola bezpieczeństwa przeszły, jeśli ich nie wykonano albo wykazały błąd. Wyniki audytu nie są automatycznym zleceniem naprawy całego programu.
- Przed commitem ponownie sprawdź staged diff i dodawaj wyłącznie pliki należące do zadania. Używając API GitHub, przygotuj analogiczną jawną listę plików i treści. Nie dodawaj sekretów nawet na chwilę do commita.
- Gdy publikacja jest zlecona, wyślij do zweryfikowanej gałęzi bez force push. Jeśli gałąź zdalna się zmieniła, pobierz aktualny stan i rozwiąż rozbieżność bez utraty cudzych zmian. Po operacji potwierdź zdalny commit oraz lokalny stan; rozróżniaj sukces publikacji od pozostałych lokalnych zmian.

Podaj zakres przygotowanych lub opublikowanych zmian, wynik kontroli, znane ograniczenia i link do repozytorium lub commita po faktycznej publikacji. Nie przesyłaj raportów z rzeczywistymi danymi tylko po to, aby zilustrować README.
