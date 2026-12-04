---
title: Vejledning for administratorer
description: 'Vejledning til booqr-appen for administratorer: roller, ydelser, lokationer, log og sikkerhedskopi.'
layout: guide
draft: false
processes:
- title: Kontakter
  screens:
  - title: Skift rolle
    path: /admin/contacts/{id}
    slug: admin-contacts-edit-change-role
    role: Admin
    summary: Som admin ændrer du en kontakts rolle. Kontakten bliver logget ud på alle enheder. Du kan ikke nedgradere en med fremtidige kalenderposter og heller ikke ændre din egen rolle.
    screenshot: admin-contacts-edit-change-role
    commands:
    - Skift rolle
    - Annuller
- title: Ydelser
  screens:
  - title: Ydelser
    path: /admin/services
    slug: admin-services
    role: Admin
    summary: Som admin ser du klinikkens ydelser i en liste. Du kan oprette en ny ydelse, rette en eksisterende eller slette en, du ikke længere tilbyder.
    screenshot: admin-services
    commands:
    - Opret ydelse
    - Rediger
    - Slet
  - title: Opret ydelse
    path: /admin/services/new
    slug: admin-services-new
    role: Admin
    summary: Du opretter en ny ydelse ved at udfylde navn, varighed og beskrivelse og vælge de medarbejdere, der udfører den. Gem med Opret, eller fortryd med Annuller.
    screenshot: admin-services-new
    commands:
    - Opret
    - Annuller
  - title: Rediger ydelse
    path: /admin/services/{id}
    slug: admin-services-edit
    role: Admin
    summary: Du ændrer en eksisterende ydelses navn, varighed, beskrivelse eller medarbejdere. Gem ændringerne med Opdater, eller vend tilbage til listen uden at gemme ved at vælge Annuller.
    screenshot: admin-services-edit
    commands:
    - Opdater
    - Annuller
- title: Lokationer
  screens:
  - title: Lokationer
    path: /admin/locations
    slug: admin-locations
    role: Admin
    summary: Som admin ser du klinikkens lokationer i en liste, som du kan bladre i. Du kan oprette en ny lokation, rette en eksisterende eller slette en lokation, du ikke bruger.
    screenshot: admin-locations-menu-open
    commands:
    - Opret lokation
    - Rediger
    - Slet
    - Forrige
    - Næste
  - title: Opret lokation
    path: /admin/locations/new
    slug: admin-locations-new
    role: Admin
    summary: Du opretter en ny lokation ved at udfylde oplysningerne i formularen. Gem lokationen med Opret, eller fortryd med Annuller, hvis du ikke vil tilføje den til klinikkens liste.
    screenshot: admin-locations-new
    commands:
    - Opret
    - Annuller
  - title: Rediger lokation
    path: /admin/locations/{id}
    slug: admin-locations-edit
    role: Admin
    summary: Du retter en eksisterende lokations oplysninger i formularen. Gem ændringerne med Opdater, eller vend tilbage til listen uden at ændre noget ved at vælge Annuller.
    screenshot: admin-locations-edit
    commands:
    - Opdater
    - Annuller
- title: Administration
  screens:
  - title: Log
    path: /admin/log
    slug: admin-log
    role: Admin
    summary: Som admin ser du, hvem der har oprettet, ændret eller slettet hvad, også eksport og import. Du vælger en startdato, bladrer mellem siderne og følger en bruger til kontakten.
    screenshot: admin-log
    commands:
    - Fra
    - Forrige
    - Næste
    - Bruger (link til kontakt)
  - title: Sikkerhedskopi
    path: /profile
    slug: profile-restore-backup
    role: Admin
    summary: Som admin henter du organisationens sikkerhedskopi, som kun rummer kommende bookinger. Ved gendannelse viser et eksempel først, hvad der oprettes, matches og springes over; eksisterende data bevares.
    screenshot: profile-restore-backup
    commands:
    - Download organisationens sikkerhedskopi
    - Gendan sikkerhedskopi (avanceret)
    - Annuller
    - Gendan
---

Denne vejledning er kun til administratorer. Alt det, der står i [vejledningen for medarbejdere](/guide/employee/) og [vejledningen for kunder](/guide/), gælder også for dig.
