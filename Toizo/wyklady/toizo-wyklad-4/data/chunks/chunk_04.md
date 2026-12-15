## Redukcja języków

Redukcja języków jest narzędziem służącym do porównywania trudności rozwiązywania problemów przez maszyny Turinga. W kontekście twierdzenia Rice'a, redukcja pokazuje relację wzajemną między językami, umożliwiając ocenę ich nierozstrzygalności.

### Definicja redukcji

Redukcja języków $A$ do języka $B$, oznaczana jako $A \leq_m B$, polega na znalezieniu obliczalnej funkcji $f$ takiej, że:
- Jeśli $x \in A$, to $f(x) \in B$
- Jeśli $x \notin A$, to $f(x) \notin B$

### Przykład redukcji

Niech:
- $A = \{ \langle M \rangle \mid M \text{ uruchomiona z pustym wejściem akceptuje} \}$
- $B = \{ \langle N \rangle \mid L(N) = \Sigma^* \}$

Pokażemy, że $A \leq_m B$. Definiujemy funkcję $f: A \to B$:
$$ f(\langle M \rangle) = \langle N \rangle $$
gdzie:
- Maszyna $N(x)$ działa według następującego algorytmu:
  - Zmaszuje taśmę wejściową.
  - Wykonuje obliczenia tak jak maszyna $M$.
  - Jeśli $M$ akceptuje, to $N$ akceptuje. Jeśli $M$ odrzuca, to $N$ odrzuca.

#### Dowód poprawności redukcji

1. **Jeśli $\langle M \rangle \in A$:**
   - Maszyna $M$ akceptuje puste wejście.
   - Nasza nowa maszyna $N$ po zmaszowaniu wejścia wykonuje te same operacje co $M$.
   - Ponieważ $M$ akceptuje, $N$ również akceptuje.
   - Stąd $L(f(\langle M \rangle)) = L(N) = \Sigma^*$, czyli $\langle N \rangle \in B$.

2. **Jeśli $\langle M \rangle \notin A$:**
   - Maszyna $M$ nie akceptuje pustego wejścia.
   - Nasza nowa maszyna $N$ po zmaszowaniu wejścia wykonuje te same operacje co $M$.
   - Ponieważ $M$ odrzuca, $N$ również odrzuca.
   - Stąd $L(f(\langle M \rangle)) = L(N) = \emptyset$, czyli $\langle N \rangle \notin B$.

### Przykładowy dowód redukcji

Zdefiniowaliśmy funkcję redukcji:
$$ f: A \to B $$
gdzie:
- $f(\langle M \rangle) = \langle N \rangle$
  - Maszyna $N(x)$ działa według następującego algorytmu:
    - Zmaszuje taśmę wejściową.
    - Wykonuje obliczenia tak jak maszyna $M$.
    - Jeśli $M$ akceptuje, to $N$ akceptuje. Jeśli $M$ odrzuca, to $N$ odrzuca.

Dla każdego słowa $x$:
- Jeśli $M$ akceptuje epsilon, to $N$ akceptuje wszystkie słowa ($\Sigma^*$).
- Jeśli $M$ nie akceptuje epsilon, to $N$ odrzuca wszystkie słowa ($\emptyset$).

Stąd pokazaliśmy, że $A \leq_m B$. Redukcja jest poprawna, ponieważ zachodzi relacja wzajemna między językami $A$ i $B$.

### Przechodniość redukcji

Redukcje języków są przechodnie. Jeśli mamy języki $A$, $B$, i $C$, oraz:
$$ A \leq_m B $$
$$ B \leq_m C $$

To z tego wynika, że:
$$ A \leq_m C $$

Dowód:
- Niech $f_{AB}$ będzie funkcją redukcji z $A$ do $B$.
- Niech $f_{BC}$ będzie funkcją redukcji z $B$ do $C$.
- Definiujemy funkcję $f_{AC} = f_{BC} \circ f_{AB}$ (skompozycja funkcji), która jest redukcją z $A$ do $C$.

W ten sposób pokazaliśmy, że redukcje języków są przechodnie.