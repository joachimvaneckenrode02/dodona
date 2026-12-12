# Lening afbetalen

<p style="text-align: center;"><img src="media/banner.svg" alt="Lening afbetalen" width="90%"></p>

## Gegeven

Je leent geld bij de bank om een scooter te kopen. Elke maand gebeurt er twee keer iets, in deze volgorde:

1. De bank telt de **interest van die maand** bij je schuld. Die maandinterest is één twaalfde van de jaarinterest op de schuld van dat moment.
2. Jij betaalt een **vast bedrag** af. Is je schuld kleiner dan dat vaste bedrag, dan betaal je alleen wat er nog overblijft.

De lening is afbetaald zodra je schuld 0 is. Het vaste bedrag is altijd groter dan de interest van een maand.

## Invoer

| Volgorde | Gegeven | Type |
|:--:|:--|:--|
| 1 | het geleende bedrag in euro | kommagetal |
| 2 | de jaarinterest in procent | kommagetal |
| 3 | het vaste bedrag dat je elke maand afbetaalt in euro | kommagetal |
{: .table}

## Gevraagd

Het programma toont na hoeveel maanden de lening afbetaald is.

Daarna toont het programma hoeveel interest je in totaal betaalde en hoe groot de laatste afbetaling was.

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
Laatste afbetaling: 111.12 euro
```

Na maand 1 is de schuld 1000 + 5 − 300 = 705 euro. Na maand 2 is dat 705 + 3.525 − 300 = 408.525 euro, na maand 3 nog 110.57 euro.
In maand 4 komt daar nog 0.55 euro interest bij en betaal je de rest af.

### Voorbeeld 2

Bij de invoer:

```text
2500
4.5
150
```

verschijnt:

```text
Aantal maanden: 18
Totale interest: 86.43 euro
Laatste afbetaling: 36.43 euro
```

Test je programma eventueel eerst in [Papyros](https://papyros.dodona.be/).
