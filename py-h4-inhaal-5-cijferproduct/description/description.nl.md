# Cijferproduct

<p style="text-align: center;"><img src="media/banner.svg" alt="Cijferproduct" width="90%"></p>

## Gegeven

Vermenigvuldig alle cijfers van een getal met elkaar. Is de uitkomst nog groter dan 9, dan vermenigvuldig je de cijfers van die uitkomst opnieuw.
Dat herhaal je tot er **één cijfer** overblijft.

Voor 679 gaat dat zo: 6 × 7 × 9 = 378, daarna 3 × 7 × 8 = 168, daarna 1 × 6 × 8 = 48, daarna 4 × 8 = 32 en ten slotte 3 × 2 = 6.

## Invoer

| Volgorde | Gegeven | Type |
|:--:|:--|:--|
| 1 | een natuurlijk getal | geheel getal |
{: .table}

## Gevraagd

Het programma toont elke stap: het getal en het product van zijn cijfers.

Daarna toont het programma het cijfer dat overblijft en hoeveel stappen er nodig waren.

## Voorbeelden

### Voorbeeld 1

Bij de invoer:

```text
679
```

verschijnt:

```text
679 -> 378
378 -> 168
168 -> 48
48 -> 32
32 -> 6
Eindcijfer: 6
Aantal stappen: 5
```

### Voorbeeld 2

Bij de invoer:

```text
7
```

verschijnt:

```text
Eindcijfer: 7
Aantal stappen: 0
```

Test je programma eventueel eerst in [Papyros](https://papyros.dodona.be/).
