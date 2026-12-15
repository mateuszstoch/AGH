## Twierdzenie Rice'a

Twierdzenie Rice'a stwierdza, że jeśli mamy własność języka $\mathcal{L}$, która zawiera się w rozstrzygalnych języków ($\mathcal{L} \subseteq \text{RE}$), a ta własność nie jest trywialna (tzn. istnieje język, który ma tę własność, i istnieje język, który ją nie ma), to język określony przez tę własność ($B_{\mathcal{L}}$) jest nierozstrzygalny.

### Definicja Własności Języka

- **Własność języka** ($\mathcal{L}$): Jest to zbiór języków, które spełniają pewną cechę.
- **RE**: Zbiór języków, których akceptujące maszyny Turinga są ograniczone tylko przez czas, ale nie mają ograniczeń na pamięć.

### Twierdzenie Rice'a

Jeśli:
- $\mathcal{L} \neq \emptyset$ (istnieje język, który ma tę własność)
- $\mathcal{L} \neq \text{RE}$ (istnieje język, który nie ma tej własności)

To:
$$ B_{\mathcal{L}} = \{ \langle M \rangle \mid L(M) \in \mathcal{L} \} \notin \text{R} $$

### Dowód

1. **Zakładamy**, że mamy własność języka $\mathcal{L}$, która spełnia powyższe warunki: $\mathcal{L} \neq \emptyset$ i $\mathcal{L} \neq \text{RE}$.

2. **Definiujemy funkcję redukcji** $f$:
   - Dla każdego paru opisu maszyny $\langle M, x \rangle$ z języka H (który akceptuje wejście $x$), tworzymy maszynę N.
   - Maszyna N działa tak, że dla wejścia y:
     - Wykonuje obliczenia na wejściu $mx$.
     - Jeśli $mx$ akceptuje, to N akceptuje.
     - Jeśli $mx$ odrzuca, to N odrzuca.

3. **Poprawność redukcji**:
   - Jeśli $mx$ akceptuje, a $my$ akceptuje, to N(y) akceptuje.
   - Jeśli $mx$ akceptuje, ale $my$ odrzuca, to N(y) odrzuca.
   - Jeśli $mx$ nie akceptuje, to N(y) odrzuca.

4. **Twierdzenie**:
   - Ponieważ język H jest nierozstrzygalny i redukuje się do $B_{\mathcal{L}}$, wynika, że $B_{\mathcal{L}}$ musi być również nierozstrzygalny.

### Przykład Redukcji

Niech $L(M) = \{ w \mid M(w) \text{ akceptuje z pustym wejściem} \}$. Chcemy pokazać, że ten język jest nierozstrzygalny.

1. **Definiujemy maszynę Turinga N**:
   - Maszyna N akceptuje opis maszyny M, jeśli M akceptuje z pustym wejściem.

2. **Redukcja**:
   - Dla każdego opisu maszyny M tworzymy maszynę N, która dla wejścia y:
     - Wykonuje obliczenia na wejściu $my$.
     - Jeśli M akceptuje z pustym wejściem, N akceptuje.
     - Jeśli M nie akceptuje z pustym wejściem, N odrzuca.

3. **Poprawność redukcji**:
   - Jeśli M akceptuje z pustym wejściem, a N(y) akceptuje, to N(y) akceptuje.
   - Jeśli M akceptuje z pustym wejściem, ale N(y) odrzuca, to N(y) odrzuca.
   - Jeśli M nie akceptuje z pustym wejściem, to N(y) odrzuca.

Stąd pokazaliśmy, że język L jest nierozstrzygalny, ponieważ redukuje się do języka B, który jest rozstrzygalny.

### Podsumowanie

Twierdzenie Rice'a pokazuje, że wielu problemów dotyczące własności języków Turinga są nierozstrzygalne. Dowód polega na redukcji problemu stopu (nierzozstrzygalnego) do problemu określającego język o danym własności.