# Studiefonds

<p style="text-align: center;"><img src="media/banner.svg" alt="Studiefonds" width="90%"></p>

## Gegeven

Je grootouders zetten geld op een rekening voor je studies. Elke maand gebeurt er twee keer iets, in deze volgorde:

1. De bank telt de **interest van die maand** bij het saldo. Die maandinterest is één twaalfde van de jaarinterest op het saldo van dat moment.
2. Jij haalt een **vast bedrag** van de rekening. Is het saldo kleiner dan dat vaste bedrag, dan haal je alleen af wat er nog overblijft.

Het fonds is op zodra het saldo 0 is. Het vaste bedrag is altijd groter dan de interest van een maand.

## Invoer

| Volgorde | Gegeven | Type |
|:--:|:--|:--|
| 1 | het startbedrag op de rekening in euro | kommagetal |
| 2 | de jaarinterest in procent | kommagetal |
| 3 | het vaste bedrag dat je elke maand afhaalt in euro | kommagetal |
{: .table}

## Gevraagd

Het programma toont na hoeveel maanden het fonds op is.

Daarna toont het programma hoeveel interest je in totaal kreeg en hoe groot de laatste opname was.

{: .callout.callout-info}
> #### Afronden
> Rond de bedragen pas af bij het tonen, op 2 cijfers na de komma. Reken altijd verder met de niet-afgeronde waarden.

## Voorbeelden

### Voorbeeld 1

Bij de invoer:

```text
1000
6
300
```

verschijnt:

```text
Aantal maanden: 4
Totale interest: 11.12 euro
Laatste opname: 111.12 euro
```

Na maand 1 is het saldo 1000 + 5 − 300 = 705 euro. Na maand 2 is dat 705 + 3.525 − 300 = 408.525 euro, na maand 3 nog 110.57 euro.
In maand 4 komt daar nog 0.55 euro interest bij en haal je de rest af.

### Voorbeeld 2

Bij de invoer:

```text
3600
2.4
250
```

verschijnt:

```text
Aantal maanden: 15
Totale interest: 56.57 euro
Laatste opname: 156.57 euro
```

Test je programma eventueel eerst in [Papyros](https://papyros.dodona.be/).
