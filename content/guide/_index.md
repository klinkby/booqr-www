---
title: Brugervejledning
description: 'Vejledning til booqr-appen for kunder: bestil en tid, log ind og administrer din profil.'
layout: guide
draft: false
processes:
- title: Overalt
  screens:
  - title: Menulinje
    path: alle sider
    slug: header
    role: Anonym
    summary: Menulinjen følger dig på alle sider og viser kun de links, din rolle giver adgang til. Her logger du ind og ud og skifter sprog, hvorefter siden genindlæses.
    screenshot: mobile-header-signed-out
    commands:
    - Plan (medarbejder)
    - Kontakter (medarbejder)
    - Ydelser
    - Lokationer
    - Log (admin)
    - Min profil
    - Log ind
    - Log ud
    - English/Dansk
    - Vilkår og betingelser
- title: Bestil en tid
  screens:
  - title: Vælg en ydelse
    path: /
    slug: home
    role: Anonym
    summary: Her ser du klinikkens ydelser med navn, beskrivelse og varighed. Du vælger den ydelse, du vil bestille tid til, og kommer videre til næste trin i bestillingen.
    screenshot: home-switch-to-danish
    commands:
    - Vælg ydelse
  - title: Hvor?
    path: /book/{ydelse}
    slug: book-service-location
    role: Anonym
    summary: Her vælger du, på hvilken lokation du vil have din tid. Hvis klinikken kun har én lokation, springes dette trin over, og du går direkte videre.
    commands:
    - Vælg lokation
    - ← Tilbage
  - title: Med hvem?
    path: /book/{ydelse}?location=…
    slug: book-service-employee
    role: Anonym
    summary: Her vælger du den medarbejder, du vil have tid hos. Hvis der kun er én medarbejder at vælge imellem, springes trinnet over, og du kommer videre til dag og tid.
    commands:
    - Vælg medarbejder
    - ← Tilbage
  - title: Dag og tid
    path: /book/{ydelse}?location=…&employee=…&date=…
    slug: book-service-times
    role: Anonym
    summary: Du bladrer mellem måneder, vælger en dag og derefter et tidspunkt. Kun ledige tider vises, orange dage har få tider tilbage, og uden ledige dage står der Ingen datoer tilgængelige.
    screenshot: book-service-times
    commands:
    - Forrige måned
    - Næste måned
    - Vælg dag
    - Vælg tidspunkt
    - ← Tilbage
  - title: Login eller tilmelding
    path: /book/{ydelse}/confirm?vacancy=…&start=…
    slug: book-service-confirm-auth-gate
    role: Anonym
    summary: Er du ikke logget ind, skal du først logge ind eller oprette en konto. Tiden er ikke reserveret, før du har bestilt, og du bliver på siden under login.
    screenshot: book-service-confirm-auth-gate
    commands:
    - Log ind
    - Opret en konto
    - Glemt din adgangskode?
    - ← Tilbage
  - title: Bekræft aftale
    path: /book/{ydelse}/confirm?vacancy=…&start=…
    slug: book-service-confirm
    role: Kunde
    summary: Du gennemgår din aftale, accepterer afbestillingspolitikken og kan skrive en valgfri note til medarbejderen, dog uden helbredsoplysninger. Til sidst bestiller du. Medarbejdere, der bestiller for en kunde, bruger samme skærm.
    screenshot: book-service-confirm
    commands:
    - Jeg accepterer (afbestillingspolitik)
    - Valgfri noter til medarbejderen
    - Bestil nu
    - ← Tilbage
  - title: Tid optaget
    path: /book/{ydelse}/conflict?date=…
    slug: book-service-conflict
    role: Kunde
    summary: Hvis en anden nåede at bestille tiden før dig, ender du her. Du kan vælge et andet tidspunkt samme dag eller springe til en anden dag.
    screenshot: book-service-conflict
    commands:
    - Vælg et andet tidspunkt den dag
    - Vælg en anden dag
  - title: Tak for bestillingen
    path: /book/done
    slug: book-done
    role: Kunde
    summary: Du får straks en bekræftelse på e-mail, og dagen før din tid sender vi en påmindelse klokken 18:00. Herfra kan du se dine bookinger eller bestille en ny tid.
    screenshot: book-done
    commands:
    - Mine bookinger
    - Bestil en ny tid
- title: Konto og adgangskode
  screens:
  - title: Log ind
    path: /login
    slug: login
    role: Anonym
    summary: Du logger ind med e-mail og adgangskode. Bagefter sendes du tilbage til den side, du kom fra, ellers til Min profil. Her kan du også oprette konto eller nulstille adgangskoden.
    screenshot: login
    commands:
    - Log ind
    - Opret en konto
    - Glemt din adgangskode?
  - title: Opret konto
    path: /login
    slug: login-sign-up
    role: Anonym
    summary: Du opretter en konto med navn, e-mail og telefon og accepterer vilkår og betingelser. Du får et aktiveringslink på e-mail, der gælder i 24 timer, og kontoen får rollen Kunde.
    screenshot: book-service-confirm-sign-up
    commands:
    - Opret konto
    - Log ind
    - vilkår og betingelser
  - title: Glemt adgangskode
    path: /change-password
    slug: change-password
    role: Anonym
    summary: Har du glemt din adgangskode, skriver du din e-mail og beder om nulstilling. Du får et link på e-mail, som kun gælder i to timer.
    screenshot: change-password
    commands:
    - Anmod om nulstilling af adgangskode
  - title: Ny adgangskode
    path: /change-password?action=…&expires=…
    slug: change-password-change
    role: Anonym
    summary: Du vælger en ny adgangskode med mindst otte tegn, store og små bogstaver, tal og specialtegn. Linket virker kun én gang; er det udløbet, beder du om et nyt.
    screenshot: change-password-change
    commands:
    - Skift adgangskode
- title: Min profil
  screens:
  - title: Min profil
    path: /profile
    slug: profile
    role: Kunde
    summary: Du ser dine bookinger i kalenderen og kan duplikere, ombooke eller annullere dem; kunder kun senest 24 timer før. Du kan rette dine oplysninger, kopiere kalenderlink og hente dine data.
    screenshot: profile-booking-menu-open
    commands:
    - Book
    - Forrige år
    - Næste år
    - Dupliker booking
    - 'Ombook (kunder: senest 24 timer før)'
    - 'Annuller booking (kunder: senest 24 timer før)'
    - Kopiér kalenderlink
    - Opdater
    - Download mine data (GDPR-takeout)
---

Her får du overblik over skærmene i booqr-appen, ordnet efter, hvad du vil opnå. Vejledningen er til dig som kunde. Appen findes på klinikkens egen adresse, for eksempel `klinik.booqr.dk`.

Hvad du kan se og gøre, afhænger af din rolle:

Anonym
: Uden login.

Kunde
: Logget ind.

Skærmbillederne stammer fra appens automatiske tests med testdata og viser for det meste den engelske version.

Er du medarbejder? Se [vejledning for medarbejdere](/guide/employee/).
