# Regenperiode

<p style="text-align: center;"><img src="media/banner.svg" alt="Regenperiode" width="90%"></p>

## Gegeven

Een weerstation noteert het weer van elke dag met één letter: **Z** (zon), **B** (bewolkt), **R** (regen) of **S** (sneeuw).
Weerkundigen zoeken de langste periode waarin het weer **elke dag hetzelfde** was.

In `ZBRRRSSZ` is dat `RRR`: het regende daar 3 dagen na elkaar.

Zijn er meerdere even lange periodes, dan telt de **eerste**.

## Invoer

| Volgorde | Gegeven | Type |
|:--:|:--|:--|
| 1 | het weer van een aantal dagen | tekst |
{: .table}

## Gevraagd

Het programma toont welke letter de langste periode vormt en hoeveel dagen die periode duurde.

## Voorbeelden

### Voorbeeld 1

Bij de invoer:

```text
ZBRRRSSZ
```

verschijnt:

```text
Weer: R
Dagen: 3
```

### Voorbeeld 2

Bij de invoer:

```text
SSZBBRRZ
```

verschijnt:

```text
Weer: S
Dagen: 2
```

### Voorbeeld 3

Bij de invoer:

```text
ZBRS
```

verschijnt:

```text
Weer: Z
Dagen: 1
```

Test je programma eventueel eerst in [Papyros](https://papyros.dodona.be/).
