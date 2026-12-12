# Cijfersom

<p style="text-align: center;"><img src="media/banner.svg" alt="Cijfersom" width="90%"></p>

## Gegeven

Tel alle cijfers van een getal op. Is de uitkomst nog groter dan 9, dan tel je de cijfers van die uitkomst opnieuw op.
Dat herhaal je tot er **één cijfer** overblijft.

Voor 9875 gaat dat zo: 9 + 8 + 7 + 5 = 29, daarna 2 + 9 = 11 en ten slotte 1 + 1 = 2.

## Invoer

| Volgorde | Gegeven | Type |
|:--:|:--|:--|
| 1 | een natuurlijk getal | geheel getal |
{: .table}

## Gevraagd

Het programma toont elke stap: het getal en de som van zijn cijfers.

Daarna toont het programma het cijfer dat overblijft en hoeveel stappen er nodig waren.

## Voorbeelden

### Voorbeeld 1

Bij de invoer:

```text
9875
```

verschijnt:

```text
9875 -> 29
29 -> 11
11 -> 2
Eindcijfer: 2
Aantal stappen: 3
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
