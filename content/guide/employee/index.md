---
title: Vejledning for medarbejdere
description: 'Vejledning til booqr-appen for medarbejdere: planlægning af ledige tider og kontakter.'
layout: guide
draft: false
anchors: [admin-plan, admin-plan-create-vacancy, admin-plan-view-vacancy, admin-plan-appointment-details, admin-contacts, admin-contacts-new, admin-contacts-edit, admin-contact-bookings]
---

Her lærer du at styre planen og dine kunder. Alt i [vejledningen for kunder](/guide/) gælder også for dig. Er du administrator? Se [vejledning for administratorer](/guide/admin/) om ydelser, lokationer, roller og administration.

Tallet ved **Plan** viser, hvor mange bookinger der er oprettet i dag, og tallet ved **Kontakter**, hvor mange kontakter der er oprettet i dag. Aflyste bookinger og bookinger, der blot er flyttet fra en tidligere dag, tæller ikke med. På en telefon viser en prik på menuknappen, at der er nyt i dag.

## Din uge i planen {#admin-plan}

Under **Plan** ser du ugens ledige tider. Den valgte medarbejders aftaler vises i blåt.

- Vælg **Vælg medarbejder at vise** for at se en anden medarbejders uge.
- Brug **Forrige uge** og **Næste uge** til at bladre en uge, **4 uger tilbage** og **4 uger frem** til at springe fire uger, og **I dag** for at springe til i dag. På en telefon viser planen én dag ad gangen, og knapperne bladrer en dag eller en uge.
- Vælg **Udvid timer (+6t)** for at gøre dagen seks timer længere.

![Ugeplanen med ledige tider og en medarbejders aftaler i blåt](admin-plan-appointments-overlay)

## Gør tider ledige

Her opretter du ledige tider, som kunderne kan bestille.

1. {{< anchor "admin-plan-create-vacancy" >}}Klik på et tomt tidsrum i planen og justér det ved at trække.
2. Vælg **Opret ledig tid**. Vil du ikke gemme, vælger du **Annuller**.

Overlapper den nye tid en ledig tid på samme lokation, slås de sammen. En ledig tid kan aldrig ligge over en booking.

{{< anchor "admin-plan-view-vacancy" >}}Klik på en ledig tid for at se detaljerne. Her kan du vælge **Slet**. Er tiden booket, kan du ikke slette den. Annuller først bookingen, og slet derefter den ledige tid.

![Formularen til at oprette en ledig tid, hvor tidsrummet er markeret i planen](admin-plan-create-vacancy)

## Book for en kunde

Du kan bestille en tid på en kundes vegne. Vælg **Book** ud for kunden under **Kontakter**, eller på kundens side med kommende aftaler. Du bruger de samme skridt som en kunde, når du vælger ydelse, dag og tid og bekræfter. Findes kunden ikke endnu, opretter du først kunden, se [Find og ret en kunde](#admin-contacts).

## Flyt eller aflys en kundes tid

1. {{< anchor "admin-plan-appointment-details" >}}Klik på aftalen i planen. Den bliver markeret med en ramme, og under **Aftaledetaljer** ser du dato og tidspunkt, ydelse og varighed, kunden og kundens eventuelle **Besked**, og nederst lokation og medarbejder. Klik på kundens navn for at åbne kunden under **Kontakter**, eller på telefonikonet ved siden af for at ringe op. På en telefon åbner detaljerne nederst på skærmen.
2. Vælg **Booking-handlinger** (⋮) ved siden af tidspunktet. Vælg **Ombook** for at flytte aftalen, **Annuller booking** for at aflyse den, eller **Dupliker booking** for at bestille samme ydelse til kunden igen.
3. Vælg **Luk**, når du er færdig. På en telefon lukker du med krydset øverst.

Som medarbejder er du ikke bundet af 24-timersgrænsen, som gælder kunder.

![Aftaledetaljer for en markeret aftale med menuen åben ved tidspunktet: Dupliker booking, Ombook og Annuller booking](admin-plan-appointment-menu-open)

## Find og ret en kunde {#admin-contacts}

Under **Kontakter** finder du dine kunder.

- Skriv i **Søg efter navn**, eller vælg **Skift kontaktfiltre** og filtrér på **Rolle**.
- Bladr med **Forrige** og **Næste**.
- Vælg **Book** for at bestille en tid for kunden.
- Admin kan også vælge **Slet**.

1. {{< anchor "admin-contacts-new" >}}Vil du oprette en ny kunde, vælger du **Opret kontakt**, udfylder oplysningerne og vælger **Opret**. Så kan du booke tid for kunden. Fortryd med **Annuller**.
2. {{< anchor "admin-contacts-edit" >}}Vil du rette en kunde, vælger du **Rediger**, retter oplysningerne og vælger **Opdater**. Vil du ikke gemme, vælger du **Annuller**. E-mailadressen kan ikke redigeres.
3. {{< anchor "admin-contact-bookings" >}}Klik på kundens navn for at se kommende aftaler fra nu og frem i en kalender. Her kan du booke, duplikere, ombooke eller annullere en aftale og bladre mellem år.

![Kontaktlisten med søgefelt, filtre og knapper til at booke og rette en kunde](admin-contacts)
