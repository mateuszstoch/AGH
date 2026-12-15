## Zakończenie dowodu liniowego przyspieszenia

W tym fragmencie wykładu omawiamy zagadnienie wykrywania zapętlenia w maszynie Turinga podczas symulacji wielotaśmowej maszyny Turinga przez jednostronną maszynę Turinga.

### Wykrywanie Zapętlenia

Podczas symulacji wielotaśmowej maszyny Turinga przez jednostronną maszynę Turinga musimy mieć pewność, że nasza symulacja nie wpada w nieskończoną pętlę. Jeśli maszyna symulowana trafi na konfigurację, która już była wcześniej (np. gdy powtarzamy zachowanie maszyny na stałą liczbie komórek taśmy), to oznacza, że wpadliśmy w pętlę. Aby wykryć takie zapętlenie, musimy zastosować następujące kroki:

1. **Reprezentacja Konfiguracji**: Przedstawiać konfiguracje maszyny Turinga na jednej taśmie za pomocą specjalnych symboli, np. `#` jako granicę wejścia i `·'` do reprezentowania stanu.
2. **Przechowywanie Stanów**: Zapisywać wszystkie możliwe stany i ich położenia na taśmie, aby móc wykryć powtórzenia.
3. **Sprawdzanie Zapętlenia**: Gdy wykonujemy więcej kroków niż jest możliwe dla danej liczby różnych wartości na taśmie (razy liczba stanów i pozycji głowicy), to znaczy, że powtarzamy konfigurację.

### Przykład

Na tablicy przedstawiono diagram przetwarzania danych, który ilustruje proces wykrywania zapętlenia:

- Na górze znajduje się narysowany prostokąt z trzema kolumnami zawierającymi liczby 8, 6 i 1.
- Poniżej prostokąta znajduje się narysowany prostokąt z liczbami 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0.
- Poniżej tego prostokąta znajduje się narysowany prostokąt z literą "d" i indeksem 9.
- Strzałki wskazują na różne elementy, sugerując proces przetwarzania danych.

### Zakończenie Wykładu

Wykład kończy się wyjaśnieniem, że jeśli symulacja wpada w pętlę, możemy ją wykryć i odpowiednio obsłużyć. Autor podkreśla, że nie ma więcej pytań od uczestników, a nagrywanie jest wyłączone.