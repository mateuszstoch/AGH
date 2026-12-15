## Maszyna Turinga z dwukartą (enumerator)

### Definicja Maszyny Turinga z dwukartą

Maszyna Turinga z dwukartą (enumerator) to typ specjalnej maszyny Turinga, który ma następujące cechy:
- Nie ma stanu akceptującego/korzystającego.
- Ma dodatkowy stan $q_E$, znany jako stan wyliczenia.
- Na drugiej karcie można wytyczać symboli z alfabetu $\Sigma$.
- Gdy enumerator uchodzi do stanu wyliczenia, zatrzymuje drugą kartę na pierwszym stowarzyszonym z $\Sigma^*$. Stwo zostaje "wyliczone".
- Druga karta jest marana, a głowica wraca na początek.

### Enumeracja Języków

Język L należy do klasy RE wtedy i tylko wtedy, gdy istnieje enumerator E taki, że $L(E) = L$.

### Dowód

1. **Mamy enumeratora E. Chcemy pokazać, że $L(E) \in RE$**

   - Definiujemy maszynę Turinga M tak, aby symulować działanie enumeratora E:
     ```plaintext
     M(x):
         for y ∈ E():
             if x = y: accept
             reject
     ```
   - Definiujemy funkcję E:
     ```plaintext
     E():
         for k = 1 to ∞:
             for x ∈ Σ^≤k:
                 if M(x): enumerate x
     ```

2. **Dowód konsekwencji**

   - Każde słowo, które jest akceptowane przez maszynę M (czyli należące do języka L), zostanie w pewnym momencie wyliczone przez enumeratora E.
   - Jeśli jakieś słowo nie jest akceptowane przez maszynę M, to nigdy go nie wyliczy enumerator E.

3. **Własności Klas R i RE**

   - Klasy R, RE oraz coRE są zamknięte ze względu na podstawowe operacje:
     - Suma ($A \cup B$)
     - Przecięcie ($A \cap B$)
     - Konkatenacja ($AB$)
     - Gwiazdka ($A^*$)

4. **Twierdzenie o równoważności klasy R i RE**

   - Język L należy do klasy R wtedy i tylko wtedy, gdy istnieje enumerator wyliczający go w kolejności niemalejących długości.
   - Twierdzenie udowadnia, że $R = RE \cap coRE$.

### Podsumowanie

- Maszyna Turinga z dwukartą pozwala na wyliczenie języka nieograniczonego.
- Język L należy do klasy RE, jeśli istnieje enumerator E taki, że $L(E) = L$.
- Dowód polega na konstrukcji maszyny Turinga M, która symuluje działanie enumeratora E.

---

**Uwaga:** Wszystkie te informacje są oparte na notatkach z wykładu i nie zawierają dodatkowych informacji spoza tego fragmentu nagrania.