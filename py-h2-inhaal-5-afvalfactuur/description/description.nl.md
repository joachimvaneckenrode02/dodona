# Afvalfactuur

<p style="text-align: center;"><img src="media/banner.svg" alt="Afvalfactuur" width="90%"></p>

## Gegeven

Een gezin betaalt voor de afvalophaling een **vaste vergoeding van 30 euro** per jaar. Daar komt het gewicht van het restafval bij.
Hoe meer afval een gezin meegeeft, hoe duurder elke extra kilogram wordt.

Elk gezinslid heeft recht op **50 kg basisafval**. Een gezin van 3 personen heeft dus 150 kg basisafval.

| Deel van het afval | Prijs per kg |
|:--|:--|
| het basisafval | 0.15 euro |
| het deel boven het basisafval, tot het dubbele van het basisafval | 0.3 euro |
| het deel boven het dubbele van het basisafval | 0.6 euro |
{: .table}

Het duurdere tarief geldt alleen voor het deel van het afval dat in die schijf valt.

## Invoer

| Volgorde | Gegeven | Type |
|:--:|:--|:--|
| 1 | het aantal gezinsleden | geheel getal |
| 2 | het gewicht van het afval in kg | geheel getal |
{: .table}

## Gevraagd

Het programma toont het totale bedrag op de afvalfactuur.

{: .callout.callout-info}
> #### Afronden
> Rond het bedrag af op 2 cijfers na de komma.

## Voorbeelden

### Voorbeeld 1

Bij de invoer:

```text
4
163
```

verschijnt:

```text
Te betalen: 54.45 euro
```

### Voorbeeld 2

Bij de invoer:

```text
3
200
```

verschijnt:

```text
Te betalen: 67.5 euro
```

Het gezin heeft 150 kg basisafval. De factuur is 30 + 150 × 0.15 + 50 × 0.3 = 67.5 euro.

### Voorbeeld 3

Bij de invoer:

```text
2
260
```

verschijnt:

```text
Te betalen: 111.0 euro
```

Test je programma eventueel eerst in [Papyros](https://papyros.dodona.be/).
