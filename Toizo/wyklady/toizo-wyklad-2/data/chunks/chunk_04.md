## Definicje Akceptowania i Rozstrzygania Języka przez Maszynę Turinga

Definiujemy, że maszyna Turinga $M$ akceptuje język $L \subseteq \Sigma^*$, jeśli dla każdego słowa $x \in \Sigma^*$:

- Jeśli $x \in L$, to maszyna $M$ akceptuje słowo $x$.
- Jeśli $x \notin L$, to maszyna $M$ odrzuca słowo $x$.

Formalnie:

$$ M \text{ akceptuje } x \iff x \in L(M) $$

Maszyna $M$ rozstrzyga o języku $L \subseteq \Sigma^*$, jeśli:

- Akceptuje każde słowo z języka.
- Odrzuca każde słowo spoza języka.

Formalnie:

$$ M \text{ rozstrzyga o } L \iff (\forall x \in \Sigma^*) [x \in L \implies M \text{ akceptuje } x] \land (\forall x \in \Sigma^*) [x \notin L \implies M \text{ odrzuca } x] $$

## Klasa Języków RE i R

Definicje klas języków:

- **Klasa RE (rekursywnie przeliczalnych języków)**:
  $$ \text{RE} = \left\{ L \subseteq \Sigma^* \middle| (\exists M \in \mathcal{N}) [L(M) = L] \right\} $$
  
  - Zbiór języków, które są rekursywnie przeliczalne, tzn. istnieje maszyna Turinga $M$, która akceptuje język $L$.

- **Klasa R (rekursyjnych języków)**:
  $$ \text{R} = \left\{ L \subseteq \Sigma^* \middle| (\exists M \in \mathcal{N}) [M \text{ rozstrzyga o języku } L] \right\} $$
  
  - Zbiór języków, dla których istnieje maszyna Turinga, która rozstrzyga o języku.

- **Klasa coRE** (dopelnienia języków z klasy RE):
  $$ \text{coRE} = \{ \overline{L} \mid L \in \text{RE} \} $$
  
  - Zbiór języków, które są dopelnieniami języków z klasy RE.

## Diagram Relacji Klas Języków

Zbiór wszystkich języków zawiera klasę R, która jest mniejsza lub równa klasy RE. Klasy RE i coRE są symetrycznie ułożone względem zbioru wszystkich języków:

```mermaid
graph LR;
    A[Wszechobecny zbiór języków] --> B[RE];
    B --> C[R];
    B --> D[coRE];
```

## Problem Stopu i Rozstrzyganie Języka

Problem stopu polega na sprawdzeniu, czy dana maszyna Turinga na danym słowie się zatrzyma. Rozstrzyganie języka wymaga, aby maszyna akceptowała każde słowo z języka i odrzucała każde słowo spoza języka. W rozstrzyganiu języka nie ma konieczności zakończenia obliczeń na słowach spoza języka, co różni je od problemu stopu.

## Podsumowanie

Definicje akceptowania i rozstrzygania języka przez maszynę Turinga są kluczowe w teorii obliczeń. Klasa RE zawiera języki rekursywnie przeliczalne, a klasa R – język rozstrzygalnych. Klasy RE i coRE są symetrycznie ułożone względem zbioru wszystkich języków. Problemy takie jak problem stopu i rozstrzyganie języka pomagają w zrozumieniu relacji między tymi klasami.