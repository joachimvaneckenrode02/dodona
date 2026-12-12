# Medicijn

<p style="text-align: center;"><img src="media/banner.svg" alt="Medicijn" width="90%"></p>

## Gegeven

Een patiënt neemt een pil met **400 mg** werkzame stof. Elk uur breekt het lichaam een vast percentage af
van de hoeveelheid **die er op dat moment nog is**.

De dokter wil weten wanneer de hoeveelheid **onder** een bepaalde grens zakt.

## Invoer

| Volgorde | Gegeven | Type |
|:--:|:--|:--|
| 1 | het percentage dat het lichaam elk uur afbreekt | kommagetal |
| 2 | de grens in mg | kommagetal |
{: .table}

## Gevraagd

Het programma toont na elk uur de hoeveelheid die er nog is.

Het programma stopt zodra de hoeveelheid onder de grens zakt en toont na hoeveel uur dat gebeurt.

{: .callout.callout-info}
> #### Afronden
> Toon de hoeveelheid afgerond op 2 cijfers na de komma. Reken altijd verder met de niet-afgeronde hoeveelheid.

## Voorbeelden

### Voorbeeld 1

Bij de invoer:

```text
20
180
```

verschijnt:

```text
Na 1 uur: 320.0 mg
Na 2 uur: 256.0 mg
Na 3 uur: 204.8 mg
Na 4 uur: 163.84 mg
Onder de grens na 4 uur.
```

### Voorbeeld 2

Bij de invoer:

```text
10
280
```

verschijnt:

```text
Na 1 uur: 360.0 mg
Na 2 uur: 324.0 mg
Na 3 uur: 291.6 mg
Na 4 uur: 262.44 mg
Onder de grens na 4 uur.
```

Test je programma eventueel eerst in [Papyros](https://papyros.dodona.be/).
