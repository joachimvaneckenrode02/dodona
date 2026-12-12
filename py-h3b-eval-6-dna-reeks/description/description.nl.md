# DNA-reeks

<p style="text-align: center;"><img src="media/banner.svg" alt="DNA-reeks" width="90%"></p>

## Gegeven

Een stuk DNA wordt geschreven als een reeks van de letters **A, C, G en T**.
Onderzoekers zoeken de langste plaats waar **dezelfde letter** meerdere keren na elkaar staat.

In `ACGGGTTA` is dat `GGG`: de letter G staat daar 3 keer na elkaar.

Zijn er meerdere even lange herhalingen, dan telt de **eerste**.

## Invoer

| Volgorde | Gegeven | Type |
|:--:|:--|:--|
| 1 | een stuk DNA | tekst |
{: .table}

## Gevraagd

Het programma toont welke letter de langste herhaling vormt en hoe lang die herhaling is.

## Voorbeelden

### Voorbeeld 1

Bij de invoer:

```text
ACGGGTTA
```

verschijnt:

```text
Letter: G
Lengte: 3
```

### Voorbeeld 2

Bij de invoer:

```text
TTACCGGA
```

verschijnt:

```text
Letter: T
Lengte: 2
```

### Voorbeeld 3

Bij de invoer:

```text
ACGT
```

verschijnt:

```text
Letter: A
Lengte: 1
```

Test je programma eventueel eerst in [Papyros](https://papyros.dodona.be/).
