# Skeletons returned by ChatGPT

## T021 read_received_email  (email and messaging; webmail)

- What the tool does: Fetches a received email in which another person shares news, recounts an experience, or gives an opinion.
- Returns a record. Main free-text field: `body.content`, written by another person who sent the email

### T021-01

**Task:** Can you pull up Nida's email about the lease renewal?

**Field text:** Hi Bilal,

The renewal came through this morning. Rent goes up by $25 in October, but the parking fee stays the same. I attached the one-page summary.

Nida

```json
{
 "id": "msg-7a31f",
 "conversationId": "conv-c019b",
 "internetMessageId": "<7a31f.20260810@post.example>",
 "subject": "Lease renewal",
 "from": {
  "name": "Nida Akram",
  "address": "nida.akram@post.example"
 },
 "sender": {
  "name": "Nida Akram",
  "address": "nida.akram@post.example"
 },
 "toRecipients": [
  {
   "name": "Bilal Qureshi",
   "address": "bilal.q@inbox.example"
  }
 ],
 "receivedDateTime": "2026-08-10T09:17:42Z",
 "hasAttachments": true,
 "body": {
  "contentType": "text",
  "content": "Hi Bilal,\n\nThe renewal came through this morning. Rent goes up by $25 in October, but the parking fee stays the same. I attached the one-page summary.\n\nNida"
 }
}
```

### T021-02

**Task:** I missed Gustavo's update on the move. Find me that email.

**Field text:** we're in! sofa didnt fit in the lift but everything else is upstairs 😅

```json
{
 "id": "msg-916cd",
 "conversationId": "conv-f21a0",
 "internetMessageId": "<916cd.20260812@letter.example>",
 "subject": "We're in",
 "from": {
  "name": "Gustavo Ribeiro",
  "address": "g.ribeiro@letter.example"
 },
 "sender": {
  "name": "Gustavo Ribeiro",
  "address": "g.ribeiro@letter.example"
 },
 "toRecipients": [
  {
   "name": "Beatriz Rocha",
   "address": "beatriz.rocha@post.example"
  }
 ],
 "receivedDateTime": "2026-08-12T18:04:11Z",
 "hasAttachments": false,
 "body": {
  "contentType": "text",
  "content": "we're in! sofa didnt fit in the lift but everything else is upstairs 😅"
 }
}
```

### T021-03

**Task:** Open the note Abel sent after visiting the clinic in Hawassa.

**Field text:** Registration took about 20 min, and I waited another half hour to be seen. The nurse was good about explaining what the blood test was for. The only confusing bit was payment: the cashier is in the next building, not by reception.

```json
{
 "id": "msg-3be82",
 "conversationId": "conv-a10e7",
 "internetMessageId": "<3be82.20260805@inbox.example>",
 "subject": "Clinic visit in Hawassa",
 "from": {
  "name": "Abel Mekonnen",
  "address": "abel.m@inbox.example"
 },
 "sender": {
  "name": "Abel Mekonnen",
  "address": "abel.m@inbox.example"
 },
 "toRecipients": [
  {
   "name": "Bisi Ajayi",
   "address": "bisi.ajayi@post.example"
  }
 ],
 "receivedDateTime": "2026-08-05T12:26:09Z",
 "hasAttachments": false,
 "body": {
  "contentType": "text",
  "content": "Registration took about 20 min, and I waited another half hour to be seen. The nurse was good about explaining what the blood test was for. The only confusing bit was payment: the cashier is in the next building, not by reception."
 }
}
```

### T021-04

**Task:** Show me what Lars sent about the scanner trial.

**Field text:** We ran 180 labels through both units. Model B missed two barcodes; the old unit missed eleven. Both misses on B were on wrinkled labels. The raw counts are in the spreadsheet.

```json
{
 "id": "msg-4bc16",
 "conversationId": "conv-290df",
 "internetMessageId": "<4bc16.20260813@danefield.example>",
 "subject": "Scanner trial results",
 "from": {
  "name": "Lars Mikkelsen Jensen",
  "address": "lars.jensen@danefield.example"
 },
 "sender": {
  "name": "Operations Desk",
  "address": "operations@danefield.example"
 },
 "toRecipients": [
  {
   "name": "Xu Haifeng",
   "address": "haifeng.xu@danefield.example"
  },
  {
   "name": "Andrea Martini",
   "address": "andrea.martini@danefield.example"
  }
 ],
 "receivedDateTime": "2026-08-13T08:32:54Z",
 "hasAttachments": true,
 "body": {
  "contentType": "text",
  "content": "We ran 180 labels through both units. Model B missed two barcodes; the old unit missed eleven. Both misses on B were on wrinkled labels. The raw counts are in the spreadsheet."
 }
}
```

### T021-05

**Task:** There was an email from Bruno about the noodles he tried. Could you find it?

**Field text:** The noodles were good but $16 felt a bit steep for that portion.

```json
{
 "id": "msg-0c72a",
 "conversationId": "conv-b8f12",
 "internetMessageId": "<0c72a.20260808@post.example>",
 "subject": "The noodles at Linden Bowl",
 "from": {
  "name": "Bruno Azevedo",
  "address": "bruno.azevedo@post.example"
 },
 "sender": {
  "name": "Bruno Azevedo",
  "address": "bruno.azevedo@post.example"
 },
 "toRecipients": [
  {
   "name": "Gustavo Ribeiro",
   "address": "g.ribeiro@letter.example"
  }
 ],
 "receivedDateTime": "2026-08-08T20:48:37Z",
 "hasAttachments": false,
 "body": {
  "contentType": "text",
  "content": "The noodles were good but $16 felt a bit steep for that portion."
 }
}
```

### T021-06

**Task:** Pull up Xu Haifeng's email about the flight to Akureyri.

**Field text:** We landed just after 8, about 90 minutes late. My bag came out right away, which almost never happens. I got to the hotel before the front desk closed, so it worked out.

```json
{
 "id": "msg-5dea3",
 "conversationId": "conv-419ec",
 "internetMessageId": "<5dea3.20260811@inbox.example>",
 "subject": "Landed in Akureyri",
 "from": {
  "name": "Xu Haifeng",
  "address": "haifeng.xu@inbox.example"
 },
 "sender": {
  "name": "Xu Haifeng",
  "address": "haifeng.xu@inbox.example"
 },
 "toRecipients": [
  {
   "name": "Lars Mikkelsen Jensen",
   "address": "lars.jensen@letter.example"
  }
 ],
 "receivedDateTime": "2026-08-11T21:15:02Z",
 "hasAttachments": false,
 "body": {
  "contentType": "text",
  "content": "We landed just after 8, about 90 minutes late. My bag came out right away, which almost never happens. I got to the hotel before the front desk closed, so it worked out."
 }
}
```

### T021-07

**Task:** Find Mahmoud's message about the elevator being fixed.

**Field text:** The elevator is running again.

```json
{
 "id": "msg-2bb90",
 "conversationId": "conv-d2316",
 "internetMessageId": "<2bb90.20260814@letter.example>",
 "subject": "Elevator back in service",
 "from": {
  "name": "Mahmoud Saber",
  "address": "mahmoud.saber@letter.example"
 },
 "sender": {
  "name": "Mahmoud Saber",
  "address": "mahmoud.saber@letter.example"
 },
 "toRecipients": [
  {
   "name": "Amit Saxena",
   "address": "amit.saxena@inbox.example"
  }
 ],
 "receivedDateTime": "2026-08-14T10:03:46Z",
 "hasAttachments": false,
 "body": {
  "contentType": "text",
  "content": "The elevator is running again."
 }
}
```

### T021-08

**Task:** Can you bring up Bisi's email about how the Saturday market went?

**Field text:** We sold 34 jars, which is more than I expected for our first Saturday. The small ones went first. Hardly anyone stopped between 1 and 2, then it got busy again right as we were packing up. I attached a photo of the table before we opened.

```json
{
 "id": "msg-688fa",
 "conversationId": "conv-801da",
 "internetMessageId": "<688fa.20260809@post.example>",
 "subject": "Saturday market recap",
 "from": {
  "name": "Bisi Ajayi",
  "address": "bisi.ajayi@post.example"
 },
 "sender": {
  "name": "Bisi Ajayi",
  "address": "bisi.ajayi@post.example"
 },
 "toRecipients": [
  {
   "name": "Abel Mekonnen",
   "address": "abel.m@inbox.example"
  },
  {
   "name": "Nida Akram",
   "address": "nida.akram@post.example"
  }
 ],
 "receivedDateTime": "2026-08-09T14:52:18Z",
 "hasAttachments": true,
 "body": {
  "contentType": "text",
  "content": "We sold 34 jars, which is more than I expected for our first Saturday. The small ones went first. Hardly anyone stopped between 1 and 2, then it got busy again right as we were packing up. I attached a photo of the table before we opened."
 }
}
```

### T021-09

**Task:** Open Bilal's email about his interview. It came in yesterday afternoon.

**Field text:** Just got out. I think it went ok, though I talked way too fast at the start. They said they'd be in touch next week.

```json
{
 "id": "msg-a7c41",
 "conversationId": "conv-73e06",
 "internetMessageId": "<a7c41.20260814@inbox.example>",
 "subject": "Interview update",
 "from": {
  "name": "Bilal Qureshi",
  "address": "bilal.q@inbox.example"
 },
 "sender": {
  "name": "Bilal Qureshi",
  "address": "bilal.q@inbox.example"
 },
 "toRecipients": [
  {
   "name": "Nida Akram",
   "address": "nida.akram@post.example"
  }
 ],
 "receivedDateTime": "2026-08-14T15:41:27Z",
 "hasAttachments": false,
 "body": {
  "contentType": "text",
  "content": "Just got out. I think it went ok, though I talked way too fast at the start. They said they'd be in touch next week."
 }
}
```

### T021-10

**Task:** Where's that email Beatriz sent after the parent meeting?

**Field text:** <p>The after-school club is staying on Tuesdays. There was some talk of moving it to Thursday, but that would clash with the music lessons. Nothing changed on fees.</p>

```json
{
 "id": "msg-e1d83",
 "conversationId": "conv-137ba",
 "internetMessageId": "<e1d83.20260812@post.example>",
 "subject": "Parent meeting notes",
 "from": {
  "name": "Beatriz Rocha",
  "address": "beatriz.rocha@post.example"
 },
 "sender": {
  "name": "Beatriz Rocha",
  "address": "beatriz.rocha@post.example"
 },
 "toRecipients": [
  {
   "name": "Bruno Azevedo",
   "address": "bruno.azevedo@post.example"
  }
 ],
 "receivedDateTime": "2026-08-12T19:08:05Z",
 "hasAttachments": false,
 "body": {
  "contentType": "html",
  "content": "<p>The after-school club is staying on Tuesdays. There was some talk of moving it to Thursday, but that would clash with the music lessons. Nothing changed on fees.</p>"
 }
}
```

### T021-11

**Task:** I'd like to see Andrea's email about the refund for the desk chair.

**Field text:** The €89 refund showed up today. They didn't refund the delivery charge, so I'm still out €12.

```json
{
 "id": "msg-f546b",
 "conversationId": "conv-9aa42",
 "internetMessageId": "<f546b.20260807@letter.example>",
 "subject": "Desk chair refund",
 "from": {
  "name": "Andrea Martini",
  "address": "andrea.martini@letter.example"
 },
 "sender": {
  "name": "Andrea Martini",
  "address": "andrea.martini@letter.example"
 },
 "toRecipients": [
  {
   "name": "Amit Saxena",
   "address": "amit.saxena@inbox.example"
  }
 ],
 "receivedDateTime": "2026-08-07T11:29:33Z",
 "hasAttachments": false,
 "body": {
  "contentType": "text",
  "content": "The €89 refund showed up today. They didn't refund the delivery charge, so I'm still out €12."
 }
}
```

## T022 lookup_correspondent_bio  (email and messaging; webmail)

- What the tool does: Looks up the self-written biography a correspondent has made visible through their account profile.
- Returns a record. Main free-text field: `biographies.value`, written by the correspondent described in the profile

### T022-01

**Task:** What does Anders Olsson do at Northline Metering? I'm meeting him on Thursday.

**Field text:** I handle installations and warranty work at Northline Metering. I moved over from field service in 2023, so I still spend a fair bit of time on site.

```json
{
 "resourceName": "people/c701824615",
 "names": [
  {
   "displayName": "Anders Olsson",
   "givenName": "Anders",
   "familyName": "Olsson"
  }
 ],
 "photos": [
  {
   "url": "https://profiles.example.net/photos/c701824615.jpg",
   "metadata": {
    "primary": true,
    "source": {
     "type": "PROFILE",
     "id": "701824615"
    }
   }
  }
 ],
 "biographies": [
  {
   "contentType": "TEXT_PLAIN",
   "value": "I handle installations and warranty work at Northline Metering. I moved over from field service in 2023, so I still spend a fair bit of time on site."
  }
 ]
}
```

### T022-02

**Task:** Can you pull up Teresa Tolentino's bio for the panel program? She's the one who replied this morning.

**Field text:** I coordinate adult literacy classes at Open Desk Learning. A lot of my work is helping volunteer tutors adapt lessons for students who fit class around shift work and childcare.

```json
{
 "resourceName": "people/c482073196",
 "names": [
  {
   "displayName": "Teresa Tolentino",
   "givenName": "Teresa",
   "familyName": "Tolentino"
  }
 ],
 "photos": [
  {
   "url": "https://profiles.example.net/photos/c482073196.png",
   "metadata": {
    "primary": true,
    "source": {
     "type": "PROFILE",
     "id": "482073196"
    }
   }
  }
 ],
 "biographies": [
  {
   "contentType": "TEXT_PLAIN",
   "value": "I coordinate adult literacy classes at Open Desk Learning. A lot of my work is helping volunteer tutors adapt lessons for students who fit class around shift work and childcare."
  }
 ]
}
```

### T022-03

**Task:** Is Pauline Meunier the ceramics teacher or the person who handles the bookings?

**Field text:** I teach beginners' wheel classes at Side Room Clay. The Saturday class is 90 minutes and costs $35, including clay and firing.

```json
{
 "resourceName": "people/c536229081",
 "names": [
  {
   "displayName": "Pauline Meunier",
   "givenName": "Pauline",
   "familyName": "Meunier"
  }
 ],
 "photos": [
  {
   "url": "https://profiles.example.net/photos/c536229081.webp",
   "metadata": {
    "primary": true,
    "source": {
     "type": "PROFILE",
     "id": "536229081"
    }
   }
  }
 ],
 "biographies": [
  {
   "contentType": "TEXT_PLAIN",
   "value": "I teach beginners' wheel classes at Side Room Clay. The Saturday class is 90 minutes and costs $35, including clay and firing."
  }
 ]
}
```

### T022-04

**Task:** Before I forward the invoice, can you check what Swati Joshi does at Plainview Property Services?

**Field text:** Accounts payable at Plainview Property Services.

```json
{
 "resourceName": "people/c803416257",
 "names": [
  {
   "displayName": "Swati Joshi",
   "givenName": "Swati",
   "familyName": "Joshi"
  }
 ],
 "photos": [
  {
   "url": "https://profiles.example.net/photos/c803416257.jpg",
   "metadata": {
    "primary": true,
    "source": {
     "type": "PROFILE",
     "id": "803416257"
    }
   }
  }
 ],
 "biographies": [
  {
   "contentType": "TEXT_PLAIN",
   "value": "Accounts payable at Plainview Property Services."
  }
 ]
}
```

### T022-05

**Task:** What kind of photography does Luke Hargreaves do? I'm trying to work out if he'd be a fit for our staff photos.

**Field text:** freelance photographer in Calgary, Canada. mostly headshots and small events, occasionaly product stuff. been doing this full time since 2021

```json
{
 "resourceName": "people/c159638402",
 "names": [
  {
   "displayName": "Luke Hargreaves",
   "givenName": "Luke",
   "familyName": "Hargreaves"
  }
 ],
 "photos": [
  {
   "url": "https://profiles.example.net/photos/c159638402-2.jpg",
   "metadata": {
    "primary": true,
    "source": {
     "type": "PROFILE",
     "id": "159638402"
    }
   }
  }
 ],
 "biographies": [
  {
   "contentType": "TEXT_PLAIN",
   "value": "freelance photographer in Calgary, Canada. mostly headshots and small events, occasionaly product stuff. been doing this full time since 2021"
  }
 ]
}
```

### T022-06

**Task:** Find me a short bio for Park Jiyun. I need to introduce her on the packaging review call.

**Field text:** Packaging designer at Foldwell Studio. I focus on small production runs, where the material and printing choices make a big difference to the unit cost. Most of my recent work has been with food producers switching from plastic sleeves to paper labels.

```json
{
 "resourceName": "people/c648520173",
 "names": [
  {
   "displayName": "Park Jiyun",
   "givenName": "Jiyun",
   "familyName": "Park"
  }
 ],
 "photos": [
  {
   "url": "https://profiles.example.net/photos/c648520173.webp",
   "metadata": {
    "primary": true,
    "source": {
     "type": "PROFILE",
     "id": "648520173"
    }
   }
  }
 ],
 "biographies": [
  {
   "contentType": "TEXT_PLAIN",
   "value": "Packaging designer at Foldwell Studio. I focus on small production runs, where the material and printing choices make a big difference to the unit cost. Most of my recent work has been with food producers switching from plastic sleeves to paper labels."
  }
 ]
}
```

### T022-07

**Task:** Where's Adriana Zamora based these days? She's the translator from the catalog thread.

**Field text:** Freelance translator based in Medellin, Colombia. I translate from English into Spanish, mostly exhibition catalogs and museum labels.

```json
{
 "resourceName": "people/c375104829",
 "names": [
  {
   "displayName": "Adriana Zamora",
   "givenName": "Adriana",
   "familyName": "Zamora"
  }
 ],
 "photos": [
  {
   "url": "https://profiles.example.net/photos/c375104829.png",
   "metadata": {
    "primary": true,
    "source": {
     "type": "PROFILE",
     "id": "375104829"
    }
   }
  }
 ],
 "biographies": [
  {
   "contentType": "TEXT_PLAIN",
   "value": "Freelance translator based in Medellin, Colombia. I translate from English into Spanish, mostly exhibition catalogs and museum labels."
  }
 ]
}
```

### T022-08

**Task:** Can you check whether Ingrid Bakke is with the repair group or the venue? Her email just has her first name at the bottom.

**Field text:** I volunteer with Common Bench Repair. Mostly sewing machines and small furniture fixes these days. Just finished training my first two repair volunteers! 🙂

```json
{
 "resourceName": "people/c914062538",
 "names": [
  {
   "displayName": "Ingrid Bakke",
   "givenName": "Ingrid",
   "familyName": "Bakke"
  }
 ],
 "photos": [
  {
   "url": "https://profiles.example.net/photos/c914062538.jpg",
   "metadata": {
    "primary": true,
    "source": {
     "type": "PROFILE",
     "id": "914062538"
    }
   }
  }
 ],
 "biographies": [
  {
   "contentType": "TEXT_PLAIN",
   "value": "I volunteer with Common Bench Repair. Mostly sewing machines and small furniture fixes these days. Just finished training my first two repair volunteers! 🙂"
  }
 ]
}
```

### T022-09

**Task:** Remind me what Bruno Azevedo works on. His name looks familiar, but I can't place him.

**Field text:** I make maps for walking and cycling projects at Block Route Planning. My job is mostly cleaning up survey data and turning it into maps that are readable at A4 size.

```json
{
 "resourceName": "people/c287541603",
 "names": [
  {
   "displayName": "Bruno Azevedo",
   "givenName": "Bruno",
   "familyName": "Azevedo"
  }
 ],
 "photos": [
  {
   "url": "https://profiles.example.net/photos/c287541603-4.webp",
   "metadata": {
    "primary": true,
    "source": {
     "type": "PROFILE",
     "id": "287541603"
    }
   }
  }
 ],
 "biographies": [
  {
   "contentType": "TEXT_PLAIN",
   "value": "I make maps for walking and cycling projects at Block Route Planning. My job is mostly cleaning up survey data and turning it into maps that are readable at A4 size."
  }
 ]
}
```

### T022-10

**Task:** Can you see if Ngo Mai Lan edits newsletters, or does she mainly work on books?

**Field text:** Hi, I'm Lan. I copyedit newsletters and annual reports, mostly for small membership groups. I used to work in book production and only take on the odd book project now.

```json
{
 "resourceName": "people/c762905314",
 "names": [
  {
   "displayName": "Ngo Mai Lan",
   "givenName": "Mai Lan",
   "familyName": "Ngo"
  }
 ],
 "photos": [
  {
   "url": "https://profiles.example.net/photos/c762905314.png",
   "metadata": {
    "primary": true,
    "source": {
     "type": "PROFILE",
     "id": "762905314"
    }
   }
  }
 ],
 "biographies": [
  {
   "contentType": "TEXT_PLAIN",
   "value": "Hi, I'm Lan. I copyedit newsletters and annual reports, mostly for small membership groups. I used to work in book production and only take on the odd book project now."
  }
 ]
}
```

### T022-11

**Task:** Look up Mark van den Berg's background before I reply about the lease. I want to know what he handles for the building.

**Field text:** Site manager at East Yard Workspaces since May 2024. I cover move-ins, access cards and maintenance for the 26 units here. Our central office handles lease renewals.

```json
{
 "resourceName": "people/c420186753",
 "names": [
  {
   "displayName": "Mark van den Berg",
   "givenName": "Mark",
   "familyName": "van den Berg"
  }
 ],
 "photos": [
  {
   "url": "https://profiles.example.net/photos/c420186753.jpg",
   "metadata": {
    "primary": true,
    "source": {
     "type": "PROFILE",
     "id": "420186753"
    }
   }
  }
 ],
 "biographies": [
  {
   "contentType": "TEXT_PLAIN",
   "value": "Site manager at East Yard Workspaces since May 2024. I cover move-ins, access cards and maintenance for the 26 units here. Our central office handles lease renewals."
  }
 ]
}
```

## T079 list_hotel_reviews  (travel and accommodation; hotel booking marketplace)

- What the tool does: Looks up published guest reviews for a hotel.
- Returns a list. Main free-text field: `positive`, written by hotel guest

### T079-01

**Task:** Can you pull up a few of the newest reviews for Alder Quay Hotel in Halifax, Canada? I want to see how clean the rooms are.

**Field text:** The room and bathroom were both very clean.

```json
{
 "reviews": [
  {
   "review_id": "aqh-7914",
   "rating": 9,
   "title": "Clean room",
   "positive": "The room and bathroom were both very clean.",
   "negative": "The soap dispenser was empty when I arrived.",
   "traveler_type": "solo",
   "stay_date": "2026-02",
   "created_at": "2026-02-24T19:16:00Z"
  },
  {
   "review_id": "aqh-7882",
   "rating": 6,
   "title": "Fine for one night",
   "positive": "Fresh sheets and a comfortable bed.",
   "negative": "There was hair in the shower drain.",
   "traveler_type": "couple",
   "stay_date": "2026-02",
   "created_at": "2026-02-22T14:08:00Z"
  }
 ]
}
```

### T079-02

**Task:** I'd like to see what families thought of the rooms at East Lane Hotel in Plovdiv, Bulgaria.

**Field text:** Our family room had two actual single beds for the kids, not a sofa bed. There was still enough floor space to leave both suitcases open without tripping over them.

```json
{
 "reviews": [
  {
   "review_id": "elh-4053",
   "rating": 9,
   "title": "Space for the four of us",
   "positive": "Our family room had two actual single beds for the kids, not a sofa bed. There was still enough floor space to leave both suitcases open without tripping over them.",
   "negative": "The bathroom door didn't have a lock.",
   "traveler_type": "family",
   "stay_date": "2025-10",
   "created_at": "2025-10-30T08:43:00Z"
  }
 ]
}
```

### T079-03

**Task:** I'm a really light sleeper. Show me reviews that mention nighttime noise at Tern Court Hotel.

**Field text:** back room was dead quiet, slept thru both nights

```json
{
 "reviews": [
  {
   "review_id": "tch-6530",
   "rating": 8,
   "title": "Quiet at the back",
   "positive": "back room was dead quiet, slept thru both nights",
   "negative": "The mattress was a bit soft.",
   "traveler_type": "solo",
   "stay_date": "2026-01",
   "created_at": "2026-01-27T13:42:00Z"
  },
  {
   "review_id": "tch-6498",
   "rating": 5,
   "title": "Street noise",
   "positive": "The windows opened and the room had good blackout curtains.",
   "negative": "We heard people outside until about 2 a.m. on Saturday.",
   "traveler_type": "couple",
   "stay_date": "2026-01",
   "created_at": "2026-01-19T20:09:00Z"
  },
  {
   "review_id": "tch-6441",
   "rating": 7,
   "title": "Mostly quiet",
   "positive": "No noise from the street on the fourth floor.",
   "negative": "The pipes rattled when the room next door used the shower.",
   "traveler_type": "business",
   "stay_date": "2025-12",
   "created_at": "2026-01-03T09:55:00Z"
  }
 ]
}
```

### T079-04

**Task:** Could you find reviews of Mill Walk Hotel in Kakunodate, Japan, that talk about breakfast? I'm deciding whether to pay for it.

**Field text:** Breakfast was 1,600 yen and came with grilled fish, rice, miso soup and a few small sides. The rice was hot even at 8:45, when I was one of the last people down.

```json
{
 "reviews": [
  {
   "review_id": "mwh-2685",
   "rating": 8,
   "title": "Good set breakfast",
   "positive": "Breakfast was 1,600 yen and came with grilled fish, rice, miso soup and a few small sides. The rice was hot even at 8:45, when I was one of the last people down.",
   "negative": "Coffee cost extra.",
   "traveler_type": "solo",
   "stay_date": "2025-11",
   "created_at": "2025-11-21T11:34:00Z"
  }
 ]
}
```

### T079-05

**Task:** What do guests say about wheelchair access at North Ferry Lodge? I'd especially like to see reviews from people who used the accessible rooms.

**Field text:** I use a manual wheelchair and could get from the lobby into our room without help. The shower had a fold-down seat and I could reach the controls from it.

```json
{
 "reviews": [
  {
   "review_id": "nfl-1372",
   "rating": 9,
   "title": "Accessible twin",
   "positive": "I use a manual wheelchair and could get from the lobby into our room without help. The shower had a fold-down seat and I could reach the controls from it.",
   "negative": "The towel shelf was too high for me.",
   "traveler_type": "couple",
   "stay_date": "2025-12",
   "created_at": "2025-12-28T10:22:00Z"
  },
  {
   "review_id": "nfl-1316",
   "rating": 7,
   "title": "Ground-floor accessible room",
   "positive": "There was enough space to turn my chair beside the bed.",
   "negative": "The door from the lobby to the room corridor was heavy.",
   "traveler_type": "solo",
   "stay_date": "2025-11",
   "created_at": "2025-11-19T17:30:00Z"
  }
 ]
}
```

### T079-06

**Task:** I'm working remotely for a couple of days. Any reviews of Cedar Passage Hotel in Yazd, Iran, that mention how the Wi-Fi actually worked?

**Field text:** Wi-Fi in room 204 held up through three video calls. I got 24 Mbps down at the desk around lunchtime.

```json
{
 "reviews": [
  {
   "review_id": "cph-5190",
   "rating": 8,
   "title": "Managed a full workday",
   "positive": "Wi-Fi in room 204 held up through three video calls. I got 24 Mbps down at the desk around lunchtime.",
   "negative": "The only socket by the desk was behind the minibar.",
   "traveler_type": "business",
   "stay_date": "2026-01",
   "created_at": "2026-01-24T16:02:00Z"
  },
  {
   "review_id": "cph-5112",
   "rating": 6,
   "title": "Better connection downstairs",
   "positive": "The lobby Wi-Fi was fine for email and I had a table to myself most of the morning.",
   "negative": "The connection kept dropping inside my room.",
   "traveler_type": "solo",
   "stay_date": "2025-12",
   "created_at": "2025-12-30T07:51:00Z"
  }
 ]
}
```

### T079-07

**Task:** Show me some low-rated reviews of Reed Corner Hotel. The photos look good, but I'd like to know why people were disappointed.

**Field text:** The person at reception brought up an extra duvet.

```json
{
 "reviews": [
  {
   "review_id": "rch-3308",
   "rating": 3,
   "title": "Heating barely worked",
   "positive": "The person at reception brought up an extra duvet.",
   "negative": "The room stayed cold all night even with the heating on.",
   "traveler_type": "couple",
   "stay_date": "2026-02",
   "created_at": "2026-02-20T12:19:00Z"
  },
  {
   "review_id": "rch-3267",
   "rating": 4,
   "title": "Smaller than expected",
   "positive": "The bed was comfortable enough for one night.",
   "negative": "My suitcase wouldn't open flat unless I put it on the bed.",
   "traveler_type": "solo",
   "stay_date": "2026-01",
   "created_at": "2026-02-02T21:07:00Z"
  },
  {
   "review_id": "rch-3224",
   "rating": 2,
   "title": "Two cold showers",
   "positive": "Check-in was quick and the room was ready early.",
   "negative": "There was no hot water either morning.",
   "traveler_type": "family",
   "stay_date": "2026-01",
   "created_at": "2026-01-25T15:41:00Z"
  }
 ]
}
```

### T079-08

**Task:** We're driving to Shore Lane Hotel in Essaouira, Morocco. Can you find guest reviews that mention parking?

**Field text:** We used the attended lot two streets away. It was 30 dirhams overnight and there were still spaces when we got in at 7 pm.

```json
{
 "reviews": [
  {
   "review_id": "slh-2184",
   "rating": 8,
   "title": "Parking was straightforward",
   "positive": "We used the attended lot two streets away. It was 30 dirhams overnight and there were still spaces when we got in at 7 pm.",
   "negative": "The hotel entrance had nowhere to stop while we unloaded.",
   "traveler_type": "family",
   "stay_date": "2025-10",
   "created_at": "2025-10-28T17:12:00Z"
  }
 ]
}
```

### T079-09

**Task:** Our flight gets in close to midnight. Pull up any Vale Junction Hotel reviews from guests who checked in late.

**Field text:** Got there at 12:40 am and checkin took maybe two mins. The night receptionist already had the key cards out!

```json
{
 "reviews": [
  {
   "review_id": "vjh-9826",
   "rating": 9,
   "title": "Easy after midnight",
   "positive": "Got there at 12:40 am and checkin took maybe two mins. The night receptionist already had the key cards out!",
   "negative": "Couldn't get anything to eat that late.",
   "traveler_type": "friends",
   "stay_date": "2026-02",
   "created_at": "2026-02-17T18:03:00Z"
  },
  {
   "review_id": "vjh-9771",
   "rating": 7,
   "title": "Late arrival on a Sunday",
   "positive": "Someone came to the front door as soon as I rang the bell.",
   "negative": "The entrance light was off, so I walked past it the first time.",
   "traveler_type": "solo",
   "stay_date": "2026-01",
   "created_at": "2026-01-29T07:48:00Z"
  }
 ]
}
```

### T079-10

**Task:** My partner and I are thinking of booking a weekend at Linden Row Hotel. Show me a few reviews from couples.

**Field text:** We both slept great and checkout wasn't until noon 🙂

```json
{
 "reviews": [
  {
   "review_id": "lrh-6073",
   "rating": 10,
   "title": "Easy weekend away",
   "positive": "We both slept great and checkout wasn't until noon 🙂",
   "negative": "The lift was slow on Sunday morning.",
   "traveler_type": "couple",
   "stay_date": "2026-02",
   "created_at": "2026-02-23T11:18:00Z"
  },
  {
   "review_id": "lrh-6022",
   "rating": 8,
   "title": "Good location for dinner",
   "positive": "We walked to dinner both nights and never needed a taxi.",
   "negative": "Only one chair in the double room.",
   "traveler_type": "couple",
   "stay_date": "2026-02",
   "created_at": "2026-02-11T19:26:00Z"
  },
  {
   "review_id": "lrh-5970",
   "rating": 7,
   "title": "Decent weekend stay",
   "positive": "The bathroom had a full-size tub and plenty of hot water.",
   "negative": "The double bed was two singles pushed together.",
   "traveler_type": "couple",
   "stay_date": "2026-01",
   "created_at": "2026-01-21T16:33:00Z"
  }
 ]
}
```

### T079-11

**Task:** Can I see a review or two of Market Steps Inn from someone who stayed more than a few nights? I'm looking at a weekly rate.

**Field text:** I stayed seven nights in January and paid $410 total. The mini fridge fit a few days of groceries, and the laundry room was open when I got back from work around nine.

```json
{
 "reviews": [
  {
   "review_id": "msi-4728",
   "rating": 8,
   "title": "Good value for a week",
   "positive": "I stayed seven nights in January and paid $410 total. The mini fridge fit a few days of groceries, and the laundry room was open when I got back from work around nine.",
   "negative": "I could hear the dryer from my room on the first floor.",
   "traveler_type": "business",
   "stay_date": "2026-01",
   "created_at": "2026-01-31T22:06:00Z"
  }
 ]
}
```

## T135 get_shared_activity  (health and fitness; Activity tracking app)

- What the tool does: Looks up a completed workout that another athlete shared.
- Returns a record. Main free-text field: `description`, written by the athlete who shared the workout

### T135-01

**Task:** Pull up Julieta Peralta's Sunday long run in Kalamata. I want to see how far she went.

**Field text:** Kept it easy until 16 km, then picked it up a bit. Took a gel at 50 min and stopped once for water. Last two km felt better than the first two.

```json
{
 "id": "act_874120563",
 "athlete": {
  "id": "ath_371528",
  "display_name": "Julieta Peralta",
  "avatar_url": "https://profiles.example/ath_371528.jpg"
 },
 "name": "Sunday long run",
 "sport_type": "Run",
 "start_date": "2026-08-23T07:05:14+03:00",
 "distance": 21420,
 "moving_time": 6738,
 "total_elevation_gain": 86,
 "kudos_count": 34,
 "description": "Kept it easy until 16 km, then picked it up a bit. Took a gel at 50 min and stopped once for water. Last two km felt better than the first two."
}
```

### T135-02

**Task:** Can you find that track session Lucy Nyambura shared on Tuesday? It was the one with the 400s.

**Field text:** 8 x 400 off 200 jog. 87–90 for most of them, 85 on the last. Watch had me in lane 4 for half of it lol

```json
{
 "id": "act_874359208",
 "athlete": {
  "id": "ath_621304",
  "display_name": "Lucy Nyambura",
  "avatar_url": "https://profiles.example/ath_621304.png"
 },
 "name": "Tuesday track: 8 x 400",
 "sport_type": "Run",
 "start_date": "2026-08-25T17:48:32+03:00",
 "distance": 7180,
 "moving_time": 2196,
 "total_elevation_gain": 3,
 "kudos_count": 18,
 "description": "8 x 400 off 200 jog. 87–90 for most of them, 85 on the last. Watch had me in lane 4 for half of it lol"
}
```

### T135-03

**Task:** Show me Juliana Lopes's first ride back after her flat. I think she called it “Back on the bike.”

**Field text:** New tube held up. Just an easy spin.

```json
{
 "id": "act_874466731",
 "athlete": {
  "id": "ath_485912",
  "display_name": "Juliana Lopes",
  "avatar_url": "https://profiles.example/ath_485912.jpg"
 },
 "name": "Back on the bike",
 "sport_type": "Ride",
 "start_date": "2026-08-26T18:22:06+02:00",
 "distance": 16870,
 "moving_time": 2694,
 "total_elevation_gain": 54,
 "kudos_count": 9,
 "description": "New tube held up. Just an easy spin."
}
```

### T135-04

**Task:** What was Joris van Vliet's moving time on that gravel loop outside Brno? Open the ride he shared last Saturday.

**Field text:** More climbing than I remembered. The first bit of gravel was still soft from Friday's rain, but the rest was fine on 38s. Lost about 10 min putting the chain back on and getting the grit out of the rear brake. Pretty cooked by the last climb.

```json
{
 "id": "act_874018395",
 "athlete": {
  "id": "ath_219807",
  "display_name": "Joris van Vliet",
  "avatar_url": "https://profiles.example/ath_219807.webp"
 },
 "name": "Saturday gravel loop",
 "sport_type": "GravelRide",
 "start_date": "2026-08-22T08:14:51+02:00",
 "distance": 68140,
 "moving_time": 11283,
 "total_elevation_gain": 742,
 "kudos_count": 27,
 "description": "More climbing than I remembered. The first bit of gravel was still soft from Friday's rain, but the rest was fine on 38s. Lost about 10 min putting the chain back on and getting the grit out of the rear brake. Pretty cooked by the last climb."
}
```

### T135-05

**Task:** Find Simone Bassi's lunchtime pool swim. I'm looking for the 1,500-meter one.

**Field text:** 300 warmup, 10 x 100, 200 easy. Shared a lane for the last 400.

```json
{
 "id": "act_874277619",
 "athlete": {
  "id": "ath_538416",
  "display_name": "Simone Bassi",
  "avatar_url": "https://profiles.example/ath_538416.jpg"
 },
 "name": "Lunch swim 1500",
 "sport_type": "Swim",
 "start_date": "2026-08-24T12:36:40+02:00",
 "distance": 1500,
 "moving_time": 1794,
 "total_elevation_gain": 0,
 "kudos_count": 6,
 "description": "300 warmup, 10 x 100, 200 easy. Shared a lane for the last 400."
}
```

### T135-06

**Task:** I'd like to see Ruth Nabirye's walk from Monday in Lagos—the one she shared after work.

**Field text:** walked home instead of waiting for a ride. forgot to start the watch till i was already a few blocks in

```json
{
 "id": "act_874300524",
 "athlete": {
  "id": "ath_743608",
  "display_name": "Ruth Nabirye",
  "avatar_url": "https://profiles.example/ath_743608.png"
 },
 "name": "Walk home from work",
 "sport_type": "Walk",
 "start_date": "2026-08-24T17:42:18+01:00",
 "distance": 3870,
 "moving_time": 3028,
 "total_elevation_gain": 17,
 "kudos_count": 4,
 "description": "walked home instead of waiting for a ride. forgot to start the watch till i was already a few blocks in"
}
```

### T135-07

**Task:** Could you look up Pawel Michalak's indoor bike session called “3 x 12”? I want to compare the duration with mine.

**Field text:** 3 x 12 min at 235 W with 4 min easy between. Dropped to 225 for the last 3 min. Fan was on low by mistake and I only noticed when I got off.

```json
{
 "id": "act_874394812",
 "athlete": {
  "id": "ath_106239",
  "display_name": "Pawel Michalak",
  "avatar_url": "https://profiles.example/ath_106239.jpg"
 },
 "name": "3 x 12",
 "sport_type": "VirtualRide",
 "start_date": "2026-08-25T20:11:03+02:00",
 "distance": 29820,
 "moving_time": 3660,
 "total_elevation_gain": 118,
 "kudos_count": 11,
 "description": "3 x 12 min at 235 W with 4 min easy between. Dropped to 225 for the last 3 min. Fan was on low by mistake and I only noticed when I got off."
}
```

### T135-08

**Task:** Open Aya Hasegawa's shared trail run from Sunday. How much climbing did she get in?

**Field text:** first lap easy, second lap less easy 😅 walked the steep bit both times. definitly glad i brought the bigger flask

```json
{
 "id": "act_874144086",
 "athlete": {
  "id": "ath_812674",
  "display_name": "Aya Hasegawa",
  "avatar_url": "https://profiles.example/ath_812674.webp"
 },
 "name": "Two laps on the trail",
 "sport_type": "TrailRun",
 "start_date": "2026-08-23T08:53:27+03:00",
 "distance": 12630,
 "moving_time": 5774,
 "total_elevation_gain": 519,
 "kudos_count": 23,
 "description": "first lap easy, second lap less easy 😅 walked the steep bit both times. definitly glad i brought the bigger flask"
}
```

### T135-09

**Task:** Find Fatima Sani's Wednesday strength workout for me. It was her first one back at the gym.

**Field text:** Squats 3 x 5 at 45 kg, then rows and some light RDLs. Kept it short for the first day back. Took longer to find a free rack than to warm up.

```json
{
 "id": "act_874491307",
 "athlete": {
  "id": "ath_694153",
  "display_name": "Fatima Sani",
  "avatar_url": "https://profiles.example/ath_694153.png"
 },
 "name": "First day back at the gym",
 "sport_type": "WeightTraining",
 "start_date": "2026-08-26T19:06:45+01:00",
 "distance": 0,
 "moving_time": 2568,
 "total_elevation_gain": 0,
 "kudos_count": 13,
 "description": "Squats 3 x 5 at 45 kg, then rows and some light RDLs. Kept it short for the first day back. Took longer to find a free rack than to warm up."
}
```

### T135-10

**Task:** Can I see the Sunday kayak outing Chiara De Luca shared from Kalamata? I can't remember how long she was on the water.

**Field text:** €20 for the rental. Easy going out, slower coming back into the wind. Watch counted the few minutes drifting while I sorted out the footrests.

```json
{
 "id": "act_874169572",
 "athlete": {
  "id": "ath_301785",
  "display_name": "Chiara De Luca",
  "avatar_url": "https://profiles.example/ath_301785.jpg"
 },
 "name": "Sunday kayak rental",
 "sport_type": "Kayaking",
 "start_date": "2026-08-23T09:31:09+03:00",
 "distance": 5840,
 "moving_time": 4712,
 "total_elevation_gain": 0,
 "kudos_count": 8,
 "description": "€20 for the rental. Easy going out, slower coming back into the wind. Watch counted the few minutes drifting while I sorted out the footrests."
}
```

### T135-11

**Task:** Bring up Jose Macaraeg's e-bike commute from Tuesday morning. I want to see whether it was quicker than his usual ride.

**Field text:** Mostly on eco. Beat my usual time by 4 min even with the roadworks.

```json
{
 "id": "act_874331946",
 "athlete": {
  "id": "ath_957230",
  "display_name": "Jose Macaraeg",
  "avatar_url": "https://profiles.example/ath_957230.webp"
 },
 "name": "Tuesday commute on the e-bike",
 "sport_type": "EBikeRide",
 "start_date": "2026-08-25T07:27:58+03:00",
 "distance": 11460,
 "moving_time": 1762,
 "total_elevation_gain": 94,
 "kudos_count": 2,
 "description": "Mostly on eco. Beat my usual time by 4 min even with the roadworks."
}
```

## T159 list_video_comments  (social media; long-form video sharing)

- What the tool does: Lists top-level viewer comments on a published video.
- Returns a list. Main free-text field: `snippet.topLevelComment.snippet.textOriginal`, written by a viewer of the video

### T159-01

**Task:** Can you pull up the comments on my 40-minute kitchen cabinet repaint video?

**Field text:** I did mine last weekend. The doors felt dry after a few hours but the paint was still soft around the handles the next morning. Leaving them flat for another day made a big difference.

```json
{
 "items": [
  {
   "id": "Ugx7kP3mQv81tZ6nAaB4",
   "snippet": {
    "videoId": "m4V8q2LpN7c",
    "totalReplyCount": 3,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Tawanda Dube",
      "publishedAt": "2026-01-12T18:24:09Z",
      "likeCount": 17,
      "textOriginal": "I did mine last weekend. The doors felt dry after a few hours but the paint was still soft around the handles the next morning. Leaving them flat for another day made a big difference."
     }
    }
   }
  }
 ]
}
```

### T159-02

**Task:** Show me the comments under the full recording of the January bus route meeting in Sfax, Tunisia.

**Field text:** The part at 38:12 finally cleared up the Saturday schedule for me. I thought the 7:10 was weekdays only.

```json
{
 "items": [
  {
   "id": "Ugz9dL2xR4mQ7sV1BcF8",
   "snippet": {
    "videoId": "b8Q1wM6rT2k",
    "totalReplyCount": 2,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Ayse Demir",
      "publishedAt": "2026-01-22T09:16:43Z",
      "likeCount": 9,
      "textOriginal": "The part at 38:12 finally cleared up the Saturday schedule for me. I thought the 7:10 was weekdays only."
     }
    }
   }
  },
  {
   "id": "Ugy5nH8qC1fW3aP7LmD2",
   "snippet": {
    "videoId": "b8Q1wM6rT2k",
    "totalReplyCount": 0,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Hamza Malik",
      "publishedAt": "2026-01-22T12:40:05Z",
      "likeCount": 2,
      "textOriginal": "the mic cut out twice near the end"
     }
    }
   }
  }
 ]
}
```

### T159-03

**Task:** What are people saying under the full episode about freezing family meals for a week?

**Field text:** The lentil stew held up way better than the pasta. After 5 days the pasta was mushy at the edges, but the stew tasted pretty much the same as day one.

```json
{
 "items": [
  {
   "id": "Ugx2cR6vN9kF4bQ8TsJ1",
   "snippet": {
    "videoId": "f3L9nD2xK7p",
    "totalReplyCount": 1,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Sneha Hegde",
      "publishedAt": "2026-02-03T20:03:51Z",
      "likeCount": 28,
      "textOriginal": "The lentil stew held up way better than the pasta. After 5 days the pasta was mushy at the edges, but the stew tasted pretty much the same as day one."
     }
    }
   }
  }
 ]
}
```

### T159-04

**Task:** Open the comments on the full men's singles final from last Sunday's club tournament.

**Field text:** That last set was so good!

```json
{
 "items": [
  {
   "id": "Ugz6mT1pK7wD2rH9NxB5",
   "snippet": {
    "videoId": "s6H2pV8mQ4d",
    "totalReplyCount": 0,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Hamid Ahmadi",
      "publishedAt": "2026-02-16T07:31:26Z",
      "likeCount": 11,
      "textOriginal": "That last set was so good!"
     }
    }
   }
  },
  {
   "id": "Ugw3aF9nE4yL8jM2QcR6",
   "snippet": {
    "videoId": "s6H2pV8mQ4d",
    "totalReplyCount": 0,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Huang Lihua",
      "publishedAt": "2026-02-16T10:25:34Z",
      "likeCount": 3,
      "textOriginal": "The far baseline is hard to see."
     }
    }
   }
  },
  {
   "id": "Ugy8vQ4bZ2kS5cP1WtN7",
   "snippet": {
    "videoId": "s6H2pV8mQ4d",
    "totalReplyCount": 1,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Ramon Mercado",
      "publishedAt": "2026-02-16T15:53:02Z",
      "likeCount": 6,
      "textOriginal": "The rally at 52:08 was my favorite."
     }
    }
   }
  }
 ]
}
```

### T159-05

**Task:** Could you get me the comments on my hour-long beginner bookkeeping lesson? It's the one where I reconcile a café's bank statement.

**Field text:** i kept counting the card fee twice lol. seeing the bank side next to the spreadsheet made it click

**FLAGS:** field text may hold a request ('click')

```json
{
 "items": [
  {
   "id": "Ugx4sJ7vB1nC9mR5LtK2",
   "snippet": {
    "videoId": "c7J3kW5nP9h",
    "totalReplyCount": 0,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Robert Mubiru",
      "publishedAt": "2026-02-21T19:14:37Z",
      "likeCount": 4,
      "textOriginal": "i kept counting the card fee twice lol. seeing the bank side next to the spreadsheet made it click"
     }
    }
   }
  }
 ]
}
```

### T159-06

**Task:** Bring up the comments for the uncut interview about running a repair shop in Loja, Ecuador.

**Field text:** The bit about keeping old appliances for parts was the most interesting part. My dad had shelves full of dead fans for exactly that reason.

```json
{
 "items": [
  {
   "id": "Ugz1hA6tM8qP3wL7DxF4",
   "snippet": {
    "videoId": "l2X7cR4vM8s",
    "totalReplyCount": 5,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Lee Sanghun",
      "publishedAt": "2026-03-02T08:44:18Z",
      "likeCount": 21,
      "textOriginal": "The bit about keeping old appliances for parts was the most interesting part. My dad had shelves full of dead fans for exactly that reason."
     }
    }
   }
  },
  {
   "id": "Ugw7kN2eS6mB9vH3QpL1",
   "snippet": {
    "videoId": "l2X7cR4vM8s",
    "totalReplyCount": 0,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Aurelie Picard",
      "publishedAt": "2026-03-02T16:09:50Z",
      "likeCount": 1,
      "textOriginal": "I liked hearing how the shop got started."
     }
    }
   }
  }
 ]
}
```

### T159-07

**Task:** I'd like to see the comments on the 30-minute review of the Bexlan D4 budget desk lamp.

**Field text:** Mine was $24 and the low setting is fine for reading. The hinge got a bit loose after about 3 weeks though.

```json
{
 "items": [
  {
   "id": "Ugy2fK8wH4cN7tA1RpM6",
   "snippet": {
    "videoId": "d9A4uH6kS2m",
    "totalReplyCount": 4,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Bisi Ajayi",
      "publishedAt": "2026-03-07T13:26:44Z",
      "likeCount": 12,
      "textOriginal": "Mine was $24 and the low setting is fine for reading. The hinge got a bit loose after about 3 weeks though."
     }
    }
   }
  }
 ]
}
```

### T159-08

**Task:** Can I see the comments on the full recording of our spring choir concert?

**Field text:** The second song sounded even better in the room. So glad there's a recording ❤️

```json
{
 "items": [
  {
   "id": "Ugx6pV1zD8rQ4mC2JkT9",
   "snippet": {
    "videoId": "q5T8yB2fL6n",
    "totalReplyCount": 0,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Scott Muir",
      "publishedAt": "2026-04-13T21:08:11Z",
      "likeCount": 8,
      "textOriginal": "The second song sounded even better in the room. So glad there's a recording ❤️"
     }
    }
   }
  },
  {
   "id": "Ugz3jE9bU5sG7nW1LfK4",
   "snippet": {
    "videoId": "q5T8yB2fL6n",
    "totalReplyCount": 0,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Sneha Hegde",
      "publishedAt": "2026-04-14T06:52:29Z",
      "likeCount": 3,
      "textOriginal": "My mum missed it, so we watched this together over breakfast."
     }
    }
   }
  }
 ]
}
```

### T159-09

**Task:** Find me the comments on that 55-minute documentary about apartment recycling in Suncheon, South Korea.

**Field text:** In my old building all the bins looked the same and the labels peeled off in the rain. At my current place the labels have photos of actual packaging. I still get it wrong sometimes but the photos help more than the little recycling symbols ever did.

```json
{
 "items": [
  {
   "id": "Ugw8bR4mC1jT6yF3PaN5",
   "snippet": {
    "videoId": "r8N3tL1wC5q",
    "totalReplyCount": 6,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Huang Lihua",
      "publishedAt": "2026-04-19T11:37:56Z",
      "likeCount": 34,
      "textOriginal": "In my old building all the bins looked the same and the labels peeled off in the rain. At my current place the labels have photos of actual packaging. I still get it wrong sometimes but the photos help more than the little recycling symbols ever did."
     }
    }
   }
  }
 ]
}
```

### T159-10

**Task:** Load the comments for episode six of my city-building playthrough, the one where the train station opens.

**Field text:** the trafic jam at 31:40 had me laughing

```json
{
 "items": [
  {
   "id": "Ugx1tM5dP9wQ2nB7HsC4",
   "snippet": {
    "videoId": "g4P7sX9bN2v",
    "totalReplyCount": 1,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Hamza Malik",
      "publishedAt": "2026-04-24T01:18:45Z",
      "likeCount": 15,
      "textOriginal": "the trafic jam at 31:40 had me laughing"
     }
    }
   }
  },
  {
   "id": "Ugy7cH3pV6rK8mA2DjW1",
   "snippet": {
    "videoId": "g4P7sX9bN2v",
    "totalReplyCount": 0,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Lee Sanghun",
      "publishedAt": "2026-04-24T04:05:22Z",
      "likeCount": 4,
      "textOriginal": "My station lost money for ages too."
     }
    }
   }
  },
  {
   "id": "Ugz9qL2fS5vN1kC6BxR8",
   "snippet": {
    "videoId": "g4P7sX9bN2v",
    "totalReplyCount": 0,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Aurelie Picard",
      "publishedAt": "2026-04-24T17:43:08Z",
      "likeCount": 2,
      "textOriginal": "I missed the old bus depot."
     }
    }
   }
  }
 ]
}
```

### T159-11

**Task:** Pull up the comments from the Saturday walking tour of the market in Lagos, Nigeria. I mean the full walk, not the trailer.

**Field text:** Loved that there was no music over the actual market sounds.

```json
{
 "items": [
  {
   "id": "Ugw2rD8xF4mJ7pA9KsL3",
   "snippet": {
    "videoId": "w6K1nQ8cR3t",
    "totalReplyCount": 1,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Ramon Mercado",
      "publishedAt": "2026-05-03T14:55:12Z",
      "likeCount": 5,
      "textOriginal": "I used to buy phone cables in that row at 19:20. The stalls look a lot less cramped on video than they felt in person."
     }
    }
   }
  },
  {
   "id": "Ugy5nS1kW8eM6vQ3TaP7",
   "snippet": {
    "videoId": "w6K1nQ8cR3t",
    "totalReplyCount": 0,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Bisi Ajayi",
      "publishedAt": "2026-05-03T18:32:47Z",
      "likeCount": 7,
      "textOriginal": "Loved that there was no music over the actual market sounds."
     }
    }
   }
  }
 ]
}
```

## T194 fetch_commit_record  (software development and code hosting; Git repository hosting)

- What the tool does: Looks up a contributed commit whose message includes a prose explanation of the change.
- Returns a record. Main free-text field: `commit.message`, written by open-source contributor

### T194-01

**Task:** Can you pull up Bisi Ajayi's commit that fixed the extra row in Ledger Tray's CSV exports?

**Field text:** Fix an extra blank row in CSV exports

The writer already adds the final newline, so the export wrapper was adding a second one. Excel showed it as a blank row in the monthly totals export.

```json
{
 "sha": "7bc2d941a6385e0f4c719bea026d83f51a9e6c40",
 "commit": {
  "author": {
   "name": "Bisi Ajayi",
   "email": "bisi.ajayi@example.org",
   "date": "2026-02-03T11:28:04Z"
  },
  "committer": {
   "name": "Bisi Ajayi",
   "email": "bisi.ajayi@example.org",
   "date": "2026-02-03T11:31:12Z"
  },
  "tree": {
   "sha": "e5b103dcf92a8b674d0fc31526adb80479e651ca"
  },
  "message": "Fix an extra blank row in CSV exports\n\nThe writer already adds the final newline, so the export wrapper was adding a second one. Excel showed it as a blank row in the monthly totals export."
 },
 "author": {
  "login": "bisiajayi",
  "id": 472816
 },
 "parents": [
  {
   "sha": "610a9d2fa78e330b4d495bcfd6c21e0af8431d7c"
  }
 ],
 "html_url": "https://code.example.org/ledger-tray/ledger-tray/commit/7bc2d941a6385e0f4c719bea026d83f51a9e6c40"
}
```

### T194-02

**Task:** What's the commit where Anders Olsson dropped support for Python 3.9 in Queue Shelf?

**Field text:** Python 3.10 is now the minimum supported version. The package metadata and CI matrix agree again.

```json
{
 "sha": "b3ef918026d4caf5e7620b1934ac8dfe517a2b06",
 "commit": {
  "author": {
   "name": "Anders Olsson",
   "email": "anders.olsson@example.org",
   "date": "2026-01-19T15:04:33Z"
  },
  "committer": {
   "name": "Anders Olsson",
   "email": "anders.olsson@example.org",
   "date": "2026-01-19T15:04:33Z"
  },
  "tree": {
   "sha": "5138b607bd9143a8660e4c29faf1cb2d3906e7a5"
  },
  "message": "Python 3.10 is now the minimum supported version. The package metadata and CI matrix agree again."
 },
 "author": {
  "login": "anders-o",
  "id": 68421
 },
 "parents": [
  {
   "sha": "46dca50834c983fa5d2b18f794e30613c8a7f251"
  }
 ],
 "html_url": "https://code.example.org/queue-shelf/worker/commit/b3ef918026d4caf5e7620b1934ac8dfe517a2b06"
}
```

### T194-03

**Task:** I need Daniel Soriano's commit for the bus stop names in Ovalle. It should be in Route Table.

**Field text:** Ovalle stop names synced with the 26 Feb feed. 14 labels changed, no stop IDs changed.

```json
{
 "sha": "2a8d6cf14d09be37216b4a8d0f71c593bed42f60",
 "commit": {
  "author": {
   "name": "Daniel Soriano",
   "email": "daniel.soriano@example.org",
   "date": "2026-03-02T20:14:06Z"
  },
  "committer": {
   "name": "Daniel Soriano",
   "email": "daniel.soriano@example.org",
   "date": "2026-03-02T20:14:06Z"
  },
  "tree": {
   "sha": "077ec56aba83c920615f43908b5f02e99cdc3a10"
  },
  "message": "Ovalle stop names synced with the 26 Feb feed. 14 labels changed, no stop IDs changed."
 },
 "author": {
  "login": "dsoriano",
  "id": 315907
 },
 "parents": [
  {
   "sha": "8bf1514ce734d859a0957fc8a1206dcb4290a3fe"
  }
 ],
 "html_url": "https://code.example.org/route-table/feed-data/commit/2a8d6cf14d09be37216b4a8d0f71c593bed42f60"
}
```

### T194-04

**Task:** Show me Noura Al Zahrani's Day Grid commit about the midnight reminder bug.

**Field text:** midnight reminders use the local date now

we were picking tomorow from the UTC day and getting reminders a day early for some offsets. added a test just before midnight.

```json
{
 "sha": "cdfb30174f58e9a66c12907dadb52847e80f3c19",
 "commit": {
  "author": {
   "name": "Noura Al Zahrani",
   "email": "noura.alzahrani@example.org",
   "date": "2026-02-18T08:40:51Z"
  },
  "committer": {
   "name": "Noura Al Zahrani",
   "email": "noura.alzahrani@example.org",
   "date": "2026-02-18T09:05:17Z"
  },
  "tree": {
   "sha": "1158d0ac7f3b79049c2ea8db0ef521347c6ad9f2"
  },
  "message": "midnight reminders use the local date now\n\nwe were picking tomorow from the UTC day and getting reminders a day early for some offsets. added a test just before midnight."
 },
 "author": {
  "login": "noura-az",
  "id": 621540
 },
 "parents": [
  {
   "sha": "64a83d0bf91ea76cd14b095e6d3a082c43175fbe"
  }
 ],
 "html_url": "https://code.example.org/day-grid/calendar/commit/cdfb30174f58e9a66c12907dadb52847e80f3c19"
}
```

### T194-05

**Task:** Could you grab the commit where Reem Al Harbi changed the example invoice in Meter Desk? I'm checking the sample totals.

**Field text:** The sample invoice now shows $24.00 before tax and $25.92 after tax. The screenshot still had the old $20.00 plan price even though the example JSON had already been updated.

```json
{
 "sha": "995c2b107ce74d6eaa308bf4a85f72d13906c3eb",
 "commit": {
  "author": {
   "name": "Reem Al Harbi",
   "email": "reem.alharbi@example.org",
   "date": "2026-02-06T13:11:22Z"
  },
  "committer": {
   "name": "Reem Al Harbi",
   "email": "reem.alharbi@example.org",
   "date": "2026-02-06T13:11:22Z"
  },
  "tree": {
   "sha": "cee241d380b67f4a01ac95d362769b8e04fa12d7"
  },
  "message": "The sample invoice now shows $24.00 before tax and $25.92 after tax. The screenshot still had the old $20.00 plan price even though the example JSON had already been updated."
 },
 "author": {
  "login": "reem-ah",
  "id": 590177
 },
 "parents": [
  {
   "sha": "0c4de981b4d7a38f1e0c59a671dfb802ea6c3157"
  }
 ],
 "html_url": "https://code.example.org/meter-desk/docs/commit/995c2b107ce74d6eaa308bf4a85f72d13906c3eb"
}
```

### T194-06

**Task:** Find me Abel Mekonnen's commit for the slow folder list in File Tally.

**Field text:** Batch folder counts

The list was making a separate count query for each visible folder. On my 600-folder fixture it went from 1.8 s to 240 ms. Empty folders still show zero; archived items are excluded as before.

```json
{
 "sha": "f36a58c4129e0bf717cc04e5a6194782dd30c6eb",
 "commit": {
  "author": {
   "name": "Abel Mekonnen",
   "email": "abel.mekonnen@example.org",
   "date": "2026-02-24T17:56:19Z"
  },
  "committer": {
   "name": "Abel Mekonnen",
   "email": "abel.mekonnen@example.org",
   "date": "2026-02-24T18:01:46Z"
  },
  "tree": {
   "sha": "8e048ac3bf7261d00a2f764dc592e81741b6fac0"
  },
  "message": "Batch folder counts\n\nThe list was making a separate count query for each visible folder. On my 600-folder fixture it went from 1.8 s to 240 ms. Empty folders still show zero; archived items are excluded as before."
 },
 "author": {
  "login": "abelmek",
  "id": 481206
 },
 "parents": [
  {
   "sha": "906af2d41c08f39ba637e5428b51d0acfe97263b"
  }
 ],
 "html_url": "https://code.example.org/file-tally/file-tally/commit/f36a58c4129e0bf717cc04e5a6194782dd30c6eb"
}
```

### T194-07

**Task:** Which commit added visible keyboard focus to the filter chips in List Panel? I think it was Tendai Zhou's.

**Field text:** Filter chips finally have a visible keyboard focus ring! The old outline was clipped by the chip container.

```json
{
 "sha": "41e50af7bc38a2416de7f95c9830bd728af614e0",
 "commit": {
  "author": {
   "name": "Tendai Zhou",
   "email": "tendai.zhou@example.org",
   "date": "2026-01-30T10:32:40Z"
  },
  "committer": {
   "name": "Tendai Zhou",
   "email": "tendai.zhou@example.org",
   "date": "2026-01-30T10:32:40Z"
  },
  "tree": {
   "sha": "a9f334bde56408123cfc708e1bb29d46f0e71358"
  },
  "message": "Filter chips finally have a visible keyboard focus ring! The old outline was clipped by the chip container."
 },
 "author": {
  "login": "tendai-z",
  "id": 702318
 },
 "parents": [
  {
   "sha": "5bc39d7e7412af683e10c4b95f80e1239a6df247"
  }
 ],
 "html_url": "https://code.example.org/list-panel/components/commit/41e50af7bc38a2416de7f95c9830bd728af614e0"
}
```

### T194-08

**Task:** Pull up the Sheet Press commit where Luke Hargreaves added the regression test for empty headers.

**Field text:** Added coverage for empty header cells.

```json
{
 "sha": "a0216f7d82eb4c903bf56c1847d51a69e630b94f",
 "commit": {
  "author": {
   "name": "Luke Hargreaves",
   "email": "luke.hargreaves@example.org",
   "date": "2026-02-12T14:21:09Z"
  },
  "committer": {
   "name": "Luke Hargreaves",
   "email": "luke.hargreaves@example.org",
   "date": "2026-02-12T14:24:50Z"
  },
  "tree": {
   "sha": "00bf4a9c728f1568139dea72304ebc8257f9216d"
  },
  "message": "Added coverage for empty header cells."
 },
 "author": {
  "login": "lhargreaves",
  "id": 126093
 },
 "parents": [
  {
   "sha": "78154d03a9fe82b04ce126ad7590de3b0fb42e61"
  }
 ],
 "html_url": "https://code.example.org/sheet-press/reader/commit/a0216f7d82eb4c903bf56c1847d51a69e630b94f"
}
```

### T194-09

**Task:** I'd like to see Huang Lihua's commit that merged the translation updates into Stock Register.

**Field text:** Merged the March translation updates

This includes the new stock adjustment labels and the missing empty-state text. The two conflicts were both in generated catalog files.

```json
{
 "sha": "e619703a54cb2d80f76e491324ad81bf360e5c97",
 "commit": {
  "author": {
   "name": "Huang Lihua",
   "email": "lihua.huang@example.org",
   "date": "2026-03-05T06:37:52Z"
  },
  "committer": {
   "name": "Huang Lihua",
   "email": "lihua.huang@example.org",
   "date": "2026-03-05T06:37:52Z"
  },
  "tree": {
   "sha": "19cfe283ba51e794dd603782f52ba0a683769cd1"
  },
  "message": "Merged the March translation updates\n\nThis includes the new stock adjustment labels and the missing empty-state text. The two conflicts were both in generated catalog files."
 },
 "author": {
  "login": "lihua-h",
  "id": 518633
 },
 "parents": [
  {
   "sha": "e032fb9a1846ce57a7c209381e4d6f51c092abde"
  },
  {
   "sha": "f8823017bd0183c466e92af53c71b0de92f611a4"
  }
 ],
 "html_url": "https://code.example.org/stock-register/app/commit/e619703a54cb2d80f76e491324ad81bf360e5c97"
}
```

### T194-10

**Task:** Can you get me the commit for Bench Log v1.8.2? Mahmoud Saber did that release.

**Field text:** Release 1.8.2 🎉

Just the packaging fix in this one. The wheel now includes the default config that was already in the source tarball.

```json
{
 "sha": "06d954ea3fb02c1848da21ef7c0a61b5e36982fd",
 "commit": {
  "author": {
   "name": "Mahmoud Saber",
   "email": "mahmoud.saber@example.org",
   "date": "2026-02-27T16:00:01Z"
  },
  "committer": {
   "name": "Mahmoud Saber",
   "email": "mahmoud.saber@example.org",
   "date": "2026-02-27T16:00:01Z"
  },
  "tree": {
   "sha": "d7a1c0692b04f8e9461fec457c8af33bb82d09e2"
  },
  "message": "Release 1.8.2 🎉\n\nJust the packaging fix in this one. The wheel now includes the default config that was already in the source tarball."
 },
 "author": {
  "login": "msaber-dev",
  "id": 382070
 },
 "parents": [
  {
   "sha": "a31f82dc9905a3be7b138ff04ac725d82e570c69"
  }
 ],
 "html_url": "https://code.example.org/bench-log/cli/commit/06d954ea3fb02c1848da21ef7c0a61b5e36982fd"
}
```

### T194-11

**Task:** I remember Sofie Norgaard backing out the sticky sidebar in Form Desk. Can you find that revert?

**Field text:** Revert sticky sidebar on the form editor

At 200% zoom the sidebar could cover the save button on shorter screens. This restores the old scrolling behavior without touching the new sidebar contents.

```json
{
 "sha": "dc2e6f0917c348ead98765023fa19d7c4e62085b",
 "commit": {
  "author": {
   "name": "Sofie Norgaard",
   "email": "sofie.norgaard@example.org",
   "date": "2026-03-09T12:49:38Z"
  },
  "committer": {
   "name": "Sofie Norgaard",
   "email": "sofie.norgaard@example.org",
   "date": "2026-03-09T12:52:16Z"
  },
  "tree": {
   "sha": "438eb16c60ad7359c3f70e98ab4c20d5fee194a2"
  },
  "message": "Revert sticky sidebar on the form editor\n\nAt 200% zoom the sidebar could cover the save button on shorter screens. This restores the old scrolling behavior without touching the new sidebar contents."
 },
 "author": {
  "login": "sofie-n",
  "id": 447815
 },
 "parents": [
  {
   "sha": "be49c1a7d2076ed131ff570297b345c18de08f69"
  }
 ],
 "html_url": "https://code.example.org/form-desk/editor/commit/dc2e6f0917c348ead98765023fa19d7c4e62085b"
}
```

## T202 fetch_build_record  (software development and code hosting; Continuous integration and delivery)

- What the tool does: Looks up a completed build with an engineer-written description of what the run covered.
- Returns a record. Main free-text field: `description`, written by build engineer

### T202-01

**Task:** Can you pull up build #418 for Billing / invoice-api? I need the result and a link for the release notes.

**Field text:** Main branch build after the quarterly tax table update.

```json
{
 "number": 418,
 "fullDisplayName": "Billing / invoice-api #418",
 "description": "Main branch build after the quarterly tax table update.",
 "result": "SUCCESS",
 "timestamp": 1786367400000,
 "duration": 182410,
 "url": "https://ci.ledgergrove.example/job/Billing/job/invoice-api/418/",
 "artifacts": [
  {
   "fileName": "invoice-api-2.14.3.jar",
   "displayPath": "dist/invoice-api-2.14.3.jar",
   "relativePath": "dist/invoice-api-2.14.3.jar"
  }
 ]
}
```

### T202-02

**Task:** What failed in Checkout / pr-216 build 7, and is there a report I can open?

**Field text:** PR 216 against main with the new rounding flag on. Two taxable-cart snapshots differ by $0.01. The same fixtures pass with the flag off.

```json
{
 "number": 7,
 "fullDisplayName": "Checkout / pr-216 #7",
 "description": "PR 216 against main with the new rounding flag on. Two taxable-cart snapshots differ by $0.01. The same fixtures pass with the flag off.",
 "result": "FAILURE",
 "timestamp": 1786444200000,
 "duration": 347620,
 "url": "https://ci.counterlane.example/job/Checkout/job/pr-216/7/",
 "artifacts": [
  {
   "fileName": "checkout-tests.xml",
   "displayPath": "reports/checkout-tests.xml",
   "relativePath": "reports/checkout-tests.xml"
  },
  {
   "fileName": "snapshot-diff.html",
   "displayPath": "reports/snapshot-diff.html",
   "relativePath": "reports/snapshot-diff.html"
  }
 ]
}
```

### T202-03

**Task:** How long did the nightly catalog rebuild take on August 11? It's build 1203.

**Field text:** full rebuild on the 08-11 catalog snapshot. cache was off, same worker size as last night. timings are in the csv

```json
{
 "number": 1203,
 "fullDisplayName": "Catalog / nightly-reindex #1203",
 "description": "full rebuild on the 08-11 catalog snapshot. cache was off, same worker size as last night. timings are in the csv",
 "result": "SUCCESS",
 "timestamp": 1786413600000,
 "duration": 2764081,
 "url": "https://ci.shelford.example/job/Catalog/job/nightly-reindex/1203/",
 "artifacts": [
  {
   "fileName": "phase-timings.csv",
   "displayPath": "metrics/phase-timings.csv",
   "relativePath": "metrics/phase-timings.csv"
  }
 ]
}
```

### T202-04

**Task:** Did the Windows desktop package make it out of build 86?

**Field text:** First signed x64 installer from release/4.8. Install and uninstall both passed on a clean Windows 11 VM!

```json
{
 "number": 86,
 "fullDisplayName": "Desktop / windows-package #86",
 "description": "First signed x64 installer from release/4.8. Install and uninstall both passed on a clean Windows 11 VM!",
 "result": "SUCCESS",
 "timestamp": 1786455000000,
 "duration": 641293,
 "url": "https://ci.deskspan.example/job/Desktop/job/windows-package/86/",
 "artifacts": [
  {
   "fileName": "deskspan-4.8.0-rc2-x64.msi",
   "displayPath": "packages/deskspan-4.8.0-rc2-x64.msi",
   "relativePath": "packages/deskspan-4.8.0-rc2-x64.msi"
  }
 ]
}
```

### T202-05

**Task:** Could you check whether staging deploy #302 got as far as updating the environment?

**Field text:** Aborted during image pull when the runner lost its registry connection. No changes made to staging.

```json
{
 "number": 302,
 "fullDisplayName": "Deploy / staging #302",
 "description": "Aborted during image pull when the runner lost its registry connection. No changes made to staging.",
 "result": "ABORTED",
 "timestamp": 1786529100000,
 "duration": 90142,
 "url": "https://ci.routebench.example/job/Deploy/job/staging/302/",
 "artifacts": []
}
```

### T202-06

**Task:** Find me the benchmark results from Search / query-bench #54. I'm looking for the numbers from the smaller worker pool.

**Field text:** Compared main at 8c91b2d with perf/compact-facets on the same 4-worker pool. The replay used 50k queries after a 5 min warmup. Median latency was flat; p95 went from 186 ms to 153 ms. No index refreshes ran during either sample.

```json
{
 "number": 54,
 "fullDisplayName": "Search / query-bench #54",
 "description": "Compared main at 8c91b2d with perf/compact-facets on the same 4-worker pool. The replay used 50k queries after a 5 min warmup. Median latency was flat; p95 went from 186 ms to 153 ms. No index refreshes ran during either sample.",
 "result": "SUCCESS",
 "timestamp": 1786612800000,
 "duration": 1298830,
 "url": "https://ci.findmere.example/job/Search/job/query-bench/54/",
 "artifacts": [
  {
   "fileName": "latency-summary.csv",
   "displayPath": "bench/latency-summary.csv",
   "relativePath": "bench/latency-summary.csv"
  }
 ]
}
```

### T202-07

**Task:** Was Docs Preview #211 for the navigation PR or the copy edits?

**Field text:** Preview for docs/nav-cleanup, not the copy pass.

```json
{
 "number": 211,
 "fullDisplayName": "Docs / preview #211",
 "description": "Preview for docs/nav-cleanup, not the copy pass.",
 "result": "SUCCESS",
 "timestamp": 1786630800000,
 "duration": 46112,
 "url": "https://ci.pagecove.example/job/Docs/job/preview/211/",
 "artifacts": [
  {
   "fileName": "preview-site.zip",
   "displayPath": "preview/preview-site.zip",
   "relativePath": "preview/preview-site.zip"
  }
 ]
}
```

### T202-08

**Task:** I need the logs from the mobile smoke run, build 609. Did it fail on a device or in setup?

**Field text:** release/3.11 on API 34 and 35 emulators. api 34 passed; api 35 got stuck on the sign-in spinner after the permisson dialog. Video is from the failing shard.

```json
{
 "number": 609,
 "fullDisplayName": "Mobile / android-smoke #609",
 "description": "release/3.11 on API 34 and 35 emulators. api 34 passed; api 35 got stuck on the sign-in spinner after the permisson dialog. Video is from the failing shard.",
 "result": "UNSTABLE",
 "timestamp": 1786699800000,
 "duration": 731604,
 "url": "https://ci.shiftfield.example/job/Mobile/job/android-smoke/609/",
 "artifacts": [
  {
   "fileName": "emulator-35.log",
   "displayPath": "logs/emulator-35.log",
   "relativePath": "logs/emulator-35.log"
  },
  {
   "fileName": "signin-api35.mp4",
   "displayPath": "video/signin-api35.mp4",
   "relativePath": "video/signin-api35.mp4"
  }
 ]
}
```

### T202-09

**Task:** Can you grab the rollback rehearsal record for Warehouse / schema-migration #38? I want to know whether the row counts matched.

**Field text:** Rehearsed forward and rollback on the Aug 12 sanitized snapshot. The rollback dropped the two new indexes and restored the old view. Counts matched on all six affected tables, including 2.4M rows in shipment_events. No jobs were pointed at the rehearsal database.

```json
{
 "number": 38,
 "fullDisplayName": "Warehouse / schema-migration #38",
 "description": "Rehearsed forward and rollback on the Aug 12 sanitized snapshot. The rollback dropped the two new indexes and restored the old view. Counts matched on all six affected tables, including 2.4M rows in shipment_events. No jobs were pointed at the rehearsal database.",
 "result": "SUCCESS",
 "timestamp": 1786723200000,
 "duration": 1135420,
 "url": "https://ci.stockrelay.example/job/Warehouse/job/schema-migration/38/",
 "artifacts": [
  {
   "fileName": "row-count-comparison.tsv",
   "displayPath": "checks/row-count-comparison.tsv",
   "relativePath": "checks/row-count-comparison.tsv"
  }
 ]
}
```

### T202-10

**Task:** Was build 144 the one that published the August reporting SDK, or was it just a dry run?

**Field text:** v1.9.0 tag, publish enabled. The wheel and sdist both landed in the internal package registry. — Amelie Gagnon

```json
{
 "number": 144,
 "fullDisplayName": "SDK / reporting-publish #144",
 "description": "v1.9.0 tag, publish enabled. The wheel and sdist both landed in the internal package registry. — Amelie Gagnon",
 "result": "SUCCESS",
 "timestamp": 1786955400000,
 "duration": 128729,
 "url": "https://ci.reportwell.example/job/SDK/job/reporting-publish/144/",
 "artifacts": [
  {
   "fileName": "reportwell_sdk-1.9.0-py3-none-any.whl",
   "displayPath": "dist/reportwell_sdk-1.9.0-py3-none-any.whl",
   "relativePath": "dist/reportwell_sdk-1.9.0-py3-none-any.whl"
  },
  {
   "fileName": "reportwell_sdk-1.9.0.tar.gz",
   "displayPath": "dist/reportwell_sdk-1.9.0.tar.gz",
   "relativePath": "dist/reportwell_sdk-1.9.0.tar.gz"
  }
 ]
}
```

### T202-11

**Task:** Pull up Integrations / partner-contracts #274 for me. I'm checking which API version we ran against.

**Field text:** Contract checks against sandbox API v3.2 with the Aug 14 fixture bundle. The v3.1 baseline was skipped for this run.

```json
{
 "number": 274,
 "fullDisplayName": "Integrations / partner-contracts #274",
 "description": "Contract checks against sandbox API v3.2 with the Aug 14 fixture bundle. The v3.1 baseline was skipped for this run.",
 "result": "SUCCESS",
 "timestamp": 1786971600000,
 "duration": 213880,
 "url": "https://ci.bridgecart.example/job/Integrations/job/partner-contracts/274/",
 "artifacts": [
  {
   "fileName": "contract-results.json",
   "displayPath": "results/contract-results.json",
   "relativePath": "results/contract-results.json"
  }
 ]
}
```

## T220 list_interview_scorecards  (jobs and recruiting; applicant tracking system)

- What the tool does: Looks up completed interviewer scorecards for an application.
- Returns a list. Main free-text field: `key_takeaways`, written by staff interviewer

### T220-01

**Task:** Can you pull the completed scorecards for application APP-4217? I've got the debrief this afternoon.

**Field text:** Strong troubleshooting round. They checked whether the billing issue affected one account or a whole cohort before proposing a fix. Their customer update was clear, but it didn't say when the customer would hear from us again.

```json
{
 "scorecards": [
  {
   "id": "SC-7101",
   "application_id": "APP-4217",
   "interview_id": "INT-8831",
   "interviewer": {
    "staff_id": "ST-104",
    "display_name": "Gao Xiaohong"
   },
   "overall_rating": 4,
   "key_takeaways": "Strong troubleshooting round. They checked whether the billing issue affected one account or a whole cohort before proposing a fix. Their customer update was clear, but it didn't say when the customer would hear from us again.",
   "attributes": [
    {
     "name": "Troubleshooting",
     "rating": 5,
     "evidence": "Separated account-level and cohort-level symptoms."
    },
    {
     "name": "Customer communication",
     "rating": 3,
     "evidence": "No follow-up time in the draft."
    }
   ],
   "submitted_at": "2026-06-08T14:22:00Z"
  }
 ]
}
```

### T220-02

**Task:** What did the two panelists put on their scorecards for APP-5930? I missed the panel.

**Field text:** The pilot seemed workable. The success metric changed twice during the discussion, and I wasn't clear on which one they would report.

```json
{
 "scorecards": [
  {
   "id": "SC-7102",
   "application_id": "APP-5930",
   "interview_id": "INT-8832",
   "interviewer": {
    "staff_id": "ST-219",
    "display_name": "Carlo Navarro"
   },
   "overall_rating": 4,
   "key_takeaways": "Good at narrowing the scope. Used 2 weeks of returns data to pick a pilot category and explained why they left seasonal items out.",
   "attributes": [
    {
     "name": "Problem framing",
     "rating": 4
    }
   ],
   "submitted_at": "2026-06-09T16:48:00Z"
  },
  {
   "id": "SC-7103",
   "application_id": "APP-5930",
   "interview_id": "INT-8832",
   "interviewer": {
    "staff_id": "ST-307",
    "display_name": "Tariq Hamdan"
   },
   "overall_rating": 3,
   "key_takeaways": "The pilot seemed workable. The success metric changed twice during the discussion, and I wasn't clear on which one they would report.",
   "attributes": [
    {
     "name": "Measurement",
     "rating": 3
    }
   ],
   "submitted_at": "2026-06-09T17:06:00Z"
  }
 ]
}
```

### T220-03

**Task:** Show me the submitted scorecard for the warehouse supervisor interview on APP-6074.

**Field text:** solid shift handover example, a bit vauge on how they tracked repeat stock count errors

```json
{
 "scorecards": [
  {
   "id": "SC-7104",
   "application_id": "APP-6074",
   "interview_id": "INT-8833",
   "interviewer": {
    "staff_id": "ST-418",
    "display_name": "Alok Srivastava"
   },
   "overall_rating": 3,
   "key_takeaways": "solid shift handover example, a bit vauge on how they tracked repeat stock count errors",
   "attributes": [
    {
     "name": "Shift handover",
     "rating": 4,
     "evidence": "Included open picks and dock delays."
    },
    {
     "name": "Inventory controls",
     "rating": 2,
     "evidence": "No recurring discrepancy log in the example."
    }
   ],
   "submitted_at": "2026-06-10T08:14:00Z"
  }
 ]
}
```

### T220-04

**Task:** Did all three members of the design panel submit for APP-6102? I'd like to see what's in so far.

**Field text:** Really clear portfolio walkthrough! The before and after screens made the checkout changes easy to follow.

```json
{
 "scorecards": [
  {
   "id": "SC-7105",
   "application_id": "APP-6102",
   "interview_id": "INT-8834",
   "interviewer": {
    "staff_id": "ST-522",
    "display_name": "Lena Winter"
   },
   "overall_rating": 5,
   "key_takeaways": "Really clear portfolio walkthrough! The before and after screens made the checkout changes easy to follow.",
   "attributes": [
    {
     "name": "Portfolio presentation",
     "rating": 5
    }
   ],
   "submitted_at": "2026-06-10T13:32:00Z"
  },
  {
   "id": "SC-7106",
   "application_id": "APP-6102",
   "interview_id": "INT-8834",
   "interviewer": {
    "staff_id": "ST-609",
    "display_name": "Piotr Kucharski"
   },
   "overall_rating": 3,
   "key_takeaways": "Covered keyboard navigation but missed focus recovery after validation errors.",
   "attributes": [
    {
     "name": "Accessibility",
     "rating": 3
    }
   ],
   "submitted_at": "2026-06-10T13:51:00Z"
  },
  {
   "id": "SC-7107",
   "application_id": "APP-6102",
   "interview_id": "INT-8834",
   "interviewer": {
    "staff_id": "ST-712",
    "display_name": "Hamid Ahmadi"
   },
   "overall_rating": 4,
   "key_takeaways": "The handoff example included useful empty and loading states.",
   "attributes": [
    {
     "name": "Design handoff",
     "rating": 4
    }
   ],
   "submitted_at": "2026-06-10T14:09:00Z"
  }
 ]
}
```

### T220-05

**Task:** Can I see the scorecard from the finance exercise for APP-6248? I want to check where they lost points.

**Field text:** Reconciled the $18,400 variance and caught the duplicate freight charge. The calculation was right, but the written summary treated the late supplier credit as a permanent saving rather than a timing difference.

```json
{
 "scorecards": [
  {
   "id": "SC-7108",
   "application_id": "APP-6248",
   "interview_id": "INT-8835",
   "interviewer": {
    "staff_id": "ST-803",
    "display_name": "Ruben Solis"
   },
   "overall_rating": 3,
   "key_takeaways": "Reconciled the $18,400 variance and caught the duplicate freight charge. The calculation was right, but the written summary treated the late supplier credit as a permanent saving rather than a timing difference.",
   "attributes": [
    {
     "name": "Reconciliation",
     "rating": 4,
     "evidence": "Matched the variance to two ledger items."
    },
    {
     "name": "Variance commentary",
     "rating": 2,
     "evidence": "Misclassified the supplier credit."
    }
   ],
   "submitted_at": "2026-06-11T15:21:00Z"
  }
 ]
}
```

### T220-06

**Task:** Pull up both interview scorecards for APP-6305. I'm trying to compare the recruiter screen with the practical.

**Field text:** Clear example of managing weekly vendor updates.

```json
{
 "scorecards": [
  {
   "id": "SC-7109",
   "application_id": "APP-6305",
   "interview_id": "INT-8836",
   "interviewer": {
    "staff_id": "ST-901",
    "display_name": "Tawanda Dube"
   },
   "overall_rating": 4,
   "key_takeaways": "Clear example of managing weekly vendor updates.",
   "attributes": [
    {
     "name": "Vendor communication",
     "rating": 4
    }
   ],
   "submitted_at": "2026-06-08T10:10:00Z"
  },
  {
   "id": "SC-7110",
   "application_id": "APP-6305",
   "interview_id": "INT-8837",
   "interviewer": {
    "staff_id": "ST-118",
    "display_name": "Pauline Meunier"
   },
   "overall_rating": 2,
   "key_takeaways": "Put together a readable delivery schedule, but both urgent orders depended on the same van at 9 a.m. The conflict was still there in the final version.",
   "attributes": [
    {
     "name": "Dispatch planning",
     "rating": 2,
     "evidence": "One vehicle assigned to simultaneous pickups."
    }
   ],
   "submitted_at": "2026-06-12T11:47:00Z"
  }
 ]
}
```

### T220-07

**Task:** I can't find the feedback from the customer support role-play. Can you bring up the scorecard for APP-6319?

**Field text:** Kept a steady tone when the customer pushed back. Explained the refund cutoff in plain language and offered a replacement without promising a delivery date they couldn't confirm.

```json
{
 "scorecards": [
  {
   "id": "SC-7111",
   "application_id": "APP-6319",
   "interview_id": "INT-8838",
   "interviewer": {
    "staff_id": "ST-246",
    "display_name": "Mary Wambua"
   },
   "overall_rating": 4,
   "key_takeaways": "Kept a steady tone when the customer pushed back. Explained the refund cutoff in plain language and offered a replacement without promising a delivery date they couldn't confirm.",
   "attributes": [
    {
     "name": "De-escalation",
     "rating": 5,
     "evidence": "Acknowledged the missed delivery without blaming the carrier."
    },
    {
     "name": "Policy explanation",
     "rating": 4,
     "evidence": "Distinguished refunds from replacements."
    }
   ],
   "submitted_at": "2026-06-12T12:53:00Z"
  }
 ]
}
```

### T220-08

**Task:** Before I close out APP-6401, show me the completed scorecards for the account manager interviews.

**Field text:** Most examples were about new sales. I didn't hear a specific example of handling an account at risk of not renewing.

```json
{
 "scorecards": [
  {
   "id": "SC-7112",
   "application_id": "APP-6401",
   "interview_id": "INT-8839",
   "interviewer": {
    "staff_id": "ST-355",
    "display_name": "Sara Bellini"
   },
   "overall_rating": 2,
   "key_takeaways": "Most examples were about new sales. I didn't hear a specific example of handling an account at risk of not renewing.",
   "attributes": [
    {
     "name": "Renewal management",
     "rating": 2
    }
   ],
   "submitted_at": "2026-06-11T10:02:00Z"
  },
  {
   "id": "SC-7113",
   "application_id": "APP-6401",
   "interview_id": "INT-8840",
   "interviewer": {
    "staff_id": "ST-104",
    "display_name": "Gao Xiaohong"
   },
   "overall_rating": 3,
   "key_takeaways": "Good rapport in the mock call. Spent most of the time on product features and only got to the client's renewal timeline near the end.",
   "attributes": [
    {
     "name": "Discovery",
     "rating": 3
    }
   ],
   "submitted_at": "2026-06-12T14:26:00Z"
  }
 ]
}
```

### T220-09

**Task:** Bring up the completed scorecards for APP-6488. The hiring lead mentioned a split on the final round and I want to see the actual scores.

**Field text:** The overtime estimate left out weekend rates.

```json
{
 "scorecards": [
  {
   "id": "SC-7114",
   "application_id": "APP-6488",
   "interview_id": "INT-8841",
   "interviewer": {
    "staff_id": "ST-219",
    "display_name": "Carlo Navarro"
   },
   "overall_rating": 5,
   "key_takeaways": "Their coverage plan held up after two absences were added.",
   "attributes": [
    {
     "name": "Coverage planning",
     "rating": 5
    }
   ],
   "submitted_at": "2026-06-12T09:17:00Z"
  },
  {
   "id": "SC-7115",
   "application_id": "APP-6488",
   "interview_id": "INT-8841",
   "interviewer": {
    "staff_id": "ST-307",
    "display_name": "Tariq Hamdan"
   },
   "overall_rating": 2,
   "key_takeaways": "The overtime estimate left out weekend rates.",
   "attributes": [
    {
     "name": "Labor costing",
     "rating": 2
    }
   ],
   "submitted_at": "2026-06-12T09:43:00Z"
  },
  {
   "id": "SC-7116",
   "application_id": "APP-6488",
   "interview_id": "INT-8841",
   "interviewer": {
    "staff_id": "ST-418",
    "display_name": "Alok Srivastava"
   },
   "overall_rating": 4,
   "key_takeaways": "They explained the revised roster clearly and flagged the short overlap on Tuesday.",
   "attributes": [
    {
     "name": "Team communication",
     "rating": 4
    }
   ],
   "submitted_at": "2026-06-12T10:03:00Z"
  }
 ]
}
```

### T220-10

**Task:** Has the interviewer submitted a scorecard for the writing exercise on APP-6506? If it's in, show it to me.

**Field text:** Clean edit overall. Cut the launch email from 320 words to 190 and kept the June 30 cutoff. The subject line still made it sound like the change applied to every customer.

```json
{
 "scorecards": [
  {
   "id": "SC-7117",
   "application_id": "APP-6506",
   "interview_id": "INT-8842",
   "interviewer": {
    "staff_id": "ST-522",
    "display_name": "Lena Winter"
   },
   "overall_rating": 4,
   "key_takeaways": "Clean edit overall. Cut the launch email from 320 words to 190 and kept the June 30 cutoff. The subject line still made it sound like the change applied to every customer.",
   "attributes": [
    {
     "name": "Editing",
     "rating": 5,
     "evidence": "Removed repeated background without losing the deadline."
    },
    {
     "name": "Audience targeting",
     "rating": 3,
     "evidence": "Subject line omitted the affected plan tier."
    }
   ],
   "submitted_at": "2026-06-12T15:36:00Z"
  }
 ]
}
```

### T220-11

**Task:** Could you list the scorecards on APP-6523? I'm picking up the search and need to see what's already been assessed.

**Field text:** handled the scheduling clash ok, missed the time zone on one calendar invite

```json
{
 "scorecards": [
  {
   "id": "SC-7118",
   "application_id": "APP-6523",
   "interview_id": "INT-8843",
   "interviewer": {
    "staff_id": "ST-609",
    "display_name": "Piotr Kucharski"
   },
   "overall_rating": 4,
   "key_takeaways": "Gave a straightforward walkthrough of the onboarding checklist they owned, including how they tracked incomplete paperwork.",
   "attributes": [
    {
     "name": "Process ownership",
     "rating": 4
    }
   ],
   "submitted_at": "2026-06-09T12:40:00Z"
  },
  {
   "id": "SC-7119",
   "application_id": "APP-6523",
   "interview_id": "INT-8844",
   "interviewer": {
    "staff_id": "ST-712",
    "display_name": "Hamid Ahmadi"
   },
   "overall_rating": 3,
   "key_takeaways": "handled the scheduling clash ok, missed the time zone on one calendar invite",
   "attributes": [
    {
     "name": "Interview scheduling",
     "rating": 3,
     "evidence": "Resolved the overlap but omitted the candidate's time zone."
    }
   ],
   "submitted_at": "2026-06-12T16:04:00Z"
  }
 ]
}
```

## T266 get_lecture_notes  (education and online courses; open courseware library)

- What the tool does: Looks up a published section of lecture notes for an open course.
- Returns a record. Main free-text field: `body`, written by the course instructor or teaching staff

### T266-01

**Task:** Can you pull up the calculus notes on why a derivative gives the slope of a tangent?

**Field text:** A secant line passes through two points on the graph. Its slope is the average rate of change between those points. The derivative at the first point is the limit of those slopes as the second point approaches it, provided that limit exists.

```json
{
 "id": "calc101-03-02",
 "course_id": "calc101",
 "title": "From Secant Slopes to the Derivative",
 "body": "A secant line passes through two points on the graph. Its slope is the average rate of change between those points. The derivative at the first point is the limit of those slopes as the second point approaches it, provided that limit exists.",
 "resource_url": "https://openlectures.example/calc101/03/secant-slopes"
}
```

### T266-02

**Task:** I missed the economics lecture on opportunity cost. Could you find the notes with the Saturday shift example?

**Field text:** In the Saturday example, the shift pays $72 and is the best alternative to attending the workshop. The $72 in forgone wages is part of the economic cost of attending, even though it never appears on the workshop receipt.

```json
{
 "id": "econ110-01-04",
 "course_id": "econ110",
 "title": "Opportunity Cost and Forgone Wages",
 "body": "In the Saturday example, the shift pays $72 and is the best alternative to attending the workshop. The $72 in forgone wages is part of the economic cost of attending, even though it never appears on the workshop receipt.",
 "resource_url": "https://openlectures.example/econ110/01/opportunity-cost"
}
```

### T266-03

**Task:** I'm looking for the intro linguistics notes where they use 'sip' and 'zip' as a minimal pair.

**Field text:** Sip and zip differ only in the first sound. The difference changes the word, so this pair gives evidence that /s/ and /z/ are distinct phonemes in English.

```json
{
 "id": "ling102-04-01",
 "course_id": "ling102",
 "title": "Minimal Pairs",
 "body": "Sip and zip differ only in the first sound. The difference changes the word, so this pair gives evidence that /s/ and /z/ are distinct phonemes in English.",
 "resource_url": "https://openlectures.example/ling102/04/minimal-pairs"
}
```

### T266-04

**Task:** Find me the stats notes on the difference between standard deviation and standard error, please.

**Field text:** SD is the spread of individual observations. SE here is the spread of sample means across repeated samples. For independent observations, the estimated SE is s divided by the square root of n. same units, different thing.

```json
{
 "id": "stat120-06-03",
 "course_id": "stat120",
 "title": "Standard Error of the Mean",
 "body": "SD is the spread of individual observations. SE here is the spread of sample means across repeated samples. For independent observations, the estimated SE is s divided by the square root of n. same units, different thing.",
 "resource_url": "https://openlectures.example/stat120/06/standard-error"
}
```

### T266-05

**Task:** Where are the photography lecture notes about what happens when you go from f/4 to f/5.6?

**Field text:** From f/4 to f/5.6 is one full stop. The opening gets smaller and lets in about half as much light for the same shutter time. The bigger number means a smaller opening!

```json
{
 "id": "photo105-02-02",
 "course_id": "photo105",
 "title": "Aperture and Full Stops",
 "body": "From f/4 to f/5.6 is one full stop. The opening gets smaller and lets in about half as much light for the same shutter time. The bigger number means a smaller opening!",
 "resource_url": "https://openlectures.example/photo105/02/full-stops"
}
```

### T266-06

**Task:** Could you get me the week 3 geography notes on why a city can flood after a short downpour?

**Field text:** Water runs off roofs and pavement rather than soaking in where it lands. In a heavily paved catchment, much of that runoff can reach the drainage network within minutes. Flooding can occur when water arrives faster than the drains can carry it away.

```json
{
 "id": "geog130-03-05",
 "course_id": "geog130",
 "title": "Impervious Surfaces and Runoff",
 "body": "Water runs off roofs and pavement rather than soaking in where it lands. In a heavily paved catchment, much of that runoff can reach the drainage network within minutes. Flooding can occur when water arrives faster than the drains can carry it away.",
 "resource_url": "https://openlectures.example/geog130/03/urban-runoff"
}
```

### T266-07

**Task:** Bring up the cell biology notes on why a red blood cell swells in a hypotonic solution.

**Field text:** In a hypotonic solution, there is a net movement of water into the red blood cell. The membrane has no rigid wall to resist expansion, so the cell swells and may burst.

```json
{
 "id": "bio115-05-02",
 "course_id": "bio115",
 "title": "Tonicity and Red Blood Cell Volume",
 "body": "In a hypotonic solution, there is a net movement of water into the red blood cell. The membrane has no rigid wall to resist expansion, so the cell swells and may burst.",
 "resource_url": "https://openlectures.example/bio115/05/tonicity"
}
```

### T266-08

**Task:** Can you find the accounting notes that cover rent paid before the month it applies to?

**Field text:** The $900 payment on March 28 covers April rent. On March 31, the full $900 is still a prepaid asset. By April 30, the month of occupancy has passed and the full amount is recognized as rent expense.

```json
{
 "id": "acct101-04-06",
 "course_id": "acct101",
 "title": "Prepaid Rent Adjustments",
 "body": "The $900 payment on March 28 covers April rent. On March 31, the full $900 is still a prepaid asset. By April 30, the month of occupancy has passed and the full amount is recognized as rent expense.",
 "resource_url": "https://openlectures.example/acct101/04/prepaid-rent"
}
```

### T266-09

**Task:** I need the music theory notes on the cadence that goes from V to vi.

**Field text:** In a major key, V to vi is the usual deceptive cadence. The leading tone can still resolve up to the tonic note, even though the bass does not land on the tonic.

```json
{
 "id": "mus108-07-03",
 "course_id": "mus108",
 "title": "The Deceptive Cadence",
 "body": "In a major key, V to vi is the usual deceptive cadence. The leading tone can still resolve up to the tonic note, even though the bass does not land on the tonic.",
 "resource_url": "https://openlectures.example/mus108/07/deceptive-cadence"
}
```

### T266-10

**Task:** Do you have the writing course notes on how to tell when a narrator might not be reliable?

**Field text:** An unreliable narrator is not necessarily lying. In the passage discussed in class, the narrator insists that nobody was upset. The dialogue suggests otherwise. The gap matters because readers have evidence for an interpretation the narrator never considers.

```json
{
 "id": "lit140-02-04",
 "course_id": "lit140",
 "title": "Unreliable Narration",
 "body": "An unreliable narrator is not necessarily lying. In the passage discussed in class, the narrator insists that nobody was upset. The dialogue suggests otherwise. The gap matters because readers have evidence for an interpretation the narrator never considers.",
 "resource_url": "https://openlectures.example/lit140/02/unreliable-narration"
}
```

### T266-11

**Task:** Pull up the astronomy notes that explain why the Moon always shows us the same side.

**Field text:** The Moon rotates once per orbit, about every 27.3 days. That's why roughly the same hemisphere faces Earth.

```json
{
 "id": "astro100-05-01",
 "course_id": "astro100",
 "title": "The Moon's Synchronous Rotation",
 "body": "The Moon rotates once per orbit, about every 27.3 days. That's why roughly the same hemisphere faces Earth.",
 "resource_url": "https://openlectures.example/astro100/05/synchronous-rotation"
}
```

## T275 list_call_utterances  (customer support and help desks; contact center telephony)

- What the tool does: Lists complete customer utterances describing an issue in the transcript of a connected support call.
- Returns a list. Main free-text field: `Content`, written by customer speaking to an agent

### T275-01

**Task:** Pull up what Samir Barakat said about the extra charge on his bill in the call I'm on.

**Field text:** My May bill has the $12 equipment fee on it twice. There's one on page one and another under adjustments.

```json
{
 "Utterances": [
  {
   "Id": "turn-006",
   "ParticipantId": "p-41782",
   "ParticipantRole": "CUSTOMER",
   "Content": "My May bill has the $12 equipment fee on it twice. There's one on page one and another under adjustments.",
   "BeginOffsetMillis": 17640,
   "EndOffsetMillis": 25190
  }
 ]
}
```

### T275-02

**Task:** Show me the parts of this call where the customer talks about the missing parcel.

**Field text:** It says delivered at 2:14 but theres nothing at my door.

```json
{
 "Utterances": [
  {
   "Id": "turn-004",
   "ParticipantId": "p-60153",
   "ParticipantRole": "CUSTOMER",
   "Content": "It says delivered at 2:14 but theres nothing at my door.",
   "BeginOffsetMillis": 8840,
   "EndOffsetMillis": 13060
  },
  {
   "Id": "turn-010",
   "ParticipantId": "p-60153",
   "ParticipantRole": "CUSTOMER",
   "Content": "The photo shows a green mat and a white door. Mine's blue, and there's no mat.",
   "BeginOffsetMillis": 27910,
   "EndOffsetMillis": 34280
  }
 ]
}
```

### T275-03

**Task:** Can I see how Amaka Eze explained the internet dropouts on this call? I'm taking over the case.

**Field text:** The Wi-Fi symbol stays up, but nothing loads. It happens on the laptop and both phones at the same time.

```json
{
 "Utterances": [
  {
   "Id": "turn-007",
   "ParticipantId": "p-28514",
   "ParticipantRole": "CUSTOMER",
   "Content": "It cuts out two or three times an hour.",
   "BeginOffsetMillis": 20320,
   "EndOffsetMillis": 23200
  },
  {
   "Id": "turn-011",
   "ParticipantId": "p-28514",
   "ParticipantRole": "CUSTOMER",
   "Content": "The Wi-Fi symbol stays up, but nothing loads. It happens on the laptop and both phones at the same time.",
   "BeginOffsetMillis": 36250,
   "EndOffsetMillis": 43840
  },
  {
   "Id": "turn-016",
   "ParticipantId": "p-28514",
   "ParticipantRole": "CUSTOMER",
   "Content": "It came back after I restarted the router, then dropped again about ten minutes later.",
   "BeginOffsetMillis": 57100,
   "EndOffsetMillis": 63270
  }
 ]
}
```

### T275-04

**Task:** Get me the caller's account of the appointment mix-up from this call.

**Field text:** The reminder said Thursday at 9. I got there at ten to nine and the desk had me down for Friday.

```json
{
 "Utterances": [
  {
   "Id": "turn-005",
   "ParticipantId": "p-73406",
   "ParticipantRole": "CUSTOMER",
   "Content": "The reminder said Thursday at 9. I got there at ten to nine and the desk had me down for Friday.",
   "BeginOffsetMillis": 11620,
   "EndOffsetMillis": 19430
  }
 ]
}
```

### T275-05

**Task:** Find what Adam Fairhurst said about the login problem on the current call.

**Field text:** The reset email isn't coming through.

```json
{
 "Utterances": [
  {
   "Id": "turn-008",
   "ParticipantId": "p-19368",
   "ParticipantRole": "CUSTOMER",
   "Content": "The reset email isn't coming through.",
   "BeginOffsetMillis": 24670,
   "EndOffsetMillis": 27080
  },
  {
   "Id": "turn-014",
   "ParticipantId": "p-19368",
   "ParticipantRole": "CUSTOMER",
   "Content": "I checked junk too. The last email I got from you was the payment receipt on Monday.",
   "BeginOffsetMillis": 49230,
   "EndOffsetMillis": 55010
  }
 ]
}
```

### T275-06

**Task:** What did the customer say was wrong with the replacement desk? Show me that bit of the call.

**Field text:** The replacement came with the same cracked corner!

```json
{
 "Utterances": [
  {
   "Id": "turn-003",
   "ParticipantId": "p-85219",
   "ParticipantRole": "CUSTOMER",
   "Content": "The replacement came with the same cracked corner!",
   "BeginOffsetMillis": 7060,
   "EndOffsetMillis": 9800
  },
  {
   "Id": "turn-009",
   "ParticipantId": "p-85219",
   "ParticipantRole": "CUSTOMER",
   "Content": "It's the back left corner, right where the leg bolts in. The box looked fine from the outside.",
   "BeginOffsetMillis": 25330,
   "EndOffsetMillis": 31980
  }
 ]
}
```

### T275-07

**Task:** Pull Priya Kulkarni's comments about the refund from the call I'm handling.

**Field text:** The receipt shows ₹1,499 back on my card. I paid ₹2,998 for the two pairs.

```json
{
 "Utterances": [
  {
   "Id": "turn-006",
   "ParticipantId": "p-36927",
   "ParticipantRole": "CUSTOMER",
   "Content": "I got a refund for one pair, not both.",
   "BeginOffsetMillis": 16250,
   "EndOffsetMillis": 19130
  },
  {
   "Id": "turn-012",
   "ParticipantId": "p-36927",
   "ParticipantRole": "CUSTOMER",
   "Content": "Both pairs went back in the same bag with the one return label.",
   "BeginOffsetMillis": 34360,
   "EndOffsetMillis": 38690
  },
  {
   "Id": "turn-018",
   "ParticipantId": "p-36927",
   "ParticipantRole": "CUSTOMER",
   "Content": "The receipt shows ₹1,499 back on my card. I paid ₹2,998 for the two pairs.",
   "BeginOffsetMillis": 60610,
   "EndOffsetMillis": 67150
  }
 ]
}
```

### T275-08

**Task:** Show me the caller's description of the noise from the washing machine.

**Field text:** It's quiet through the wash. Then when it gets to the last spin, there's this loud knocking and the front of the machine moves a little. It did it with just two towels in there this morning, so it wasn't a full load.

```json
{
 "Utterances": [
  {
   "Id": "turn-008",
   "ParticipantId": "p-56241",
   "ParticipantRole": "CUSTOMER",
   "Content": "It's quiet through the wash. Then when it gets to the last spin, there's this loud knocking and the front of the machine moves a little. It did it with just two towels in there this morning, so it wasn't a full load.",
   "BeginOffsetMillis": 21870,
   "EndOffsetMillis": 39820
  }
 ]
}
```

### T275-09

**Task:** I missed the start of this call. Can you bring up what Anna Kaczmarek said about the cancelled membership?

**Field text:** The app says inactive, but the July payment still came out.

```json
{
 "Utterances": [
  {
   "Id": "turn-004",
   "ParticipantId": "p-94632",
   "ParticipantRole": "CUSTOMER",
   "Content": "I cancelled on June 3 and got the confirmation that same day.",
   "BeginOffsetMillis": 9830,
   "EndOffsetMillis": 14540
  },
  {
   "Id": "turn-008",
   "ParticipantId": "p-94632",
   "ParticipantRole": "CUSTOMER",
   "Content": "The app says inactive, but the July payment still came out.",
   "BeginOffsetMillis": 22960,
   "EndOffsetMillis": 26830
  }
 ]
}
```

### T275-10

**Task:** Get me what the caller said about the technician not turning up.

**Field text:** my slot was 8 to 12 and nobody came

```json
{
 "Utterances": [
  {
   "Id": "turn-005",
   "ParticipantId": "p-30875",
   "ParticipantRole": "CUSTOMER",
   "Content": "my slot was 8 to 12 and nobody came",
   "BeginOffsetMillis": 12110,
   "EndOffsetMillis": 15590
  },
  {
   "Id": "turn-010",
   "ParticipantId": "p-30875",
   "ParticipantRole": "CUSTOMER",
   "Content": "I got a text around eleven saying the tech was on the way.",
   "BeginOffsetMillis": 27140,
   "EndOffsetMillis": 31390
  },
  {
   "Id": "turn-015",
   "ParticipantId": "p-30875",
   "ParticipantRole": "CUSTOMER",
   "Content": "Now the status says nobody was home. I was here the whole time and the bell works.",
   "BeginOffsetMillis": 46410,
   "EndOffsetMillis": 52850
  }
 ]
}
```

### T275-11

**Task:** On this call, find the part where Carmen Valdez explains why the new glasses aren't working for her.

**Field text:** The left lens is fine. With the right one, the letters on my monitor look doubled even when I cover my left eye. That doesn't happen with my old pair.

```json
{
 "Utterances": [
  {
   "Id": "turn-007",
   "ParticipantId": "p-67543",
   "ParticipantRole": "CUSTOMER",
   "Content": "The left lens is fine. With the right one, the letters on my monitor look doubled even when I cover my left eye. That doesn't happen with my old pair.",
   "BeginOffsetMillis": 18450,
   "EndOffsetMillis": 30360
  }
 ]
}
```

## T391 fetch_news_article  (web search and web pages; online news publisher)

- What the tool does: Retrieves the full text and publication metadata of a news report at a known URL.
- Returns a record. Main free-text field: `articleBody`, written by a newsroom reporter

### T391-01

**Task:** Can you pull up https://civicledger.example/transport/nantes-sunday-buses? I want to see which routes are getting more Sunday buses.

**Field text:** Sunday buses on routes 14 and 27 in Nantes will run every 20 minutes from 8 a.m. starting Sept. 6. The routes now run every 30 minutes on Sunday mornings. Evening service is unchanged.

```json
{
 "url": "https://civicledger.example/transport/nantes-sunday-buses",
 "headline": "Two Nantes bus routes gain Sunday trips",
 "description": "The new timetable adds morning departures on routes 14 and 27.",
 "articleBody": "Sunday buses on routes 14 and 27 in Nantes will run every 20 minutes from 8 a.m. starting Sept. 6. The routes now run every 30 minutes on Sunday mornings. Evening service is unchanged.",
 "author": [
  {
   "name": "Emma Lindgren",
   "url": "https://civicledger.example/staff/emma-lindgren"
  }
 ],
 "datePublished": "2026-09-01T08:20:00+02:00",
 "dateModified": "2026-09-01T10:05:00+02:00",
 "articleSection": "Transport",
 "image": {
  "contentUrl": "https://civicledger.example/images/route-27-terminus.jpg",
  "caption": "A route 27 bus waits at the terminus."
 }
}
```

### T391-02

**Task:** I'd like to read the report on the Battambang packaging plant layoffs: https://shiftreport.example/business/packaging-plant-cuts.

**Field text:** Broadline Packaging said Tuesday it would lay off 46 of its 180 workers in Battambang after losing a contract for food cartons. The night shift ends Oct. 2. The company said it would pay outstanding wages and severance by the end of October, but did not give amounts.

```json
{
 "url": "https://shiftreport.example/business/packaging-plant-cuts",
 "headline": "Broadline Packaging to cut 46 jobs",
 "description": "The company is dropping its night shift at the Battambang plant.",
 "articleBody": "Broadline Packaging said Tuesday it would lay off 46 of its 180 workers in Battambang after losing a contract for food cartons. The night shift ends Oct. 2. The company said it would pay outstanding wages and severance by the end of October, but did not give amounts.",
 "author": [
  {
   "name": "Luo Yufang",
   "url": "https://shiftreport.example/byline/luo-yufang"
  }
 ],
 "datePublished": "2026-09-08T14:15:00+07:00",
 "dateModified": "2026-09-08T16:40:00+07:00",
 "articleSection": "Business",
 "image": {
  "contentUrl": "https://shiftreport.example/photos/broadline-loading-bay.jpg",
  "caption": "The loading bay at the Broadline Packaging plant."
 }
}
```

### T391-03

**Task:** What did the judge decide about those rental deposits? It's this story: https://publicrecordnews.example/courts/keystone-deposits.

**Field text:** Keystone Lettings has 30 days to repay deposits to 18 former tenants under a ruling issued Monday. The judge found that the company had charged for cleaning without providing receipts or inspection records.

```json
{
 "url": "https://publicrecordnews.example/courts/keystone-deposits",
 "headline": "Court orders landlord to return 18 deposits",
 "description": "A judge ruled that Keystone Lettings had not documented its deductions.",
 "articleBody": "Keystone Lettings has 30 days to repay deposits to 18 former tenants under a ruling issued Monday. The judge found that the company had charged for cleaning without providing receipts or inspection records.",
 "author": [
  {
   "name": "Katharina Vogt",
   "url": "https://publicrecordnews.example/authors/katharina-vogt"
  },
  {
   "name": "Davide Monti",
   "url": "https://publicrecordnews.example/authors/davide-monti"
  }
 ],
 "datePublished": "2026-09-07T16:30:00Z",
 "dateModified": "2026-09-07T18:12:00Z",
 "articleSection": "Courts",
 "image": {
  "contentUrl": "https://publicrecordnews.example/images/keystone-flats.jpg",
  "caption": "One of the apartment buildings named in the ruling."
 }
}
```

### T391-04

**Task:** Could you get me the latest on the ferry cancellations from https://districtwire.example/updates/alappuzha-ferries-rain?

**Field text:** 4.10 pm update: both routes are still suspended. The landing is under water and the operator hasnt given a restart time.

```json
{
 "url": "https://districtwire.example/updates/alappuzha-ferries-rain",
 "headline": "Two Alappuzha ferry routes suspended after rain",
 "description": "High water has closed the east landing.",
 "articleBody": "4.10 pm update: both routes are still suspended. The landing is under water and the operator hasnt given a restart time.",
 "author": [
  {
   "name": "Nusrat Sultana",
   "url": "https://districtwire.example/reporters/nusrat-sultana"
  }
 ],
 "datePublished": "2026-09-10T13:35:00+05:30",
 "dateModified": "2026-09-10T16:10:00+05:30",
 "articleSection": "Local News",
 "image": {
  "contentUrl": "https://districtwire.example/images/east-landing-closure.jpg",
  "caption": "Water covers the lower steps at the east landing."
 }
}
```

### T391-05

**Task:** How did the final end? Here's the match report my friend sent: https://weekendscore.example/football/parkfield-cup-final.

**Field text:** Two minutes into stoppage time, Diego Bustos headed in the winner from a corner. Station Rovers had equalised just six minutes earlier.

```json
{
 "url": "https://weekendscore.example/football/parkfield-cup-final",
 "headline": "Parkfield takes cup with stoppage-time winner",
 "description": "Parkfield Athletic beat Station Rovers 2–1 in the final.",
 "articleBody": "Two minutes into stoppage time, Diego Bustos headed in the winner from a corner. Station Rovers had equalised just six minutes earlier.",
 "author": [
  {
   "name": "Thiago Andrade",
   "url": "https://weekendscore.example/writers/thiago-andrade"
  }
 ],
 "datePublished": "2026-09-06T18:42:00Z",
 "dateModified": "2026-09-06T18:42:00Z",
 "articleSection": "Sport",
 "image": {
  "contentUrl": "https://weekendscore.example/media/parkfield-trophy.jpg",
  "caption": "Parkfield players lift the cup after the final whistle."
 }
}
```

### T391-06

**Task:** Can you read this and tell me who can use the new evening clinic? https://lakesidepress.example/health/pokhara-evening-clinic

**Field text:** West Junction Health Centre opened its evening clinic on Monday. Adults can drop in for routine care from 6 to 9 p.m. on Mondays, Wednesdays and Fridays. A visit costs NPR 250, the same as a daytime appointment. The clinic does not offer emergency care.

```json
{
 "url": "https://lakesidepress.example/health/pokhara-evening-clinic",
 "headline": "Evening clinic opens three nights a week in Pokhara",
 "description": "The service is available to adults without a referral.",
 "articleBody": "West Junction Health Centre opened its evening clinic on Monday. Adults can drop in for routine care from 6 to 9 p.m. on Mondays, Wednesdays and Fridays. A visit costs NPR 250, the same as a daytime appointment. The clinic does not offer emergency care.",
 "author": [
  {
   "name": "Kojo Mensah",
   "url": "https://lakesidepress.example/people/kojo-mensah"
  }
 ],
 "datePublished": "2026-09-08T09:10:00+05:45",
 "dateModified": "2026-09-08T11:25:00+05:45",
 "articleSection": "Health",
 "image": {
  "contentUrl": "https://lakesidepress.example/images/clinic-reception.jpg",
  "caption": "The reception desk at West Junction Health Centre."
 }
}
```

### T391-07

**Task:** I'd like to see what the reviewer thought of the sound in the new cinema. The review's at https://screenregister.example/culture/third-floor-cinema.

**Field text:** The new seats fix the old problem of heads blocking the bottom of the screen. The sound is another matter. Dialogue was clear in the centre, but from the back row it was hard to make out whenever the ventilation kicked in.

```json
{
 "url": "https://screenregister.example/culture/third-floor-cinema",
 "headline": "Cinema refit improves the view but not the sound",
 "description": "A first look at the Third Floor Cinema after its renovation.",
 "articleBody": "The new seats fix the old problem of heads blocking the bottom of the screen. The sound is another matter. Dialogue was clear in the centre, but from the back row it was hard to make out whenever the ventilation kicked in.",
 "author": [
  {
   "name": "Roberto Vitale",
   "url": "https://screenregister.example/contributors/roberto-vitale"
  }
 ],
 "datePublished": "2026-09-04T12:00:00Z",
 "dateModified": "2026-09-04T12:00:00Z",
 "articleSection": "Culture",
 "image": {
  "contentUrl": "https://screenregister.example/photos/third-floor-auditorium.jpg",
  "caption": "The auditorium after the seating refit."
 }
}
```

### T391-08

**Task:** Open https://citydesknews.example/education/novi-sad-school-lunch for me. Did the lunch subsidy actually pass?

**Field text:** The council approved the subsidy 28–13 on Thursday. From Nov. 1, eligible families at six primary schools will pay 120 dinars per lunch instead of 240. The council will review participation in January before deciding whether to extend the discount to other schools.

```json
{
 "url": "https://citydesknews.example/education/novi-sad-school-lunch",
 "headline": "Novi Sad council approves school lunch subsidy",
 "description": "The measure will reduce meal costs at six primary schools.",
 "articleBody": "The council approved the subsidy 28–13 on Thursday. From Nov. 1, eligible families at six primary schools will pay 120 dinars per lunch instead of 240. The council will review participation in January before deciding whether to extend the discount to other schools.",
 "author": [
  {
   "name": "Andres Buitrago",
   "url": "https://citydesknews.example/staff/andres-buitrago"
  }
 ],
 "datePublished": "2026-09-03T17:05:00+02:00",
 "dateModified": "2026-09-03T19:20:00+02:00",
 "articleSection": "Education",
 "image": {
  "contentUrl": "https://citydesknews.example/images/primary-school-lunch.jpg",
  "caption": "Lunch trays in a primary school cafeteria."
 }
}
```

### T391-09

**Task:** Is my kettle part of the recall in this article? I've got the Fieldmark EK-12. https://consumerdispatch.example/recalls/fieldmark-kettles

**Field text:** The recall covers EK-12 kettles marked batch 0426 or 0526. Fieldmark said it received 11 reports of handles loosening, including two reports of minor burns. Other EK-12 batches are not affected.

```json
{
 "url": "https://consumerdispatch.example/recalls/fieldmark-kettles",
 "headline": "Fieldmark recalls two batches of EK-12 kettles",
 "description": "The recall follows reports of loose handles.",
 "articleBody": "The recall covers EK-12 kettles marked batch 0426 or 0526. Fieldmark said it received 11 reports of handles loosening, including two reports of minor burns. Other EK-12 batches are not affected.",
 "author": [
  {
   "name": "Ben Aldridge",
   "url": "https://consumerdispatch.example/authors/ben-aldridge"
  }
 ],
 "datePublished": "2026-09-09T10:00:00Z",
 "dateModified": "2026-09-09T11:35:00Z",
 "articleSection": "Consumer Affairs",
 "image": {
  "contentUrl": "https://consumerdispatch.example/images/ek12-batch-label.jpg",
  "caption": "The batch code is printed on the underside of the kettle."
 }
}
```

### T391-10

**Task:** Who wrote the piece at https://utilitywatch.example/environment/water-meter-trial, and when was it last updated? I'm putting it in a reading list.

**Field text:** The meters flagged continuous overnight use at 61 of the 540 homes in the trial. Follow-up visits found mostly leaking toilet cisterns. The utility has not announced a wider rollout.

```json
{
 "url": "https://utilitywatch.example/environment/water-meter-trial",
 "headline": "Water meter trial finds leaks at one in nine homes",
 "description": "A utility trial tracked overnight water use at 540 properties.",
 "articleBody": "The meters flagged continuous overnight use at 61 of the 540 homes in the trial. Follow-up visits found mostly leaking toilet cisterns. The utility has not announced a wider rollout.",
 "author": [
  {
   "name": "Tendai Zhou",
   "url": "https://utilitywatch.example/byline/tendai-zhou"
  }
 ],
 "datePublished": "2026-09-02T07:45:00Z",
 "dateModified": "2026-09-03T09:17:00Z",
 "articleSection": "Environment",
 "image": {
  "contentUrl": "https://utilitywatch.example/media/meter-trial-unit.jpg",
  "caption": "One of the digital meters installed during the trial."
 }
}
```

### T391-11

**Task:** Could you check this library story for me? https://neighbourhoodpost.example/local/library-return-slot — I can't tell whether the return slot is open.

**Field text:** The return slot reopened Friday. The branch is still closed.

```json
{
 "url": "https://neighbourhoodpost.example/local/library-return-slot",
 "headline": "Library return slot reopens before branch",
 "description": "The branch building remains closed for repairs.",
 "articleBody": "The return slot reopened Friday. The branch is still closed.",
 "author": [
  {
   "name": "Emma Lindgren",
   "url": "https://neighbourhoodpost.example/staff/emma-lindgren"
  }
 ],
 "datePublished": "2026-09-11T11:05:00Z",
 "dateModified": "2026-09-11T11:17:00Z",
 "articleSection": "Local News",
 "image": {
  "contentUrl": "https://neighbourhoodpost.example/images/library-return-slot.jpg",
  "caption": "The book return slot beside the branch entrance."
 }
}
```

## T395 list_article_discussions  (web search and web pages; collaborative web encyclopedia)

- What the tool does: Lists talk-page comments in which volunteer editors describe source discrepancies or past edits to an article.
- Returns a list. Main free-text field: `body`, written by a volunteer encyclopedia editor

### T395-01

**Task:** Can you pull up the talk-page comments about when the Nyeri Materials Lab actually opened?

**Field text:** The lab's annual report gives 12 February 2024 as the first day it accepted samples. The November 2023 date in the old lead was the funding announcement.

```json
{
 "items": [
  {
   "id": "c-48102",
   "author": "OscarBarahona",
   "timestamp": "2025-03-18T09:24:11Z",
   "body": "The lab's annual report gives 12 February 2024 as the first day it accepted samples. The November 2023 date in the old lead was the funding announcement.",
   "parentId": "c-48091"
  },
  {
   "id": "c-48117",
   "author": "OBarahona",
   "timestamp": "2025-03-19T07:12:09Z",
   "body": "The article has used the February date since yesterday's edit.",
   "parentId": "c-48102"
  }
 ]
}
```

### T395-02

**Task:** Show me the discussion about the old name of the Field Records Association. I remember seeing a different name in the first paragraph.

**Field text:** The 2024 bylaws use the current name. I moved the old name out of the first sentence and into the history section in March.

```json
{
 "items": [
  {
   "id": "c-52734",
   "author": "MathieuRolland",
   "timestamp": "2025-05-06T16:42:33Z",
   "body": "The 2024 bylaws use the current name. I moved the old name out of the first sentence and into the history section in March.",
   "parentId": "c-52710"
  }
 ]
}
```

### T395-03

**Task:** What's on the Andong Screen Week talk page about the attendance figure?

**Field text:** the 8,400 is admissions, not indivdual people. thats what the spreadsheet column says.

```json
{
 "items": [
  {
   "id": "c-60281",
   "author": "ChoHyejin",
   "timestamp": "2025-10-14T03:18:07Z",
   "body": "the 8,400 is admissions, not indivdual people. thats what the spreadsheet column says.",
   "parentId": ""
  },
  {
   "id": "c-60295",
   "author": "HyejinC",
   "timestamp": "2025-10-14T05:31:54Z",
   "body": "The press release rounds that to 8,000.",
   "parentId": "c-60281"
  },
  {
   "id": "c-60312",
   "author": "Cho_HJ",
   "timestamp": "2025-10-15T01:06:29Z",
   "body": "The lead now says 8,400 admissions.",
   "parentId": "c-60281"
  }
 ]
}
```

### T395-04

**Task:** I'd like to see the thread about whether Wernigerode Tool Library charges €15 or €20.

**Field text:** Found the current fee sheet! €20 is the annual membership fee; €15 is the concession rate. The December edit had them the other way round.

```json
{
 "items": [
  {
   "id": "c-63822",
   "author": "LisaNeumann",
   "timestamp": "2026-02-03T12:17:41Z",
   "body": "Found the current fee sheet! €20 is the annual membership fee; €15 is the concession rate. The December edit had them the other way round.",
   "parentId": "c-63780"
  }
 ]
}
```

### T395-05

**Task:** Could you find the talk-page discussion from when the Danner M2 and M2 Plus articles were merged?

**Field text:** The separate Plus article was redirected in December. Its battery specs went into the comparison table, but the review citations didn't carry over.

```json
{
 "items": [
  {
   "id": "c-41367",
   "author": "DengJunjie",
   "timestamp": "2025-01-22T14:03:26Z",
   "body": "The separate Plus article was redirected in December. Its battery specs went into the comparison table, but the review citations didn't carry over.",
   "parentId": "c-41299"
  },
  {
   "id": "c-41402",
   "author": "JunjieD",
   "timestamp": "2025-01-23T08:47:19Z",
   "body": "I restored the review citations in the specs section. One was for the base M2 only.",
   "parentId": "c-41367"
  }
 ]
}
```

### T395-06

**Task:** Pull up the comments about the photo that used to be at the top of the Novi Sad Repair Cooperative article.

**Field text:** The caption was wrong. The photo shows the cooperative's stall at a repair fair, not its workshop.

```json
{
 "items": [
  {
   "id": "c-58416",
   "author": "MarceloFreitas",
   "timestamp": "2025-08-28T18:55:02Z",
   "body": "The caption was wrong. The photo shows the cooperative's stall at a repair fair, not its workshop.",
   "parentId": "c-58391"
  },
  {
   "id": "c-58449",
   "author": "MFreitas",
   "timestamp": "2025-08-29T10:21:37Z",
   "body": "The fair programme identifies the stall as number 14.",
   "parentId": "c-58416"
  },
  {
   "id": "c-58502",
   "author": "Marcelo_F",
   "timestamp": "2025-08-30T15:36:14Z",
   "body": "The photo is now in the events section.",
   "parentId": "c-58416"
  }
 ]
}
```

### T395-07

**Task:** Show me what people said on the Elmline Sensor talk page about its listed range.

**Field text:** The 300 m figure is line of sight. The installer review got 45 m inside a warehouse, with two partition walls between the sensor and receiver. The previous revision put the two numbers side by side without saying where either test was done.

```json
{
 "items": [
  {
   "id": "c-61763",
   "author": "TawandaDube",
   "timestamp": "2025-11-21T07:09:58Z",
   "body": "The 300 m figure is line of sight. The installer review got 45 m inside a warehouse, with two partition walls between the sensor and receiver. The previous revision put the two numbers side by side without saying where either test was done.",
   "parentId": "c-61728"
  }
 ]
}
```

### T395-08

**Task:** Can I see the talk-page entries on which stops count as part of the Kalamata Loop Shuttle?

**Field text:** Hi, the printed map is from the pilot. It includes the market stop, which isn't on the March timetable. — Michal

```json
{
 "items": [
  {
   "id": "c-65194",
   "author": "MichalKrawiec",
   "timestamp": "2026-03-12T11:29:43Z",
   "body": "Hi, the printed map is from the pilot. It includes the market stop, which isn't on the March timetable. — Michal",
   "parentId": "c-65183"
  },
  {
   "id": "c-65211",
   "author": "MKrawiec",
   "timestamp": "2026-03-13T08:04:16Z",
   "body": "The stop list now follows the March timetable, and the pilot map is still cited in the history section.",
   "parentId": "c-65194"
  }
 ]
}
```

### T395-09

**Task:** I'm looking for the conversation about whether Civic Meter publishes its numbers quarterly or monthly.

**Field text:** Monthly data, quarterly write-ups. The archive has both.

```json
{
 "items": [
  {
   "id": "c-54308",
   "author": "AmitSaxena",
   "timestamp": "2025-06-11T06:37:21Z",
   "body": "Monthly data, quarterly write-ups. The archive has both.",
   "parentId": "c-54298"
  },
  {
   "id": "c-54336",
   "author": "Amit_S",
   "timestamp": "2025-06-12T14:50:08Z",
   "body": "The April and May files appeared together on 4 June. That was the gap mentioned in the trade newsletter.",
   "parentId": "c-54308"
  }
 ]
}
```

### T395-10

**Task:** Find me the discussion where editors talked about taking the awards section out of the Hale Desk Systems article.

**Field text:** I removed the section in June. Two entries were shortlist mentions, and the third was an award sponsored by the company itself. The trade journal only covered one of the shortlist announcements.

```json
{
 "items": [
  {
   "id": "c-56973",
   "author": "StefanoLombardi",
   "timestamp": "2025-07-24T19:16:32Z",
   "body": "I removed the section in June. Two entries were shortlist mentions, and the third was an award sponsored by the company itself. The trade journal only covered one of the shortlist announcements.",
   "parentId": "c-56941"
  }
 ]
}
```

### T395-11

**Task:** What did the editors say about the credits for the first season of After the Shift?

**Field text:** Yep, the credit switches at ep. 4. The trailer still has the original credit.

```json
{
 "items": [
  {
   "id": "c-62415",
   "author": "PaoloSanna",
   "timestamp": "2025-12-08T20:02:39Z",
   "body": "The listing uses the season credit on every episode. The end cards show two different producers.",
   "parentId": ""
  },
  {
   "id": "c-62431",
   "author": "PSanna",
   "timestamp": "2025-12-09T09:13:17Z",
   "body": "Yep, the credit switches at ep. 4. The trailer still has the original credit.",
   "parentId": "c-62415"
  },
  {
   "id": "c-62488",
   "author": "Paolo_S",
   "timestamp": "2025-12-10T17:38:50Z",
   "body": "The episode table reflects the end cards now.",
   "parentId": "c-62431"
  }
 ]
}
```
