---
title: Vejledning for administratorer
description: 'Vejledning til booqr-appen for administratorer: overblik, roller, ydelser, lokationer, log og sikkerhedskopi.'
layout: guide
draft: false
anchors: [admin-overview, admin-contacts-edit-change-role, admin-services, admin-services-new, admin-services-edit, admin-locations, admin-locations-new, admin-locations-edit, admin-advanced, admin-log]
---

Denne vejledning er kun til administratorer. Alt i [vejledningen for medarbejdere](/guide/employee/) og [vejledningen for kunder](/guide/) gælder også for dig.

**Overblik** står først i topmenuen. Tandhjulet til højre for **Min profil** åbner en menu med **Ydelser**, **Lokationer** og **Avanceret**. På en telefon står de tre direkte i menuen.

## Overblik {#admin-overview}

Vælg **Overblik** for at se klinikkens vigtigste tal. Kun administratorer kan se siden. Tallene hentes, når du åbner siden. Åbn den igen for at få nye tal.

- **Aftaler i dag** viser, hvor mange aftaler der begynder i dag, og hvor meget tid der stadig er ledig i dag.
- **Booket, næste 7 dage** viser bookede timer ud af de timer, I har åbnet, altså bookede og ledige tider lagt sammen. Ringen viser det samlede tal, og hver medarbejder har sin egen bjælke. Er der kun én medarbejder, ser du ikke ringen og det samlede tal. Er der ikke åbnet nogen tider, vises feltet ikke.
- **Aflyst, seneste 30 dage** går efter aftalens dato, ikke efter hvornår den blev aflyst. Flyttede aftaler tæller ikke som aflyste.
- **Nye kunder, seneste 30 dage** viser, hvor mange kunder der er oprettet. **Med booking** er, hvor mange af dem der har en booking, som ikke er aflyst.
- **Næste ledige tid** viser den første tid, der kan bookes til hver ydelse, op til cirka syv måneder frem. Står der **Ingen ledige tider**, så tjek, at ydelsen har en medarbejder, og at der er ledige tider i **Plan**, som er lange nok. Vælg ydelsens navn for at rette den.
- **Genåbnede tider, næste 30 dage** viser op til 20 tider, der er blevet ledige igen, fordi en aftale er aflyst eller flyttet. Vælg en tid for at åbne ugen i **Plan**. Er der ingen, vises feltet ikke.

**Booket og ledig tid pr. uge** viser de seneste 4 uger, denne uge og de næste 4 uger. Den mørke del af søjlen er booket tid, den lyse er ledig tid, og den stiplede linje er de bookede timer i gennemsnit for de seneste 4 uger. Den midterste søjle, med fed skrift, er denne uge. Den tæller også de aftaler med, der endnu ikke er holdt. Hold musen over en søjle for at se ugens tal. Det virker ikke på en touchskærm.

![Siden Overblik med felter for dagens aftaler, bookede timer, aflysninger, nye kunder, næste ledige tid og genåbnede tider, og nederst et søjlediagram over booket og ledig tid pr. uge](admin-overview)

## Giv en medarbejder adgang {#admin-contacts-edit-change-role}

Du bestemmer, hvad hver person må, ved at give vedkommende en rolle.

1. Gå til **Kontakter** og vælg **Rediger** ud for personen.
2. Vælg **Skift rolle** og bekræft.

Personen bliver logget ud på alle enheder. Du kan ikke gøre en person med fremtidige kalenderposter til kunde, og du kan ikke ændre din egen rolle.

![Redigering af en kontakt med dialogen Skift rolle åben](admin-contacts-edit-change-role)

## Ydelser {#admin-services}

Vælg tandhjulet, og vælg **Ydelser**. Her ser du klinikkens ydelser i en liste.

1. {{< anchor "admin-services-new" >}}Vil du oprette en ny ydelse, vælger du **Opret ydelse**. Udfyld navn, varighed og beskrivelse, og vælg de medarbejdere, der udfører den. Gem med **Opret**.
2. {{< anchor "admin-services-edit" >}}Vil du rette en ydelse, vælger du **Rediger**, ændrer navn, varighed, beskrivelse eller medarbejdere og gemmer med **Opdater**.
3. Vil du fjerne en ydelse, du ikke længere tilbyder, vælger du **Slet**.

Vil du ikke gemme dine ændringer, vælger du **Annuller**.

![Formularen til at rette en ydelse med navn, varighed, beskrivelse og medarbejdere](admin-services-edit)

## Lokationer {#admin-locations}

Vælg tandhjulet, og vælg **Lokationer**. Her ser du klinikkens lokationer i en liste, som du kan bladre i med **Forrige** og **Næste**.

1. {{< anchor "admin-locations-new" >}}Vil du oprette en ny lokation, vælger du **Opret lokation**, udfylder formularen og gemmer med **Opret**.
2. {{< anchor "admin-locations-edit" >}}Vil du rette en lokation, vælger du **Rediger**, retter oplysningerne og gemmer med **Opdater**.
3. Vil du fjerne en lokation, du ikke bruger, vælger du **Slet**.

Vil du ikke gemme dine ændringer, vælger du **Annuller**.

![Formularen til at rette en lokations oplysninger](admin-locations-edit)

## Avanceret {#admin-advanced}

Vælg tandhjulet, og vælg **Avanceret**. Her finder du sikkerhedskopien og loggen.

### Sikkerhedskopi

Du kan hente organisationens sikkerhedskopi. Den rummer kun kommende bookinger.

1. Vælg **Download organisationens sikkerhedskopi** for at hente den.
2. Vælg en fil i feltet **Gendan sikkerhedskopi** for at lægge en kopi tilbage. Et eksempel viser først, hvad der oprettes, matches og springes over.
3. Vælg **Gendan** for at gennemføre, eller **Annuller** for at stoppe.

Eksisterende data bevares.

![Siden Avanceret med dialogen Gendan sikkerhedskopi, som viser en tabel over oprettede, matchede og oversprungne elementer, og knapperne Annuller og Gendan](admin-advanced)

### Se hvem der har ændret hvad {#admin-log}

Under **Log** ser du, hvem der har oprettet, ændret eller slettet hvad, også rolleskift, eksport og import. Vælg en startdato i **Fra**, og bladr med **Forrige** og **Næste**. Hver linje viser **Tid**, **Handling**, **Entitet** og **Bruger**. Vælg en bruger for at åbne kontakten. Er entiteten en kontakt, en ydelse eller en lokation, kan du også vælge den og åbne den.

![Siden Avanceret med loggen: tid, handling, entitet og bruger](admin-log)
