# Recordtemperaturen

<p style="text-align: center;"><img src="media/banner.svg" alt="Recordtemperaturen" width="90%"></p>

## Gegeven

Een weerstation meet een aantal dagen na elkaar de temperatuur. De temperaturen kunnen ook **negatief** zijn.

## Invoer

| Volgorde | Gegeven | Type |
|:--:|:--|:--|
| 1 | het aantal metingen | geheel getal |
| 2 | daarna voor elke meting: de temperatuur in °C | kommagetal |
{: .table}

## Gevraagd

Het programma toont de hoogste en de laagste temperatuur.

Daarna toont het programma het verschil tussen die twee.

{: .callout.callout-info}
> #### Afronden
> Rond het verschil af op 1 cijfer na de komma.

## Voorbeelden

### Voorbeeld 1

Bij de invoer:

```text
5
3.5
-2
7.5
0
4
```

verschijnt:

```text
Hoogste: 7.5 °C
Laagste: -2.0 °C
Verschil: 9.5 °C
```

### Voorbeeld 2

Bij de invoer:

```text
1
-6.5
```

verschijnt:

```text
Hoogste: -6.5 °C
Laagste: -6.5 °C
Verschil: 0.0 °C
```

Test je programma eventueel eerst in [Papyros](https://papyros.dodona.be/).
