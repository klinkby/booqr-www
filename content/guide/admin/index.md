---
title: Vejledning for administratorer
description: 'Vejledning til booqr-appen for administratorer: roller, ydelser, lokationer, log og sikkerhedskopi.'
layout: guide
draft: false
anchors: [admin-contacts-edit-change-role, admin-services, admin-services-new, admin-services-edit, admin-locations, admin-locations-new, admin-locations-edit, admin-advanced, admin-log]
---

Denne vejledning er kun til administratorer. Alt i [vejledningen for medarbejdere](/guide/employee/) og [vejledningen for kunder](/guide/) gælder også for dig.

Tandhjulet til højre for **Min profil** i topmenuen åbner en menu med **Ydelser**, **Lokationer** og **Avanceret**. På en telefon står de tre direkte i menuen.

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
