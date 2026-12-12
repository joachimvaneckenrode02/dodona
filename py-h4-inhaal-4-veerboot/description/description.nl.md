# Veerboot

<p style="text-align: center;"><img src="media/banner.svg" alt="Veerboot" width="90%"></p>

## Gegeven

Voor een veerboot staat een rij voertuigen. Ze rijden één voor één aan boord. De veerman meet telkens de lengte van het voertuig dat wil oprijden.

- Zou de rij aan boord door dat voertuig **langer** worden dan de laadruimte, dan mag dat voertuig niet meer mee en vertrekt de boot.
- Staat er geen voertuig meer in de rij, dan is de invoer **0** en vertrekt de boot ook.

## Invoer

| Volgorde | Gegeven | Type |
|:--:|:--|:--|
| 1 | de lengte van de laadruimte in decimeter | geheel getal |
| 2 | daarna telkens de lengte van het volgende voertuig in decimeter, tot de boot vertrekt | geheel getal |
{: .table}

## Gevraagd

Het programma toont hoeveel voertuigen er aan boord staan en hoe lang ze samen zijn.

Daarna toont het programma waarom de boot vertrok: omdat de boot vol is, of omdat iedereen mee kon.

## Voorbeelden

### Voorbeeld 1

Bij de invoer:

```text
200
45
42
48
61
39
0
```

verschijnt:

```text
Voertuigen aan boord: 4
Totale lengte: 196 dm
De boot is vol.
```

### Voorbeeld 2

Bij de invoer:

```text
300
45
42
48
0
```

verschijnt:

```text
Voertuigen aan boord: 3
Totale lengte: 135 dm
Iedereen kan mee.
```

Test je programma eventueel eerst in [Papyros](https://papyros.dodona.be/).
