## Maszyna Turinga z drukarką (enumerator)

Maszyna Turinga z drukarką, znana również jako enumerator, to specjalna forma maszyny dwutaśmowej. W przeciwieństwie do zwykłej maszyny dwutaśmowej, która ma stan akceptujący/koniecny, enumerator nie posiada tego stanu. Zamiast tego ma dodatkowy stan wyliczenia $q_E$.

### Struktura maszyny

- **Taśma robocza**: Ta taśma służy do obliczeń.
- **Taśma drukarki**: Ta taśma jest używana do wyliczania słów języka. Na niej można zapisywać symbole z alfabetu wejściowego $\Sigma$ lub nie przesuwać głowicy.

### Mechanizm działania

1. **Stan wyliczenia**:
   - Gdy enumerator wchodzi w stan wyliczenia $q_E$, zawartość drugiej taśmy (drukarki) zostaje zatrzymana na pewnym słowie z alfabetu $\Sigma^*$. To słowo jest "wyliczone".
   
2. **Wyliczenie**:
   - Druga taśma jest mazana i głowica wraca na jej początek. Proces wyliczania kontynuuje się od nowego słowa.

### Język wyliczany przez enumerator

- **Definicja**: Jeśli e to jest enumerator, język wyliczany przez e to zbiór wszystkich słów wyliczanych przez e uruchomiony na pustym wejściu: $L(E) = \{ w \mid E(w) \text{ akceptuje} \}$.

- **Interpretacja**: W praktyce, enumerator uruchamiamy z pustym wejściem, a on zaczyna wyliczać wszystkie możliwe słowa języka. Każde wyliczone słowo należy do języka.

### Związki z klasami obliczeń

- **Twierdzenie**: Język L należy do klasy RE (rozstrzygalnych) wtedy i tylko wtedy, gdy istnieje wyliczający go enumerator E, taki że $L(E) = L$. 

To oznacza, że język nieskończony może być "wyliczany" przez enumeratora, który ciągle generuje wszystkie jego słowa.