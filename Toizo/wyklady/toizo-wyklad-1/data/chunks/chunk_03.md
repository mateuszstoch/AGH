## Definicja Obliczenia

Obliczenie jest procesem mechanicznym, bez użycia inteligencji, który można formalnie opisać. W kontekście teorii obliczeń, obliczenie oznacza wykonanie pewnej operacji lub rozwiązywanie problemu za pomocą algorytmu. Algorytm to skończone i precyzyjne instrukcje, które prowadzą do rozwiązania danego problemu.

### Granice Obliczalności

Granice obliczalności to pytanie, jakie problemy są obliczalne, a które nie. Okazuje się, że istnieją problemy, których rozwiązanie wymaga więcej niż tylko skończonego ilości czasu i pamięci. Na przykład, maszyna Turinga, która jest modelowaniem abstrakcyjnym obliczeń, pokazała, że istnieją problemy nierozwiązywalne, takie jak problem stopu (czy program zatrzyma się dla danej wejścia).

### Konsekwencje Nieobliczalności

Konsekwencje nieobliczalności to realne konsekwencje tego faktu w praktyce. Na przykład, eliminacja martwego kodu przez kompilator jest problemem nierozstrzygalnym – nie da się stwierdzić z absolutną pewnością, że dany fragment kodu nigdy nie zostanie uruchomiony.

## Klasyfikacja Problemów

Problem może być klasyfikowany na różne typy:

- **Problemy Decyzyjne**: Pytania, na które odpowiedź brzmi "tak" lub "nie". Przykłady: czy graf posiada cykl, czy liczba jest pierwsza.
  
- **Problemy Funkcjonalne**:
  - **Poszukiwawcze**: Są one formułowane jako pytanie o istnienie obiektu spełniającego określone warunki, np. $\exists x: P(x)$.
  - **Optymalizacyjne**: Zajmują się minimalizacją lub maksymalizacją funkcji, np. $\min f(x)$, $\max f(x)$.

### Koncepcja Problematyczna

Kluczowym aspektem tego przedmiotu jest skupienie się na problemach decyzyjnych, ponieważ te problemy są bardziej podstawowe i łatwiejsze do formalnej klasyfikacji. W praktyce często można przekształcić problemy funkcyjne w problemy decyzyjne, co pozwala na lepszą analizę złożoności obliczeniowej.

## Podsumowanie

W ramach tego przedmiotu będziemy się skupiać na klasycznych problemach decyzyjnych, które mają kluczowe znaczenie dla teorii obliczeń. Kluczowe cechy tego przedmiotu to:
- Skupienie na problemach decyzyjnych
- Analiza granic obliczalności
- Rozpatrywanie konsekwencji nieobliczalności
- Klasyfikacja problemów na poszukiwawcze i optymalizacyjne