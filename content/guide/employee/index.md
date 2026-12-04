---
title: Vejledning for medarbejdere
description: 'Vejledning til booqr-appen for medarbejdere: planlægning af ledige tider og kontakter.'
layout: guide
draft: false
processes:
- title: Planlægning
  screens:
  - title: Plan
    path: /admin/plan
    slug: admin-plan
    role: Medarbejder
    summary: Du ser ugens ledige tider; den valgte medarbejders aftaler vises i blåt. Du kan skifte medarbejder og uge, gå til i dag og udvide dagen med seks timer.
    screenshot: admin-plan-appointments-overlay
    commands:
    - Vælg medarbejder at vise
    - Forrige uge
    - Næste uge
    - I dag
    - Udvid timer (+6t)
    - tasterne p/n/t
  - title: Opret ledig tid
    path: /admin/plan
    slug: admin-plan-create-vacancy
    role: Medarbejder
    summary: Du klikker på et tomt tidsrum, justerer det ved at trække og opretter en ledig tid. Overlap på samme lokation slås sammen, og tiden kan aldrig ligge over en booking.
    screenshot: admin-plan-create-vacancy
    commands:
    - Opret ledig tid
    - Annuller
  - title: Ledig tid
    path: /admin/plan
    slug: admin-plan-view-vacancy
    role: Medarbejder
    summary: Du ser detaljerne for en ledig tid i planen og kan slette den. Er tiden booket, kan du ikke slette den; annuller først bookingen, og slet derefter den ledige tid.
    screenshot: admin-plan-view-vacancy
    commands:
    - Slet
    - Annuller
  - title: Aftaledetaljer
    path: /admin/plan
    slug: admin-plan-appointment-details
    role: Medarbejder
    summary: Her ser du kundens kontaktoplysninger og eventuel note til en aftale. Du kan duplikere, ombooke eller annullere bookingen, og som medarbejder er du ikke bundet af 24-timersgrænsen, der gælder kunder.
    screenshot: admin-plan-appointment-menu-open
    commands:
    - Dupliker booking
    - Ombook
    - Annuller booking
    - Luk
- title: Kontakter
  screens:
  - title: Kontakter
    path: /admin/contacts
    slug: admin-contacts
    role: Medarbejder
    summary: Du søger efter navn og filtrerer kontakter på rolle. Fra listen kan du booke, rette og oprette kontakter; admin kan også slette. Et klik på navnet viser kontaktens kommende aftaler.
    screenshot: admin-contacts
    commands:
    - Opret kontakt
    - Skift kontaktfiltre
    - Søg efter navn
    - Rolle
    - Book
    - Rediger
    - Slet (admin)
    - Forrige
    - Næste
  - title: Opret kontakt
    path: /admin/contacts/new
    slug: admin-contacts-new
    role: Medarbejder
    summary: Du opretter en ny kontakt, så du som medarbejder kan booke tid på kundens vegne. Udfyld oplysningerne og vælg Opret, eller fortryd med Annuller, hvis du ikke vil gemme kontakten.
    screenshot: admin-contacts-new
    commands:
    - Opret
    - Annuller
  - title: Rediger kontakt
    path: /admin/contacts/{id}
    slug: admin-contacts-edit
    role: Medarbejder
    summary: Du retter en kontakts oplysninger og gemmer dem med Opdater, eller dropper ændringerne med Annuller. E-mailadressen vises som et link og kan ikke redigeres her.
    screenshot: admin-contacts-edit
    commands:
    - Opdater
    - Annuller
  - title: Kommende aftaler
    path: /admin/contacts/{id}/bookings
    slug: admin-contact-bookings
    role: Medarbejder
    summary: Du ser en kontakts kommende aftaler fra nu og frem i en kalender. Herfra kan du booke tid for kontakten, duplikere, ombooke eller annullere en aftale og bladre mellem år.
    screenshot: admin-contact-bookings
    commands:
    - Book
    - Dupliker booking
    - Ombook
    - Annuller booking
    - Forrige år
    - Næste år
---

Denne vejledning er til medarbejdere og administratorer. Alt det, der står i [vejledningen for kunder](/guide/), gælder også for dig.

Er du administrator? Se [vejledning for administratorer](/guide/admin/) om ydelser, lokationer, roller og administration.
