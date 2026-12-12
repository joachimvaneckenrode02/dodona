# Waterfactuur

<p style="text-align: center;"><img src="media/banner.svg" alt="Waterfactuur" width="90%"></p>

## Gegeven

Een gezin betaalt voor water een **vaste vergoeding van 45 euro** per jaar. Daar komt het verbruik bij.
Hoe meer water een gezin verbruikt, hoe duurder elke extra m3 wordt.

Elk gezinslid heeft recht op **30 m3 basisverbruik**. Een gezin van 3 personen heeft dus 90 m3 basisverbruik.

| Deel van het verbruik | Prijs per m3 |
|:--|:--|
| het basisverbruik | 2.2 euro |
| het deel boven het basisverbruik, tot het dubbele van het basisverbruik | 4.4 euro |
| het deel boven het dubbele van het basisverbruik | 6.6 euro |
{: .table}

Het duurdere tarief geldt alleen voor het deel van het verbruik dat in die schijf valt.

## Invoer

| Volgorde | Gegeven | Type |
|:--:|:--|:--|
| 1 | het aantal gezinsleden | geheel getal |
| 2 | het verbruik in m3 | geheel getal |
{: .table}

## Gevraagd

Het programma toont het totale bedrag op de waterfactuur.

{: .callout.callout-info}
> #### Afronden
> Rond het bedrag af op 2 cijfers na de komma.

## Voorbeelden

### Voorbeeld 1

Bij de invoer:

```text
4
97
```

verschijnt:

```text
Te betalen: 258.4 euro
```

### Voorbeeld 2

Bij de invoer:

```text
3
120
```

verschijnt:

```text
Te betalen: 375.0 euro
```

Het gezin heeft 90 m3 basisverbruik. De factuur is 45 + 90 × 2.2 + 30 × 4.4 = 375 euro.

### Voorbeeld 3

Bij de invoer:

```text
2
150
```

verschijnt:

```text
Te betalen: 639.0 euro
```

Test je programma eventueel eerst in [Papyros](https://papyros.dodona.be/).
