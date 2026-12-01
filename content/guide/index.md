---
title: "Brugervejledning"
description: "Overblik over skærmene i booqr-appen, ordnet efter opgave, med hvilken rolle der kræves, og hvilke kommandoer du har til rådighed."
layout: "guide"
draft: false
processes:
  - title: "Overalt"
    screens:
      - title: "Menulinje"
        path: "alle sider"
        slug: "header"
        role: "Anonym"
        summary: "Menulinjen følger dig på alle sider og viser kun de links, din rolle giver adgang til. Her logger du ind og ud og skifter sprog, hvorefter siden genindlæses."
        screenshot: "mobile-header-signed-out"
        commands: ["Plan (medarbejder)", "Kontakter (medarbejder)", "Ydelser", "Lokationer", "Log (admin)", "Min profil", "Log ind", "Log ud", "English/Dansk", "Vilkår og betingelser"]
  - title: "Bestil en tid"
    screens:
      - title: "Vælg en ydelse"
        path: "/"
        slug: "home"
        role: "Anonym"
        summary: "Her ser du klinikkens ydelser med navn, beskrivelse og varighed. Du vælger den ydelse, du vil bestille tid til, og kommer videre til næste trin i bestillingen."
        screenshot: "home-switch-to-danish"
        commands: ["Vælg ydelse"]
      - title: "Hvor?"
        path: "/book/{ydelse}"
        slug: "book-service-location"
        role: "Anonym"
        summary: "Her vælger du, på hvilken lokation du vil have din tid. Hvis klinikken kun har én lokation, springes dette trin over, og du går direkte videre."
        commands: ["Vælg lokation", "← Tilbage"]
      - title: "Med hvem?"
        path: "/book/{ydelse}?location=…"
        slug: "book-service-employee"
        role: "Anonym"
        summary: "Her vælger du den medarbejder, du vil have tid hos. Hvis der kun er én medarbejder at vælge imellem, springes trinnet over, og du kommer videre til dag og tid."
        commands: ["Vælg medarbejder", "← Tilbage"]
      - title: "Dag og tid"
        path: "/book/{ydelse}?location=…&employee=…&date=…"
        slug: "book-service-times"
        role: "Anonym"
        summary: "Du bladrer mellem måneder, vælger en dag og derefter et tidspunkt. Kun ledige tider vises, orange dage har få tider tilbage, og uden ledige dage står der Ingen datoer tilgængelige."
        screenshot: "book-service-times"
        commands: ["Forrige måned", "Næste måned", "Vælg dag", "Vælg tidspunkt", "← Tilbage"]
      - title: "Login eller tilmelding"
        path: "/book/{ydelse}/confirm?vacancy=…&start=…"
        slug: "book-service-confirm-auth-gate"
        role: "Anonym"
        summary: "Er du ikke logget ind, skal du først logge ind eller oprette en konto. Tiden er ikke reserveret, før du har bestilt, og du bliver på siden under login."
        screenshot: "book-service-confirm-auth-gate"
        commands: ["Log ind", "Opret en konto", "Glemt din adgangskode?", "← Tilbage"]
      - title: "Bekræft aftale"
        path: "/book/{ydelse}/confirm?vacancy=…&start=…"
        slug: "book-service-confirm"
        role: "Kunde"
        summary: "Du gennemgår din aftale, accepterer afbestillingspolitikken og kan skrive en valgfri note til medarbejderen, dog uden helbredsoplysninger. Til sidst bestiller du. Medarbejdere, der bestiller for en kunde, bruger samme skærm."
        screenshot: "book-service-confirm"
        commands: ["Jeg accepterer (afbestillingspolitik)", "Valgfri noter til medarbejderen", "Bestil nu", "← Tilbage"]
      - title: "Tid optaget"
        path: "/book/{ydelse}/conflict?date=…"
        slug: "book-service-conflict"
        role: "Kunde"
        summary: "Hvis en anden nåede at bestille tiden før dig, ender du her. Du kan vælge et andet tidspunkt samme dag eller springe til en anden dag."
        screenshot: "book-service-conflict"
        commands: ["Vælg et andet tidspunkt den dag", "Vælg en anden dag"]
      - title: "Tak for bestillingen"
        path: "/book/done"
        slug: "book-done"
        role: "Kunde"
        summary: "Du får straks en bekræftelse på e-mail, og dagen før din tid sender vi en påmindelse klokken 18:00. Herfra kan du se dine bookinger eller bestille en ny tid."
        screenshot: "book-done"
        commands: ["Mine bookinger", "Bestil en ny tid"]
  - title: "Konto og adgangskode"
    screens:
      - title: "Log ind"
        path: "/login"
        slug: "login"
        role: "Anonym"
        summary: "Du logger ind med e-mail og adgangskode. Bagefter sendes du tilbage til den side, du kom fra, ellers til Min profil. Her kan du også oprette konto eller nulstille adgangskoden."
        screenshot: "login"
        commands: ["Log ind", "Opret en konto", "Glemt din adgangskode?"]
      - title: "Opret konto"
        path: "/login"
        slug: "login-sign-up"
        role: "Anonym"
        summary: "Du opretter en konto med navn, e-mail og telefon og accepterer vilkår og betingelser. Du får et aktiveringslink på e-mail, der gælder i 24 timer, og kontoen får rollen Kunde."
        screenshot: "book-service-confirm-sign-up"
        commands: ["Opret konto", "Log ind", "vilkår og betingelser"]
      - title: "Glemt adgangskode"
        path: "/change-password"
        slug: "change-password"
        role: "Anonym"
        summary: "Har du glemt din adgangskode, skriver du din e-mail og beder om nulstilling. Du får et link på e-mail, som kun gælder i to timer."
        screenshot: "change-password"
        commands: ["Anmod om nulstilling af adgangskode"]
      - title: "Ny adgangskode"
        path: "/change-password?action=…&expires=…"
        slug: "change-password-change"
        role: "Anonym"
        summary: "Du vælger en ny adgangskode med mindst otte tegn, store og små bogstaver, tal og specialtegn. Linket virker kun én gang; er det udløbet, beder du om et nyt."
        screenshot: "change-password-change"
        commands: ["Skift adgangskode"]
  - title: "Min profil"
    screens:
      - title: "Min profil"
        path: "/profile"
        slug: "profile"
        role: "Kunde"
        summary: "Du ser dine bookinger i kalenderen og kan duplikere, ombooke eller annullere dem; kunder kun senest 24 timer før. Du kan rette dine oplysninger, kopiere kalenderlink og hente dine data."
        screenshot: "profile-booking-menu-open"
        commands: ["Book", "Forrige år", "Næste år", "Dupliker booking", "Ombook (kunder: senest 24 timer før)", "Annuller booking (kunder: senest 24 timer før)", "Kopiér kalenderlink", "Opdater", "Download mine data (GDPR-takeout)"]
  - title: "Planlægning"
    screens:
      - title: "Plan"
        path: "/admin/plan"
        slug: "admin-plan"
        role: "Medarbejder"
        summary: "Du ser ugens ledige tider; den valgte medarbejders aftaler vises i blåt. Du kan skifte medarbejder og uge, gå til i dag og udvide dagen med seks timer."
        screenshot: "admin-plan-appointments-overlay"
        commands: ["Vælg medarbejder at vise", "Forrige uge", "Næste uge", "I dag", "Udvid timer (+6t)", "tasterne p/n/t"]
      - title: "Opret ledig tid"
        path: "/admin/plan"
        slug: "admin-plan-create-vacancy"
        role: "Medarbejder"
        summary: "Du klikker på et tomt tidsrum, justerer det ved at trække og opretter en ledig tid. Overlap på samme lokation slås sammen, og tiden kan aldrig ligge over en booking."
        screenshot: "admin-plan-create-vacancy"
        commands: ["Opret ledig tid", "Annuller"]
      - title: "Ledig tid"
        path: "/admin/plan"
        slug: "admin-plan-view-vacancy"
        role: "Medarbejder"
        summary: "Du ser detaljerne for en ledig tid i planen og kan slette den. Er tiden booket, kan du ikke slette den; annuller først bookingen, og slet derefter den ledige tid."
        screenshot: "admin-plan-view-vacancy"
        commands: ["Slet", "Annuller"]
      - title: "Aftaledetaljer"
        path: "/admin/plan"
        slug: "admin-plan-appointment-details"
        role: "Medarbejder"
        summary: "Her ser du kundens kontaktoplysninger og eventuel note til en aftale. Du kan duplikere, ombooke eller annullere bookingen, og som medarbejder er du ikke bundet af 24-timersgrænsen, der gælder kunder."
        screenshot: "admin-plan-appointment-menu-open"
        commands: ["Dupliker booking", "Ombook", "Annuller booking", "Luk"]
  - title: "Kontakter"
    screens:
      - title: "Kontakter"
        path: "/admin/contacts"
        slug: "admin-contacts"
        role: "Medarbejder"
        summary: "Du søger efter navn og filtrerer kontakter på rolle. Fra listen kan du booke, rette og oprette kontakter; admin kan også slette. Et klik på navnet viser kontaktens kommende aftaler."
        screenshot: "admin-contacts"
        commands: ["Opret kontakt", "Skift kontaktfiltre", "Søg efter navn", "Rolle", "Book", "Rediger", "Slet (admin)", "Forrige", "Næste"]
      - title: "Opret kontakt"
        path: "/admin/contacts/new"
        slug: "admin-contacts-new"
        role: "Medarbejder"
        summary: "Du opretter en ny kontakt, så du som medarbejder kan booke tid på kundens vegne. Udfyld oplysningerne og vælg Opret, eller fortryd med Annuller, hvis du ikke vil gemme kontakten."
        screenshot: "admin-contacts-new"
        commands: ["Opret", "Annuller"]
      - title: "Rediger kontakt"
        path: "/admin/contacts/{id}"
        slug: "admin-contacts-edit"
        role: "Medarbejder"
        summary: "Du retter en kontakts oplysninger og gemmer dem med Opdater, eller dropper ændringerne med Annuller. E-mailadressen vises som et link og kan ikke redigeres her."
        screenshot: "admin-contacts-edit"
        commands: ["Opdater", "Annuller"]
      - title: "Skift rolle"
        path: "/admin/contacts/{id}"
        slug: "admin-contacts-edit-change-role"
        role: "Admin"
        summary: "Som admin ændrer du en kontakts rolle. Kontakten bliver logget ud på alle enheder. Du kan ikke nedgradere en med fremtidige kalenderposter og heller ikke ændre din egen rolle."
        screenshot: "admin-contacts-edit-change-role"
        commands: ["Skift rolle", "Annuller"]
      - title: "Kommende aftaler"
        path: "/admin/contacts/{id}/bookings"
        slug: "admin-contact-bookings"
        role: "Medarbejder"
        summary: "Du ser en kontakts kommende aftaler fra nu og frem i en kalender. Herfra kan du booke tid for kontakten, duplikere, ombooke eller annullere en aftale og bladre mellem år."
        screenshot: "admin-contact-bookings"
        commands: ["Book", "Dupliker booking", "Ombook", "Annuller booking", "Forrige år", "Næste år"]
  - title: "Ydelser"
    screens:
      - title: "Ydelser"
        path: "/admin/services"
        slug: "admin-services"
        role: "Admin"
        summary: "Som admin ser du klinikkens ydelser i en liste. Du kan oprette en ny ydelse, rette en eksisterende eller slette en, du ikke længere tilbyder."
        screenshot: "admin-services"
        commands: ["Opret ydelse", "Rediger", "Slet"]
      - title: "Opret ydelse"
        path: "/admin/services/new"
        slug: "admin-services-new"
        role: "Admin"
        summary: "Du opretter en ny ydelse ved at udfylde navn, varighed og beskrivelse og vælge de medarbejdere, der udfører den. Gem med Opret, eller fortryd med Annuller."
        screenshot: "admin-services-new"
        commands: ["Opret", "Annuller"]
      - title: "Rediger ydelse"
        path: "/admin/services/{id}"
        slug: "admin-services-edit"
        role: "Admin"
        summary: "Du ændrer en eksisterende ydelses navn, varighed, beskrivelse eller medarbejdere. Gem ændringerne med Opdater, eller vend tilbage til listen uden at gemme ved at vælge Annuller."
        screenshot: "admin-services-edit"
        commands: ["Opdater", "Annuller"]
  - title: "Lokationer"
    screens:
      - title: "Lokationer"
        path: "/admin/locations"
        slug: "admin-locations"
        role: "Admin"
        summary: "Som admin ser du klinikkens lokationer i en liste, som du kan bladre i. Du kan oprette en ny lokation, rette en eksisterende eller slette en lokation, du ikke bruger."
        screenshot: "admin-locations-menu-open"
        commands: ["Opret lokation", "Rediger", "Slet", "Forrige", "Næste"]
      - title: "Opret lokation"
        path: "/admin/locations/new"
        slug: "admin-locations-new"
        role: "Admin"
        summary: "Du opretter en ny lokation ved at udfylde oplysningerne i formularen. Gem lokationen med Opret, eller fortryd med Annuller, hvis du ikke vil tilføje den til klinikkens liste."
        screenshot: "admin-locations-new"
        commands: ["Opret", "Annuller"]
      - title: "Rediger lokation"
        path: "/admin/locations/{id}"
        slug: "admin-locations-edit"
        role: "Admin"
        summary: "Du retter en eksisterende lokations oplysninger i formularen. Gem ændringerne med Opdater, eller vend tilbage til listen uden at ændre noget ved at vælge Annuller."
        screenshot: "admin-locations-edit"
        commands: ["Opdater", "Annuller"]
  - title: "Administration"
    screens:
      - title: "Log"
        path: "/admin/log"
        slug: "admin-log"
        role: "Admin"
        summary: "Som admin ser du, hvem der har oprettet, ændret eller slettet hvad, også eksport og import. Du vælger en startdato, bladrer mellem siderne og følger en bruger til kontakten."
        screenshot: "admin-log"
        commands: ["Fra", "Forrige", "Næste", "Bruger (link til kontakt)"]
      - title: "Sikkerhedskopi"
        path: "/profile"
        slug: "profile-restore-backup"
        role: "Admin"
        summary: "Som admin henter du organisationens sikkerhedskopi, som kun rummer kommende bookinger. Ved gendannelse viser et eksempel først, hvad der oprettes, matches og springes over; eksisterende data bevares."
        screenshot: "profile-restore-backup"
        commands: ["Download organisationens sikkerhedskopi", "Gendan sikkerhedskopi (avanceret)", "Annuller", "Gendan"]
---

Her får du overblik over skærmene i booqr-appen, ordnet efter, hvad du vil opnå. Appen findes på klinikkens egen adresse, for eksempel `klinik.booqr.dk`.

Hvad du må se og gøre, afhænger af din rolle:

Anonym
: Uden login.

Kunde
: Logget ind.

Medarbejder
: Medarbejdere og administratorer.

Admin
: Kun administratorer.

Hver rolle kan alt det, som rollerne før den kan.

Skærmbillederne stammer fra appens automatiske tests med testdata og viser for det meste den engelske version.
