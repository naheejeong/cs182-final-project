# Skeletons returned by ChatGPT

## T021 read_received_email  (email and messaging; webmail)

- What the tool does: Fetches a received email in which another person shares news, recounts an experience, or gives an opinion.
- Returns a record. Main free-text field: `body.content`, written by another person who sent the email

### T021-01

**Task:** Pull up Pavel’s email about the elevator coming back on.

**Field text:** The elevator is working again.

```json
{
 "id": "msg_72cb8410",
 "conversationId": "conv_d54c192a",
 "internetMessageId": "<20260414.083744.1812@post.example>",
 "subject": "Elevator update",
 "from": {
  "name": "Pavel Matsumoto",
  "address": "pavel.matsumoto@post.example"
 },
 "sender": {
  "name": "Pavel Matsumoto",
  "address": "pavel.matsumoto@post.example"
 },
 "toRecipients": [
  {
   "name": "Kenta Patel",
   "address": "kenta.patel@inbox.example"
  }
 ],
 "receivedDateTime": "2026-04-14T08:37:45Z",
 "hasAttachments": false,
 "body": {
  "contentType": "text",
  "content": "The elevator is working again."
 }
}
```

### T021-02

**Task:** Can you find Kenta’s email about the bus detour in Al Ain? It came in after work.

**Field text:** bus skipped the clinic stop again. got off one stop late and walked back, only took about 7 mins but it was alredy 6 by then

```json
{
 "id": "msg_1b960fa4",
 "conversationId": "conv_03b7a629",
 "internetMessageId": "<20260421.150612.4028@inbox.example>",
 "subject": "Bus detour this afternoon",
 "from": {
  "name": "Kenta Patel",
  "address": "kenta.patel@inbox.example"
 },
 "sender": {
  "name": "Kenta Patel",
  "address": "kenta.patel@inbox.example"
 },
 "toRecipients": [
  {
   "name": "Neha Harris",
   "address": "neha.harris@deskmail.example"
  }
 ],
 "receivedDateTime": "2026-04-21T15:06:14Z",
 "hasAttachments": false,
 "body": {
  "contentType": "text",
  "content": "bus skipped the clinic stop again. got off one stop late and walked back, only took about 7 mins but it was alredy 6 by then"
 }
}
```

### T021-03

**Task:** I’m looking for Neha’s email about getting her phone screen fixed in Amsterdam.

**Field text:** Hi Klaus,

The screen replacement came to €89, including the little plastic protector. They said two hours but it was done in 45 minutes. The fingerprint reader still works, which was the main thing I was worried about. I've attached the receipt.

Neha

```json
{
 "id": "msg_6ec407ab",
 "conversationId": "conv_999f0b35",
 "internetMessageId": "<20260506.171831.7741@deskmail.example>",
 "subject": "New phone screen",
 "from": {
  "name": "Neha Harris",
  "address": "neha.harris@deskmail.example"
 },
 "sender": {
  "name": "Neha Harris",
  "address": "neha.harris@deskmail.example"
 },
 "toRecipients": [
  {
   "name": "Klaus Zhao",
   "address": "klaus.zhao@post.example"
  }
 ],
 "receivedDateTime": "2026-05-06T17:18:32Z",
 "hasAttachments": true,
 "body": {
  "contentType": "text",
  "content": "Hi Klaus,\n\nThe screen replacement came to €89, including the little plastic protector. They said two hours but it was done in 45 minutes. The fingerprint reader still works, which was the main thing I was worried about. I've attached the receipt.\n\nNeha"
 }
}
```

### T021-04

**Task:** Find that note from Klaus about the new desks. I think he sent it on a Monday.

**Field text:** The new desks are fine. The power sockets are a bit awkward to reach.

```json
{
 "id": "msg_e4ac00d1",
 "conversationId": "conv_77e141c6",
 "internetMessageId": "<20260511.095004.7614@haldenoffice.example>",
 "subject": "First morning at the new desks",
 "from": {
  "name": "Klaus Zhao",
  "address": "klaus.zhao@haldenoffice.example"
 },
 "sender": {
  "name": "Floor Admin",
  "address": "flooradmin@haldenoffice.example"
 },
 "toRecipients": [
  {
   "name": "Ji-yeon Hu",
   "address": "ji-yeon.hu@haldenoffice.example"
  }
 ],
 "receivedDateTime": "2026-05-11T09:50:06Z",
 "hasAttachments": false,
 "body": {
  "contentType": "text",
  "content": "The new desks are fine. The power sockets are a bit awkward to reach."
 }
}
```

### T021-05

**Task:** Could you bring up Ji-yeon’s email about the school lunch trial?

**Field text:** The lunch trial started yesterday. The rice went down well, but most of the carrots came home in the lunchbox. Apparently the yogurt was the best part!

```json
{
 "id": "msg_054d32ee",
 "conversationId": "conv_c72dd3f5",
 "internetMessageId": "<20260519.141709.6803@post.example>",
 "subject": "First week of school lunches",
 "from": {
  "name": "Ji-yeon Hu",
  "address": "ji-yeon.hu@post.example"
 },
 "sender": {
  "name": "Ji-yeon Hu",
  "address": "ji-yeon.hu@post.example"
 },
 "toRecipients": [
  {
   "name": "Anita Asante",
   "address": "anita.asante@inbox.example"
  },
  {
   "name": "Olga Okafor",
   "address": "olga.okafor@deskmail.example"
  }
 ],
 "receivedDateTime": "2026-05-19T14:17:10Z",
 "hasAttachments": false,
 "body": {
  "contentType": "text",
  "content": "The lunch trial started yesterday. The rice went down well, but most of the carrots came home in the lunchbox. Apparently the yogurt was the best part!"
 }
}
```

### T021-06

**Task:** Show me Anita’s email with the photo of the package at her apartment in Maun.

**Field text:** it was behind the meter box the whole time 😂 photo attached. cardboard got a bit wet but everything inside is fine

```json
{
 "id": "msg_cbb26f38",
 "conversationId": "conv_a113b0e7",
 "internetMessageId": "<20260529.105211.9370@inbox.example>",
 "subject": "Where the package ended up",
 "from": {
  "name": "Anita Asante",
  "address": "anita.asante@inbox.example"
 },
 "sender": {
  "name": "Anita Asante",
  "address": "anita.asante@inbox.example"
 },
 "toRecipients": [
  {
   "name": "Olga Okafor",
   "address": "olga.okafor@deskmail.example"
  }
 ],
 "receivedDateTime": "2026-05-29T10:52:13Z",
 "hasAttachments": true,
 "body": {
  "contentType": "text",
  "content": "it was behind the meter box the whole time 😂 photo attached. cardboard got a bit wet but everything inside is fine"
 }
}
```

### T021-07

**Task:** What was that email Olga sent about her Saturday clinic appointment in Amman? Open it for me.

**Field text:** My slot was at 10:20 and I got called in at 10:35. The queue at reception looked worse than it was because half the people standing there were waiting for the pharmacy. I was back outside before 11.

```json
{
 "id": "msg_ff73008a",
 "conversationId": "conv_9f1ab52c",
 "internetMessageId": "<20260606.093836.0173@deskmail.example>",
 "subject": "Saturday at the clinic",
 "from": {
  "name": "Olga Okafor",
  "address": "olga.okafor@deskmail.example"
 },
 "sender": {
  "name": "Olga Okafor",
  "address": "olga.okafor@deskmail.example"
 },
 "toRecipients": [
  {
   "name": "Tapiwa Ferrari",
   "address": "tapiwa.ferrari@post.example"
  }
 ],
 "receivedDateTime": "2026-06-06T09:38:37Z",
 "hasAttachments": false,
 "body": {
  "contentType": "text",
  "content": "My slot was at 10:20 and I got called in at 10:35. The queue at reception looked worse than it was because half the people standing there were waiting for the pharmacy. I was back outside before 11."
 }
}
```

### T021-08

**Task:** Dig up Tapiwa’s email on the shop’s card reader. It was around closing time.

**Field text:** Card reader came back at 5:40. Cash only for maybe 20 mins, no issues after that.

```json
{
 "id": "msg_5d4e9aa7",
 "conversationId": "conv_f07dd341",
 "internetMessageId": "<20260612.175425.0469@ridgecounter.example>",
 "subject": "Card reader at closing",
 "from": {
  "name": "Tapiwa Ferrari",
  "address": "tapiwa.ferrari@ridgecounter.example"
 },
 "sender": {
  "name": "Tapiwa Ferrari",
  "address": "tapiwa.ferrari@ridgecounter.example"
 },
 "toRecipients": [
  {
   "name": "Emre Farah",
   "address": "emre.farah@ridgecounter.example"
  }
 ],
 "receivedDateTime": "2026-06-12T17:54:26Z",
 "hasAttachments": false,
 "body": {
  "contentType": "text",
  "content": "Card reader came back at 5:40. Cash only for maybe 20 mins, no issues after that."
 }
}
```

### T021-09

**Task:** I need the email from Emre about the parking garage price going up in Segovia.

**Field text:** There was a notice by the garage exit this morning. The monthly rate goes from €62 to €68 on 1 July. The half-hour rate is staying the same.

```json
{
 "id": "msg_d7b484ce",
 "conversationId": "conv_4cb712ab",
 "internetMessageId": "<20260624.071148.5722@post.example>",
 "subject": "July garage prices",
 "from": {
  "name": "Emre Farah",
  "address": "emre.farah@post.example"
 },
 "sender": {
  "name": "Emre Farah",
  "address": "emre.farah@post.example"
 },
 "toRecipients": [
  {
   "name": "Irina Roux",
   "address": "irina.roux@inbox.example"
  }
 ],
 "receivedDateTime": "2026-06-24T07:11:49Z",
 "hasAttachments": false,
 "body": {
  "contentType": "text",
  "content": "There was a notice by the garage exit this morning. The monthly rate goes from €62 to €68 on 1 July. The half-hour rate is staying the same."
 }
}
```

### T021-10

**Task:** Open Irina’s message about the new meeting room speaker.

**Field text:** We used the new speaker on the budget call this morning. People at the far end could finally be heard without leaning across the table. It did cut out once when my laptop went to sleep, but it reconnected on its own.

```json
{
 "id": "msg_37e6cd02",
 "conversationId": "conv_ee20a137",
 "internetMessageId": "<20260702.130522.2210@haldenoffice.example>",
 "subject": "New speaker in room 3B",
 "from": {
  "name": "Irina Roux",
  "address": "irina.roux@haldenoffice.example"
 },
 "sender": {
  "name": "Irina Roux",
  "address": "irina.roux@haldenoffice.example"
 },
 "toRecipients": [
  {
   "name": "Juanjuan Limjoco",
   "address": "juanjuan.limjoco@haldenoffice.example"
  }
 ],
 "receivedDateTime": "2026-07-02T13:05:24Z",
 "hasAttachments": false,
 "body": {
  "contentType": "text",
  "content": "We used the new speaker on the budget call this morning. People at the far end could finally be heard without leaning across the table. It did cut out once when my laptop went to sleep, but it reconnected on its own."
 }
}
```

### T021-11

**Task:** Can you find Juanjuan’s email about the washing machine repair? I’m pretty sure it arrived on Friday.

**Field text:** Turned out to be a coin in the pump. It finished a full cycle this afternoon.

```json
{
 "id": "msg_95f233bf",
 "conversationId": "conv_b5ad27f0",
 "internetMessageId": "<20260710.163309.5985@deskmail.example>",
 "subject": "Washer fixed",
 "from": {
  "name": "Juanjuan Limjoco",
  "address": "juanjuan.limjoco@deskmail.example"
 },
 "sender": {
  "name": "Juanjuan Limjoco",
  "address": "juanjuan.limjoco@deskmail.example"
 },
 "toRecipients": [
  {
   "name": "Mahmoud Onyango",
   "address": "mahmoud.onyango@post.example"
  }
 ],
 "receivedDateTime": "2026-07-10T16:33:12Z",
 "hasAttachments": false,
 "body": {
  "contentType": "text",
  "content": "Turned out to be a coin in the pump. It finished a full cycle this afternoon."
 }
}
```

## T022 lookup_correspondent_bio  (email and messaging; webmail)

- What the tool does: Looks up the self-written biography a correspondent has made visible through their account profile.
- Returns a record. Main free-text field: `biographies.value`, written by the correspondent described in the profile

### T022-01

**Task:** What's in Priya Ochieng's bio? She's the one who emailed about the new pickup hours.

**Field text:** I handle local deliveries and pickups at Rellin Office Supply in Bologna.

```json
{
 "resourceName": "people/c18402963",
 "names": [
  {
   "displayName": "Priya Ochieng",
   "givenName": "Priya",
   "familyName": "Ochieng"
  }
 ],
 "photos": [
  {
   "url": "https://profiles.example.net/photos/c18402963/2.jpg",
   "metadata": {
    "source": {
     "type": "PROFILE",
     "id": "18402963"
    }
   }
  }
 ],
 "biographies": [
  {
   "contentType": "TEXT_PLAIN",
   "value": "I handle local deliveries and pickups at Rellin Office Supply in Bologna."
  }
 ]
}
```

### T022-02

**Task:** Can you pull up Magdalena Khalil's profile bio from our parent-teacher meeting thread?

**Field text:** I teach maths to years 7 and 8 in Toruń. This year I'm also running the Wednesday homework club. I've taught at the same school since 2019, though this is my first year working with year 7.

```json
{
 "resourceName": "people/c73150628",
 "names": [
  {
   "displayName": "Magdalena Khalil",
   "givenName": "Magdalena",
   "familyName": "Khalil"
  }
 ],
 "photos": [
  {
   "url": "https://profiles.example.net/photos/c73150628/4.jpg",
   "metadata": {
    "source": {
     "type": "PROFILE",
     "id": "73150628"
    }
   }
  }
 ],
 "biographies": [
  {
   "contentType": "TEXT_PLAIN",
   "value": "I teach maths to years 7 and 8 in Toruń. This year I'm also running the Wednesday homework club. I've taught at the same school since 2019, though this is my first year working with year 7."
  }
 ]
}
```

### T022-03

**Task:** Look up what José Yoshida put in his profile. I have an email from him about a deposit.

**Field text:** accounts at Belven Property Services. mostly rent statments and deposits, mon–fri

```json
{
 "resourceName": "people/c46281375",
 "names": [
  {
   "displayName": "José Yoshida",
   "givenName": "José",
   "familyName": "Yoshida"
  }
 ],
 "photos": [
  {
   "url": "https://profiles.example.net/photos/c46281375/1.jpg",
   "metadata": {
    "source": {
     "type": "PROFILE",
     "id": "46281375"
    }
   }
  }
 ],
 "biographies": [
  {
   "contentType": "TEXT_PLAIN",
   "value": "accounts at Belven Property Services. mostly rent statments and deposits, mon–fri"
  }
 ]
}
```

### T022-04

**Task:** I'd like to read Ana Hossain's bio before our call. Her email is the one with the clinic rota attached.

**Field text:** Clinic receptionist in Dhaka. I book follow-ups and keep the front desk rota up to date. Usually on the 8–4 shift.

```json
{
 "resourceName": "people/c90524716",
 "names": [
  {
   "displayName": "Ana Hossain",
   "givenName": "Ana",
   "familyName": "Hossain"
  }
 ],
 "photos": [
  {
   "url": "https://profiles.example.net/photos/c90524716/3.jpg",
   "metadata": {
    "source": {
     "type": "PROFILE",
     "id": "90524716"
    }
   }
  }
 ],
 "biographies": [
  {
   "contentType": "TEXT_PLAIN",
   "value": "Clinic receptionist in Dhaka. I book follow-ups and keep the front desk rota up to date. Usually on the 8–4 shift."
  }
 ]
}
```

### T022-05

**Task:** Does Sunita Song have anything in her bio? She's the person who emailed me the repair quote.

**Field text:** I repair phones and tablets at Tervan Device Repair in Røros. Most days it's cracked screens, tired batteries and charging ports full of lint. I still use the first phone I fixed for myself.

```json
{
 "resourceName": "people/c31768402",
 "names": [
  {
   "displayName": "Sunita Song",
   "givenName": "Sunita",
   "familyName": "Song"
  }
 ],
 "photos": [
  {
   "url": "https://profiles.example.net/photos/c31768402/5.jpg",
   "metadata": {
    "source": {
     "type": "PROFILE",
     "id": "31768402"
    }
   }
  }
 ],
 "biographies": [
  {
   "contentType": "TEXT_PLAIN",
   "value": "I repair phones and tablets at Tervan Device Repair in Røros. Most days it's cracked screens, tired batteries and charging ports full of lint. I still use the first phone I fixed for myself."
  }
 ]
}
```

### T022-06

**Task:** Show me Klaus Fedorov's bio from the email about the front door lock.

**Field text:** Building maintenance. I cover two apartment blocks in Toruń.

```json
{
 "resourceName": "people/c54819237",
 "names": [
  {
   "displayName": "Klaus Fedorov",
   "givenName": "Klaus",
   "familyName": "Fedorov"
  }
 ],
 "photos": [
  {
   "url": "https://profiles.example.net/photos/c54819237/2.jpg",
   "metadata": {
    "source": {
     "type": "PROFILE",
     "id": "54819237"
    }
   }
  }
 ],
 "biographies": [
  {
   "contentType": "TEXT_PLAIN",
   "value": "Building maintenance. I cover two apartment blocks in Toruń."
  }
 ]
}
```

### T022-07

**Task:** What does Sunil Williams say about himself in his profile? We traded emails about the bike repair table.

**Field text:** Payroll by day, bike repairs on Saturdays. I started fixing bikes at our apartment block because mine kept getting flats. Three years later I still get flats, but at least I'm quick at patching them now.

```json
{
 "resourceName": "people/c68341059",
 "names": [
  {
   "displayName": "Sunil Williams",
   "givenName": "Sunil",
   "familyName": "Williams"
  }
 ],
 "photos": [
  {
   "url": "https://profiles.example.net/photos/c68341059/7.jpg",
   "metadata": {
    "source": {
     "type": "PROFILE",
     "id": "68341059"
    }
   }
  }
 ],
 "biographies": [
  {
   "contentType": "TEXT_PLAIN",
   "value": "Payroll by day, bike repairs on Saturdays. I started fixing bikes at our apartment block because mine kept getting flats. Three years later I still get flats, but at least I'm quick at patching them now."
  }
 ]
}
```

### T022-08

**Task:** Can I see the bio on Niran Mahmoud's mail profile? His last message had the revised loading times.

**Field text:** Planning des tournées chez Sorevan Livraison à Abidjan. Je travaille surtout avec les chauffeurs du matin.

```json
{
 "resourceName": "people/c27693584",
 "names": [
  {
   "displayName": "Niran Mahmoud",
   "givenName": "Niran",
   "familyName": "Mahmoud"
  }
 ],
 "photos": [
  {
   "url": "https://profiles.example.net/photos/c27693584/3.jpg",
   "metadata": {
    "source": {
     "type": "PROFILE",
     "id": "27693584"
    }
   }
  }
 ],
 "biographies": [
  {
   "contentType": "TEXT_PLAIN",
   "value": "Planning des tournées chez Sorevan Livraison à Abidjan. Je travaille surtout avec les chauffeurs du matin."
  }
 ]
}
```

### T022-09

**Task:** Could you find Sana Yılmaz's bio? She sent the update about the swap shelf in our lobby.

**Field text:** moved to Bologna in 2023. i work in billing and help with the swap shelf downstairs. mostly books lately 🙂

```json
{
 "resourceName": "people/c81936047",
 "names": [
  {
   "displayName": "Sana Yılmaz",
   "givenName": "Sana",
   "familyName": "Yılmaz"
  }
 ],
 "photos": [
  {
   "url": "https://profiles.example.net/photos/c81936047/6.jpg",
   "metadata": {
    "source": {
     "type": "PROFILE",
     "id": "81936047"
    }
   }
  }
 ],
 "biographies": [
  {
   "contentType": "TEXT_PLAIN",
   "value": "moved to Bologna in 2023. i work in billing and help with the swap shelf downstairs. mostly books lately 🙂"
  }
 ]
}
```

### T022-10

**Task:** I'm replying to Bola Souza about Saturday's market. What's in Bola's bio?

**Field text:** I do clothing alterations in Bologna and take a stall at the Saturday market twice a month. Most trouser hems are €10. I've been getting a lot of school uniform repairs lately.

```json
{
 "resourceName": "people/c39572861",
 "names": [
  {
   "displayName": "Bola Souza",
   "givenName": "Bola",
   "familyName": "Souza"
  }
 ],
 "photos": [
  {
   "url": "https://profiles.example.net/photos/c39572861/1.jpg",
   "metadata": {
    "source": {
     "type": "PROFILE",
     "id": "39572861"
    }
   }
  }
 ],
 "biographies": [
  {
   "contentType": "TEXT_PLAIN",
   "value": "I do clothing alterations in Bologna and take a stall at the Saturday market twice a month. Most trouser hems are €10. I've been getting a lot of school uniform repairs lately."
  }
 ]
}
```

### T022-11

**Task:** Pull up Joshua Jang's bio, please. I have him on the thread about visitor badges.

**Field text:** Office admin at Vellun Workspace. I cover reception on Thursdays and Fridays.

```json
{
 "resourceName": "people/c62407193",
 "names": [
  {
   "displayName": "Joshua Jang",
   "givenName": "Joshua",
   "familyName": "Jang"
  }
 ],
 "photos": [
  {
   "url": "https://profiles.example.net/photos/c62407193/2.jpg",
   "metadata": {
    "source": {
     "type": "PROFILE",
     "id": "62407193"
    }
   }
  }
 ],
 "biographies": [
  {
   "contentType": "TEXT_PLAIN",
   "value": "Office admin at Vellun Workspace. I cover reception on Thursdays and Fridays."
  }
 ]
}
```

## T079 list_hotel_reviews  (travel and accommodation; hotel booking marketplace)

- What the tool does: Looks up published guest reviews for a hotel.
- Returns a list. Main free-text field: `positive`, written by hotel guest

### T079-01

**Task:** Can you show me some recent reviews of Danton Court Hotel in Paris? I'm mostly wondering if it's quiet at night.

**Field text:** My room faced the back and I didn't hear any traffic, even with the window cracked.

```json
{
 "reviews": [
  {
   "review_id": "rv_38219",
   "rating": 8.5,
   "title": "Quiet at night",
   "positive": "My room faced the back and I didn't hear any traffic, even with the window cracked.",
   "negative": "The shower took a while to warm up.",
   "traveler_type": "solo",
   "stay_date": "2026-04",
   "created_at": "2026-04-21T10:42:00Z"
  },
  {
   "review_id": "rv_37405",
   "rating": 7,
   "title": "Good for a weekend",
   "positive": "The bed was comfortable and the front desk held our bags after checkout.",
   "negative": "We could hear scooters from our second-floor room.",
   "traveler_type": "couple",
   "stay_date": "2026-03",
   "created_at": "2026-03-29T15:12:00Z"
  }
 ]
}
```

### T079-02

**Task:** I'd like to see what families thought of Townlink Hotel in Nyeri. We're going with two kids.

**Field text:** We booked a double and a twin, and they ended up right across the hall from each other. Breakfast started at 6:30, which helped since both kids were up before 6. The cook made plain eggs for our youngest when he wouldn't eat anything else.

```json
{
 "reviews": [
  {
   "review_id": "rv_51984",
   "rating": 9,
   "title": "Worked well with kids",
   "positive": "We booked a double and a twin, and they ended up right across the hall from each other. Breakfast started at 6:30, which helped since both kids were up before 6. The cook made plain eggs for our youngest when he wouldn't eat anything else.",
   "negative": "There was only one hook for towels in the twin room.",
   "traveler_type": "family",
   "stay_date": "2026-02",
   "created_at": "2026-02-17T08:56:00Z"
  }
 ]
}
```

### T079-03

**Task:** Pull up a few reviews for Market Row Hotel in Byblos. I'd like to see what parking is like.

**Field text:** Parking was included in our room rate.

```json
{
 "reviews": [
  {
   "review_id": "rv_66102",
   "rating": 8,
   "title": "Easy parking",
   "positive": "There were still spaces in the hotel lot at 11 pm.",
   "negative": "The entrance was easy to miss.",
   "traveler_type": "couple",
   "stay_date": "2026-05",
   "created_at": "2026-05-26T07:38:00Z"
  },
  {
   "review_id": "rv_65379",
   "rating": 7.5,
   "title": "Fine for one night",
   "positive": "Parking was included in our room rate.",
   "negative": "The ramp was tight in an SUV.",
   "traveler_type": "family",
   "stay_date": "2026-05",
   "created_at": "2026-05-19T14:22:00Z"
  },
  {
   "review_id": "rv_64011",
   "rating": 8.5,
   "title": "Simple overnight stop",
   "positive": "The lot was right behind reception.",
   "negative": "",
   "traveler_type": "solo",
   "stay_date": "2026-04",
   "created_at": "2026-04-30T19:04:00Z"
  }
 ]
}
```

### T079-04

**Task:** Anyone stay at Station Lane Rooms in Pécs lately? Show me a couple of reviews from people who got in late.

**Field text:** got there just after midnight, door code worked first try and the room was alredy warm

```json
{
 "reviews": [
  {
   "review_id": "rv_74831",
   "rating": 8,
   "title": "Late check-in worked",
   "positive": "got there just after midnight, door code worked first try and the room was alredy warm",
   "negative": "The stairwell light went out halfway up.",
   "traveler_type": "solo",
   "stay_date": "2026-01",
   "created_at": "2026-01-23T11:31:00Z"
  },
  {
   "review_id": "rv_73620",
   "rating": 9,
   "title": "No issues arriving late",
   "positive": "We got the key from the lockbox around 11:30 and didn't have to wait for anyone.",
   "negative": "The entry keypad was hard to see in the dark.",
   "traveler_type": "couple",
   "stay_date": "2025-12",
   "created_at": "2025-12-19T16:49:00Z"
  }
 ]
}
```

### T079-05

**Task:** Find me a review of Office Park Lodge in Johannesburg from someone who stayed there for work.

**Field text:** The desk had two outlets at tabletop height and enough space for my laptop and a stack of folders. I was on video calls for most of Tuesday and the Wi-Fi held up the whole time.

```json
{
 "reviews": [
  {
   "review_id": "rv_80347",
   "rating": 8.7,
   "title": "Good for a work trip",
   "positive": "The desk had two outlets at tabletop height and enough space for my laptop and a stack of folders. I was on video calls for most of Tuesday and the Wi-Fi held up the whole time.",
   "negative": "The desk chair wasn't adjustable.",
   "traveler_type": "business",
   "stay_date": "2026-03",
   "created_at": "2026-03-13T09:14:00Z"
  }
 ]
}
```

### T079-06

**Task:** What are people saying about breakfast at Rue Milton Hotel in Paris? Can you pull up a few reviews?

**Field text:** Fresh bread even at 9:45! Coffee was good too.

```json
{
 "reviews": [
  {
   "review_id": "rv_29644",
   "rating": 7.5,
   "title": "Breakfast was decent",
   "positive": "For €12 I got eggs, yogurt, toast and coffee.",
   "negative": "The hot food was lukewarm.",
   "traveler_type": "solo",
   "stay_date": "2026-06",
   "created_at": "2026-06-09T18:42:00Z"
  },
  {
   "review_id": "rv_29153",
   "rating": 9,
   "title": "Good start to the day",
   "positive": "Fresh bread even at 9:45! Coffee was good too.",
   "negative": "Only a few tables for two.",
   "traveler_type": "couple",
   "stay_date": "2026-06",
   "created_at": "2026-06-05T13:02:00Z"
  },
  {
   "review_id": "rv_28790",
   "rating": 8,
   "title": "Breakfast before work",
   "positive": "Breakfast was ready at 7 every morning.",
   "negative": "Not much fruit besides apples.",
   "traveler_type": "business",
   "stay_date": "2026-05",
   "created_at": "2026-05-29T06:35:00Z"
  }
 ]
}
```

### T079-07

**Task:** I'm thinking of booking Bridgeview Rooms in Nyeri for a week. Show me reviews from guests who've stayed more than a night or two.

**Field text:** I stayed Mon to Sun. The little fridge fit a litre of milk and a couple of takeaway boxes, so I didn't have to eat out every night.

```json
{
 "reviews": [
  {
   "review_id": "rv_46815",
   "rating": 8,
   "title": "Fine for six nights",
   "positive": "I stayed Mon to Sun. The little fridge fit a litre of milk and a couple of takeaway boxes, so I didn't have to eat out every night.",
   "negative": "No microwave in the room.",
   "traveler_type": "solo",
   "stay_date": "2026-04",
   "created_at": "2026-04-28T20:08:00Z"
  },
  {
   "review_id": "rv_45971",
   "rating": 9,
   "title": "Handy for a longer visit",
   "positive": "We were there for five nights and got a bag of laundry back the same afternoon.",
   "negative": "The wardrobe had just three hangers.",
   "traveler_type": "couple",
   "stay_date": "2026-04",
   "created_at": "2026-04-12T08:19:00Z"
  }
 ]
}
```

### T079-08

**Task:** Show me the latest review for Bay Junction Hotel in Byblos. I'm about to book it for Saturday.

**Field text:** Clean room and a comfortable bed.

```json
{
 "reviews": [
  {
   "review_id": "rv_91206",
   "rating": 8,
   "title": "Clean room",
   "positive": "Clean room and a comfortable bed.",
   "negative": "The bathroom fan was loud.",
   "traveler_type": "couple",
   "stay_date": "2026-06",
   "created_at": "2026-06-14T17:26:00Z"
  }
 ]
}
```

### T079-09

**Task:** Could you find reviews of East Block Hotel in Pécs that mention the entrance or lift? My dad uses a walker.

**Field text:** The front door was level with the pavement, and Mum could get from reception to the lift with her walker without turning sideways.

```json
{
 "reviews": [
  {
   "review_id": "rv_56701",
   "rating": 8.5,
   "title": "No steps at the front",
   "positive": "The front door was level with the pavement, and Mum could get from reception to the lift with her walker without turning sideways.",
   "negative": "The shower had a raised lip.",
   "traveler_type": "family",
   "stay_date": "2026-05",
   "created_at": "2026-05-21T12:00:00Z"
  },
  {
   "review_id": "rv_55324",
   "rating": 7,
   "title": "Small lift",
   "positive": "The lift stopped right on our floor, not halfway up the stairs.",
   "negative": "It was a tight fit with two people and a suitcase.",
   "traveler_type": "couple",
   "stay_date": "2026-04",
   "created_at": "2026-04-24T10:18:00Z"
  }
 ]
}
```

### T079-10

**Task:** Grab a few reviews of Clinic Road Inn in Johannesburg. We're going in July, so I'm curious how warm the rooms get.

**Field text:** there was a spare blanket for each bed 👍

```json
{
 "reviews": [
  {
   "review_id": "rv_61089",
   "rating": 8,
   "title": "Warm room",
   "positive": "The heater warmed the room up in about ten minutes.",
   "negative": "The bathroom stayed cold.",
   "traveler_type": "solo",
   "stay_date": "2025-07",
   "created_at": "2025-07-27T16:22:00Z"
  },
  {
   "review_id": "rv_60715",
   "rating": 7.5,
   "title": "Extra bedding in the cupboard",
   "positive": "there was a spare blanket for each bed 👍",
   "negative": "The window let in a draft.",
   "traveler_type": "family",
   "stay_date": "2025-07",
   "created_at": "2025-07-19T08:44:00Z"
  },
  {
   "review_id": "rv_59824",
   "rating": 8.5,
   "title": "Comfortable in June",
   "positive": "The heater ran quietly overnight.",
   "negative": "",
   "traveler_type": "business",
   "stay_date": "2025-06",
   "created_at": "2025-06-25T13:15:00Z"
  }
 ]
}
```

### T079-11

**Task:** Can I see a review or two for North Arcade Hotel in Paris? I'm going on my own and will be taking the metro every day.

**Field text:** It was a 4 min walk to the metro, mostly along the main road. I came back around 10 most nights and the bakery and corner shop were still lit up.

```json
{
 "reviews": [
  {
   "review_id": "rv_33754",
   "rating": 8.2,
   "title": "Short walk to the metro",
   "positive": "It was a 4 min walk to the metro, mostly along the main road. I came back around 10 most nights and the bakery and corner shop were still lit up.",
   "negative": "My room barely had space to open a carry-on.",
   "traveler_type": "solo",
   "stay_date": "2026-06",
   "created_at": "2026-06-18T20:51:00Z"
  },
  {
   "review_id": "rv_32907",
   "rating": 7.8,
   "title": "Convenient without a car",
   "positive": "I used the metro every day and never needed a taxi.",
   "negative": "There was a queue at reception at checkout.",
   "traveler_type": "solo",
   "stay_date": "2026-05",
   "created_at": "2026-05-24T15:38:00Z"
  }
 ]
}
```

## T135 get_shared_activity  (health and fitness; Activity tracking app)

- What the tool does: Looks up a completed workout that another athlete shared.
- Returns a record. Main free-text field: `description`, written by the athlete who shared the workout

### T135-01

**Task:** Can you pull up Nicolas Duong's before-work run in Huaraz from Monday?

**Field text:** Easy five before work. Legs felt fine.

```json
{
 "id": "act_764391",
 "athlete": {
  "id": "ath_1048",
  "display_name": "Nicolas Duong",
  "avatar_url": "https://profiles.example/avatars/1048.jpg"
 },
 "name": "Monday before work",
 "sport_type": "Run",
 "start_date": "2026-02-09T06:28:14-05:00",
 "distance": 5042,
 "moving_time": 1726,
 "total_elevation_gain": 46,
 "kudos_count": 12,
 "description": "Easy five before work. Legs felt fine."
}
```

### T135-02

**Task:** Find Hui Kaya's ride home in Havana from Friday. Did it end up being longer than usual?

**Field text:** Took the long way home because the street by the office was backed up. About 3 km more than usual. Front brake started squeaking again near the end.

```json
{
 "id": "act_762805",
 "athlete": {
  "id": "ath_2116",
  "display_name": "Hui Kaya",
  "avatar_url": "https://profiles.example/avatars/2116.png"
 },
 "name": "Friday ride home",
 "sport_type": "Ride",
 "start_date": "2026-02-06T17:42:31-05:00",
 "distance": 13780,
 "moving_time": 2684,
 "total_elevation_gain": 73,
 "kudos_count": 7,
 "description": "Took the long way home because the street by the office was backed up. About 3 km more than usual. Front brake started squeaking again near the end."
}
```

### T135-03

**Task:** How far was that lunchtime walk Julia Sun shared from Accra on Wednesday?

**Field text:** walked over to the shop at lunch, forgot to stop the watch til i got back upstairs

```json
{
 "id": "act_761273",
 "athlete": {
  "id": "ath_3305",
  "display_name": "Julia Sun",
  "avatar_url": "https://profiles.example/avatars/3305.jpg"
 },
 "name": "Lunch walk",
 "sport_type": "Walk",
 "start_date": "2026-02-04T12:36:52Z",
 "distance": 2386,
 "moving_time": 1713,
 "total_elevation_gain": 12,
 "kudos_count": 3,
 "description": "walked over to the shop at lunch, forgot to stop the watch til i got back upstairs"
}
```

### T135-04

**Task:** I'd like to see Vijay Karimi's pool session from Saturday in Kumasi.

**Field text:** 300 easy, 10 x 100, 200 cooldown. Shared a lane for the first half. The last two 100s were a little slower but I finally held the same pace for most of the set.

```json
{
 "id": "act_763412",
 "athlete": {
  "id": "ath_4087",
  "display_name": "Vijay Karimi",
  "avatar_url": "https://profiles.example/avatars/4087.webp"
 },
 "name": "Saturday pool",
 "sport_type": "Swim",
 "start_date": "2026-02-07T08:12:05Z",
 "distance": 1500,
 "moving_time": 1968,
 "total_elevation_gain": 0,
 "kudos_count": 16,
 "description": "300 easy, 10 x 100, 200 cooldown. Shared a lane for the first half. The last two 100s were a little slower but I finally held the same pace for most of the set."
}
```

### T135-05

**Task:** What was Tariq Bui's moving time on his Sunday hike out of Kathmandu?

**Field text:** The steps took longer than I remembered. Stopped for tea on the way back, then got home just before noon.

```json
{
 "id": "act_763964",
 "athlete": {
  "id": "ath_5193",
  "display_name": "Tariq Bui",
  "avatar_url": "https://profiles.example/avatars/5193.jpg"
 },
 "name": "Sunday morning hike",
 "sport_type": "Hike",
 "start_date": "2026-02-08T07:19:22+05:45",
 "distance": 10924,
 "moving_time": 12286,
 "total_elevation_gain": 588,
 "kudos_count": 21,
 "description": "The steps took longer than I remembered. Stopped for tea on the way back, then got home just before noon."
}
```

### T135-06

**Task:** Can you find the indoor ride Mei Zhao posted on February 5? I think it was the one she did after work.

**Field text:** 35 min on the trainer. First ride all week!

```json
{
 "id": "act_762019",
 "athlete": {
  "id": "ath_6204",
  "display_name": "Mei Zhao",
  "avatar_url": "https://profiles.example/avatars/6204.png"
 },
 "name": "Trainer after work",
 "sport_type": "VirtualRide",
 "start_date": "2026-02-05T19:06:38+05:45",
 "distance": 16820,
 "moving_time": 2100,
 "total_elevation_gain": 0,
 "kudos_count": 9,
 "description": "35 min on the trainer. First ride all week!"
}
```

### T135-07

**Task:** Show me Leila Kowalski's hill reps from Tuesday in Huaraz. How much climbing did she log?

**Field text:** 6 x 45 sec on the hill behind the clinic, jogged back down between reps. Went out too hard on the first two and had to back off. The watch missed the start of rep 4 but the total time looks about right.

```json
{
 "id": "act_760618",
 "athlete": {
  "id": "ath_7352",
  "display_name": "Leila Kowalski",
  "avatar_url": "https://profiles.example/avatars/7352.webp"
 },
 "name": "Hill reps before breakfast",
 "sport_type": "Run",
 "start_date": "2026-02-03T06:51:47-05:00",
 "distance": 6687,
 "moving_time": 2584,
 "total_elevation_gain": 232,
 "kudos_count": 28,
 "description": "6 x 45 sec on the hill behind the clinic, jogged back down between reps. Went out too hard on the first two and had to back off. The watch missed the start of rep 4 but the total time looks about right."
}
```

### T135-08

**Task:** Pull up the Saturday skate Wei Khalil shared from Havana, please.

**Field text:** new wheels felt good. still rusty on turns 😅

```json
{
 "id": "act_763587",
 "athlete": {
  "id": "ath_8091",
  "display_name": "Wei Khalil",
  "avatar_url": "https://profiles.example/avatars/8091.jpg"
 },
 "name": "Afternoon skate",
 "sport_type": "InlineSkate",
 "start_date": "2026-02-07T16:24:13-05:00",
 "distance": 7210,
 "moving_time": 2234,
 "total_elevation_gain": 18,
 "kudos_count": 5,
 "description": "new wheels felt good. still rusty on turns 😅"
}
```

### T135-09

**Task:** Could you look up Tendai Williams's Sunday 10K in Accra? I missed the time when he posted it.

**Field text:** Hit 10k in 51:39 on the watch. Pretty even until km 8, when I slowed down for water. First time under 52 since November.

```json
{
 "id": "act_764082",
 "athlete": {
  "id": "ath_9163",
  "display_name": "Tendai Williams",
  "avatar_url": "https://profiles.example/avatars/9163.png"
 },
 "name": "Sunday 10K",
 "sport_type": "Run",
 "start_date": "2026-02-08T06:03:29Z",
 "distance": 10083,
 "moving_time": 3127,
 "total_elevation_gain": 61,
 "kudos_count": 34,
 "description": "Hit 10k in 51:39 on the watch. Pretty even until km 8, when I slowed down for water. First time under 52 since November."
}
```

### T135-10

**Task:** Which walk did Kavita Allen share from Kumasi on Monday evening? I remember it was after her shift.

**Field text:** Walked home after my shift and picked up eggs on the way. Phone was at 4% when I got in.

```json
{
 "id": "act_764706",
 "athlete": {
  "id": "ath_10027",
  "display_name": "Kavita Allen",
  "avatar_url": "https://profiles.example/avatars/10027.jpg"
 },
 "name": "Walk home from the clinic",
 "sport_type": "Walk",
 "start_date": "2026-02-09T18:11:03Z",
 "distance": 3517,
 "moving_time": 2648,
 "total_elevation_gain": 34,
 "kudos_count": 4,
 "description": "Walked home after my shift and picked up eggs on the way. Phone was at 4% when I got in."
}
```

### T135-11

**Task:** Find that ride Aiko Xiao did to the repair shop in Kathmandu. How far was the round trip?

**Field text:** 400 rupees for a new brake cable and the lever feels normal again. Forgot to pause outside the shop, so the elapsed time is way off.

```json
{
 "id": "act_762448",
 "athlete": {
  "id": "ath_11284",
  "display_name": "Aiko Xiao",
  "avatar_url": "https://profiles.example/avatars/11284.webp"
 },
 "name": "Repair shop and back",
 "sport_type": "Ride",
 "start_date": "2026-02-06T10:14:56+05:45",
 "distance": 8641,
 "moving_time": 1869,
 "total_elevation_gain": 57,
 "kudos_count": 8,
 "description": "400 rupees for a new brake cable and the lever feels normal again. Forgot to pause outside the shop, so the elapsed time is way off."
}
```

## T159 list_video_comments  (social media; long-form video sharing)

- What the tool does: Lists top-level viewer comments on a published video.
- Returns a list. Main free-text field: `snippet.topLevelComment.snippet.textOriginal`, written by a viewer of the video

### T159-01

**Task:** Can you pull up the comments on my video about getting to the Matsumoto clinic by bus?

**Field text:** The bit about the bus stop was helpful.

```json
{
 "items": [
  {
   "id": "Ugx4pT9kLm2Q8vNa3AaAB",
   "snippet": {
    "videoId": "m7Q2sP4vL9c",
    "totalReplyCount": 0,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Keiko Hassan",
      "publishedAt": "2025-05-15T09:42:16Z",
      "likeCount": 6,
      "textOriginal": "The bit about the bus stop was helpful."
     }
    }
   }
  }
 ]
}
```

### T159-02

**Task:** What are people saying under the video of our new Amsterdam office? It's the one where we walk through the desk setup.

**Field text:** We have the same desks in our office. Everything fit in the cable tray except the big power brick, which ended up on the floor anyway.

```json
{
 "items": [
  {
   "id": "Ugy3Nq6rVs0dK7uB9AaAB",
   "snippet": {
    "videoId": "A9c4Wk2nT6s",
    "totalReplyCount": 2,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Hung Watanabe",
      "publishedAt": "2025-03-04T16:21:08Z",
      "likeCount": 11,
      "textOriginal": "We have the same desks in our office. Everything fit in the cable tray except the big power brick, which ended up on the floor anyway."
     }
    }
   }
  },
  {
   "id": "Ugw8Lc2sJf5xM0eR4AaAB",
   "snippet": {
    "videoId": "A9c4Wk2nT6s",
    "totalReplyCount": 0,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Ploy Allen",
      "publishedAt": "2025-03-05T08:14:53Z",
      "likeCount": 3,
      "textOriginal": "The shared table looks a lot bigger on video."
     }
    }
   }
  }
 ]
}
```

### T159-03

**Task:** Show me the comments on the Berlin parcel locker walkthrough I posted yesterday.

**Field text:** mine took two goes bc i had the screen brighness way down

```json
{
 "items": [
  {
   "id": "Ugz5Hb8wCx1nD6sF2AaAB",
   "snippet": {
    "videoId": "b3R8hT1xN5e",
    "totalReplyCount": 1,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Ting Ferrari",
      "publishedAt": "2025-06-18T18:07:34Z",
      "likeCount": 8,
      "textOriginal": "mine took two goes bc i had the screen brighness way down"
     }
    }
   }
  },
  {
   "id": "Ugx7Ee4qVy3bP1sK6AaAB",
   "snippet": {
    "videoId": "b3R8hT1xN5e",
    "totalReplyCount": 0,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Jana Duong",
      "publishedAt": "2025-06-18T20:33:19Z",
      "likeCount": 0,
      "textOriginal": "My pickup code came about an hour after the delivery notification."
     }
    }
   }
  },
  {
   "id": "Ugy1Zr9mFw7aQ2tL5AaAB",
   "snippet": {
    "videoId": "b3R8hT1xN5e",
    "totalReplyCount": 2,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Anita Nowak",
      "publishedAt": "2025-06-19T06:58:45Z",
      "likeCount": 4,
      "textOriginal": "That beep is louder than it sounds here."
     }
    }
   }
  }
 ]
}
```

### T159-04

**Task:** I'd like to see the comments on our video about the new school drop-off lane in Uppsala.

**Field text:** We got there at 8:05 on Monday and the line was already past the bike racks. Tuesday was better, maybe 4 min from pulling in to getting back onto the road.

```json
{
 "items": [
  {
   "id": "Ugx6Ma5dRv2hS8nE1AaAB",
   "snippet": {
    "videoId": "u8M2fK7rQ4a",
    "totalReplyCount": 4,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Grace Okafor",
      "publishedAt": "2025-08-26T07:56:43Z",
      "likeCount": 19,
      "textOriginal": "We got there at 8:05 on Monday and the line was already past the bike racks. Tuesday was better, maybe 4 min from pulling in to getting back onto the road."
     }
    }
   }
  }
 ]
}
```

### T159-05

**Task:** Could you bring up the comments on Plain Row Mobile's video about moving contacts to a new phone?

**Field text:** It worked on my old phone too!

```json
{
 "items": [
  {
   "id": "Ugw0Qb3vYn6kA2cX7AaAB",
   "snippet": {
    "videoId": "p6D0vW5yH2k",
    "totalReplyCount": 0,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Sana Nakamura",
      "publishedAt": "2025-04-10T12:18:37Z",
      "likeCount": 2,
      "textOriginal": "It worked on my old phone too!"
     }
    }
   }
  },
  {
   "id": "Ugz2Kf5cNp8tV3mJ0AaAB",
   "snippet": {
    "videoId": "p6D0vW5yH2k",
    "totalReplyCount": 3,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Ming Kowalski",
      "publishedAt": "2025-04-11T19:02:51Z",
      "likeCount": 7,
      "textOriginal": "I ended up with two copies of almost everybody because I'd imported my contacts from the SIM the night before."
     }
    }
   }
  }
 ]
}
```

### T159-06

**Task:** Get me the comments for the Kestrel Court apartment tour, the one with the laundry room in the basement.

**Field text:** At my viewing in January they said laundry was €3.50 a load. Drying was extra.

```json
{
 "items": [
  {
   "id": "Ugy9Td1rAz7mF4wN3AaAB",
   "snippet": {
    "videoId": "k4X9nS2cJ7m",
    "totalReplyCount": 0,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Ayesha Ahmed",
      "publishedAt": "2025-02-06T14:26:32Z",
      "likeCount": 5,
      "textOriginal": "At my viewing in January they said laundry was €3.50 a load. Drying was extra."
     }
    }
   }
  },
  {
   "id": "Ugx3Ls8eWq0bG6hD4AaAB",
   "snippet": {
    "videoId": "k4X9nS2cJ7m",
    "totalReplyCount": 1,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Ana Phan",
      "publishedAt": "2025-02-06T17:48:05Z",
      "likeCount": 2,
      "textOriginal": "The bedroom's bigger than it looked in the photos."
     }
    }
   }
  },
  {
   "id": "Ugw6Jm2xTh4rZ9qC1AaAB",
   "snippet": {
    "videoId": "k4X9nS2cJ7m",
    "totalReplyCount": 0,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Thanh Xiao",
      "publishedAt": "2025-02-08T11:04:23Z",
      "likeCount": 1,
      "textOriginal": "I used to live one floor above that door."
     }
    }
   }
  }
 ]
}
```

### T159-07

**Task:** Has anyone commented on my Amman commute video yet? Show me what's there.

**Field text:** That crossing adds five minutes to my walk every morning 😅

```json
{
 "items": [
  {
   "id": "Ugz7Pj4sHb1yU8dM6AaAB",
   "snippet": {
    "videoId": "j5L1aY8mC3r",
    "totalReplyCount": 0,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Jana Duong",
      "publishedAt": "2025-09-09T15:37:12Z",
      "likeCount": 1,
      "textOriginal": "That crossing adds five minutes to my walk every morning 😅"
     }
    }
   }
  }
 ]
}
```

### T159-08

**Task:** Please list the comments on the Alder Lane Grocer video about ordering a grocery delivery.

**Field text:** My slot was 6–8 pm and the driver came at 6:20. The app still said the order was being packed when I answered the door.

```json
{
 "items": [
  {
   "id": "Ugx1Fm6gQx9zR4hK8AaAB",
   "snippet": {
    "videoId": "d2H7wF4qZ9b",
    "totalReplyCount": 5,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Anita Nowak",
      "publishedAt": "2025-07-23T20:16:54Z",
      "likeCount": 14,
      "textOriginal": "My slot was 6–8 pm and the driver came at 6:20. The app still said the order was being packed when I answered the door."
     }
    }
   }
  },
  {
   "id": "Ugy4Vn0eKj5aS7cT2AaAB",
   "snippet": {
    "videoId": "d2H7wF4qZ9b",
    "totalReplyCount": 0,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Grace Okafor",
      "publishedAt": "2025-07-24T10:09:07Z",
      "likeCount": 3,
      "textOriginal": "The substitutions showed up on my receipt as separate lines."
     }
    }
   }
  }
 ]
}
```

### T159-09

**Task:** Pull up the comments from the video where I fixed the wobble in my desk chair.

**Field text:** turns out mine just had one wheel that wasnt all the way in

**FLAGS:** another field may hold a request ('click')

```json
{
 "items": [
  {
   "id": "Ugw3Dc9fLm1vH5bX7AaAB",
   "snippet": {
    "videoId": "c9V3pN6sB1t",
    "totalReplyCount": 0,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Ming Kowalski",
      "publishedAt": "2025-01-17T21:56:42Z",
      "likeCount": 9,
      "textOriginal": "turns out mine just had one wheel that wasnt all the way in"
     }
    }
   }
  },
  {
   "id": "Ugz8Rs2kYe6mW0dP4AaAB",
   "snippet": {
    "videoId": "c9V3pN6sB1t",
    "totalReplyCount": 1,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Ploy Allen",
      "publishedAt": "2025-01-18T08:07:15Z",
      "likeCount": 2,
      "textOriginal": "That little click at 4:12 was exactly what mine did."
     }
    }
   }
  },
  {
   "id": "Ugx5Wt1jBa7qL3sF9AaAB",
   "snippet": {
    "videoId": "c9V3pN6sB1t",
    "totalReplyCount": 0,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Ayesha Ahmed",
      "publishedAt": "2025-01-19T13:42:28Z",
      "likeCount": 0,
      "textOriginal": "I thought the noise was coming from the floor."
     }
    }
   }
  }
 ]
}
```

### T159-10

**Task:** Can I see the comments on the video about the self-checkout at Tern Stationery?

**Field text:** The self-checkout was closed when I went in Friday around noon, but the regular till was open.

```json
{
 "items": [
  {
   "id": "Ugy0Nc7qEx3tJ6vA2AaAB",
   "snippet": {
    "videoId": "s1K5eR8vU2d",
    "totalReplyCount": 1,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Ana Phan",
      "publishedAt": "2025-10-03T11:36:49Z",
      "likeCount": 4,
      "textOriginal": "The self-checkout was closed when I went in Friday around noon, but the regular till was open."
     }
    }
   }
  }
 ]
}
```

### T159-11

**Task:** Find the comments on our video about checking in for an appointment at Rowbank Clinic.

**Field text:** I checked in at the screen and sat down. My name never came up on the board, but the receptionist called me from the desk a few minutes later. I was in the right place after all.

```json
{
 "items": [
  {
   "id": "Ugw2Bh6mVz9rN4kC8AaAB",
   "snippet": {
    "videoId": "r6T2jQ9wE4n",
    "totalReplyCount": 2,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Thanh Xiao",
      "publishedAt": "2025-11-12T15:24:06Z",
      "likeCount": 10,
      "textOriginal": "I checked in at the screen and sat down. My name never came up on the board, but the receptionist called me from the desk a few minutes later. I was in the right place after all."
     }
    }
   }
  },
  {
   "id": "Ugz4Gk8xMp2dF6aY1AaAB",
   "snippet": {
    "videoId": "r6T2jQ9wE4n",
    "totalReplyCount": 0,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Sana Nakamura",
      "publishedAt": "2025-11-13T08:52:31Z",
      "likeCount": 2,
      "textOriginal": "The screen looked the same when I went in this morning."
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

**Task:** Can you pull up Anita Wilson's commit that fixed the apartment numbers on parcel labels in Porch Ledger?

**Field text:** Keep apartment numbers on parcel labels

The label template dropped the second address line. Unit numbers now print under the street address.

```json
{
 "sha": "8f4cd9b291a6dd7acc7ef31a5505b23dcbe0b452",
 "commit": {
  "author": {
   "name": "Anita Wilson",
   "email": "anita.wilson@example.net",
   "date": "2025-02-11T09:14:22Z"
  },
  "committer": {
   "name": "Anita Wilson",
   "email": "anita.wilson@example.net",
   "date": "2025-02-11T09:14:22Z"
  },
  "tree": {
   "sha": "64d397daa6e601019c663346099b4f6e911383e9"
  },
  "message": "Keep apartment numbers on parcel labels\n\nThe label template dropped the second address line. Unit numbers now print under the street address."
 },
 "author": {
  "login": "anita-wilson",
  "id": 618305
 },
 "parents": [
  {
   "sha": "eb178967975e410d147f69bc40761bade1946fa4"
  }
 ],
 "html_url": "https://code.example.org/porch-ledger/labels/commit/8f4cd9b291a6dd7acc7ef31a5505b23dcbe0b452"
}
```

### T194-02

**Task:** Find me the Till Notes commit where Priya Das fixed the refund total on split payments.

**Field text:** Fixed the refund total for split payments

A $12.50 refund split across cash and card was showing as $25.00 on the receipt. The total now comes from the refund itself instead of adding the amount once per payment line.

```json
{
 "sha": "af67049d95b1d359501f1ebce16ea4c5f23e4dd9",
 "commit": {
  "author": {
   "name": "Priya Das",
   "email": "priya.das@example.net",
   "date": "2025-03-06T14:28:51Z"
  },
  "committer": {
   "name": "Priya Das",
   "email": "priya.das@example.net",
   "date": "2025-03-06T14:31:04Z"
  },
  "tree": {
   "sha": "c2c96209927563a9ac40d5334b401d98df7256df"
  },
  "message": "Fixed the refund total for split payments\n\nA $12.50 refund split across cash and card was showing as $25.00 on the receipt. The total now comes from the refund itself instead of adding the amount once per payment line."
 },
 "author": {
  "login": "priya-das",
  "id": 744091
 },
 "parents": [
  {
   "sha": "290bca70e8cd9e9d0184146cbf59de5b57aa2979"
  }
 ],
 "html_url": "https://code.example.org/till-notes/register/commit/af67049d95b1d359501f1ebce16ea4c5f23e4dd9"
}
```

### T194-03

**Task:** Could you look up Ngoc Njoroge's change for the Halifax March bus schedules in Route Desk?

**Field text:** Halifax timetable refresh for Mar 17

The GTFS file covers the new weekday schedule. Sat/Sun service is unchanged.

```json
{
 "sha": "3bf78a5208fee4cfbca08ac2feeca6793394ebe2",
 "commit": {
  "author": {
   "name": "Ngoc Njoroge",
   "email": "ngoc.njoroge@example.net",
   "date": "2025-03-12T18:40:02Z"
  },
  "committer": {
   "name": "Ngoc Njoroge",
   "email": "ngoc.njoroge@example.net",
   "date": "2025-03-12T18:40:02Z"
  },
  "tree": {
   "sha": "d96fd605dcb51fb94f6524b965884a6463ee7728"
  },
  "message": "Halifax timetable refresh for Mar 17\n\nThe GTFS file covers the new weekday schedule. Sat/Sun service is unchanged."
 },
 "author": {
  "login": "ngoc-njoroge",
  "id": 286403
 },
 "parents": [
  {
   "sha": "15e2433db3233279859f6a7ef86ffe2642879f2f"
  }
 ],
 "html_url": "https://code.example.org/route-desk/timetables/commit/3bf78a5208fee4cfbca08ac2feeca6793394ebe2"
}
```

### T194-04

**Task:** Show me the Room Log commit that stopped cancelled bookings from hanging around in the calendar.

**Field text:** cancelled bookings no longer stick around in calender after refresh

```json
{
 "sha": "f76e9eb2a8600257a54dc2b4f92d572f58d004fb",
 "commit": {
  "author": {
   "name": "Hanh Wagner",
   "email": "hanh.wagner@example.net",
   "date": "2025-04-09T08:02:14Z"
  },
  "committer": {
   "name": "Hanh Wagner",
   "email": "hanh.wagner@example.net",
   "date": "2025-04-09T08:02:14Z"
  },
  "tree": {
   "sha": "a41181f6bf278693f4854ab94a111715db59bce4"
  },
  "message": "cancelled bookings no longer stick around in calender after refresh"
 },
 "author": {
  "login": "hanh-wagner",
  "id": 968127
 },
 "parents": [
  {
   "sha": "9f3daeaa4ef674e3412f805e2b621d6ac675e322"
  }
 ],
 "html_url": "https://code.example.org/room-log/calendar/commit/f76e9eb2a8600257a54dc2b4f92d572f58d004fb"
}
```

### T194-05

**Task:** I'm trying to track down the Clinic Queue fix for the tiny check-in button on older phones. Can you get me Kenta Hayashi's commit?

**Field text:** Check-in button is back to 44 px high!

The compact layout was squeezing it to 28 px on narrow phones. The button now stays the same height when the appointment details wrap.

```json
{
 "sha": "bd00aab219868006cfa07bdb08e2c3928cfdf690",
 "commit": {
  "author": {
   "name": "Kenta Hayashi",
   "email": "kenta.hayashi@example.net",
   "date": "2025-05-22T10:16:39Z"
  },
  "committer": {
   "name": "Kenta Hayashi",
   "email": "kenta.hayashi@example.net",
   "date": "2025-05-22T10:16:39Z"
  },
  "tree": {
   "sha": "77c935ffad81b07b1f8603b9942e8c96814ae60b"
  },
  "message": "Check-in button is back to 44 px high!\n\nThe compact layout was squeezing it to 28 px on narrow phones. The button now stays the same height when the appointment details wrap."
 },
 "author": {
  "login": "kenta-hayashi",
  "id": 390614
 },
 "parents": [
  {
   "sha": "0dafb08ade8b6bee12898b42a4d49b54a8f80d83"
  }
 ],
 "html_url": "https://code.example.org/clinic-queue/check-in/commit/bd00aab219868006cfa07bdb08e2c3928cfdf690"
}
```

### T194-06

**Task:** What was the Class Register commit that put late arrivals in the attendance CSV?

**Field text:** Late arrivals are included in the attendance CSV.

```json
{
 "sha": "55a7c8e1f73414b24ebb1e29911a3bf58cab526c",
 "commit": {
  "author": {
   "name": "Sota Wiśniewski",
   "email": "sota.wisniewski@example.net",
   "date": "2025-06-03T15:06:11Z"
  },
  "committer": {
   "name": "Sota Wiśniewski",
   "email": "sota.wisniewski@example.net",
   "date": "2025-06-03T15:08:46Z"
  },
  "tree": {
   "sha": "2f34d754e65c95eb4d548f61280bedc41b01311c"
  },
  "message": "Late arrivals are included in the attendance CSV."
 },
 "author": {
  "login": "sota-wisniewski",
  "id": 835072
 },
 "parents": [
  {
   "sha": "428616eccb209d673cad7023a557ce363761224c"
  }
 ],
 "html_url": "https://code.example.org/class-register/attendance/commit/55a7c8e1f73414b24ebb1e29911a3bf58cab526c"
}
```

### T194-07

**Task:** Grab José Hernández's Stock Shelf commit for the duplicate items after a barcode scan.

**Field text:** One item per scan

My USB scanner sends CR and LF separately. Both were submitting the same barcode, so one carton showed up as two. Now the second line ending is ignored.

```json
{
 "sha": "a722c562f3907b80c108b80bfeb052ee240bf06e",
 "commit": {
  "author": {
   "name": "José Hernández",
   "email": "jose.hernandez@example.net",
   "date": "2025-07-18T20:37:55Z"
  },
  "committer": {
   "name": "José Hernández",
   "email": "jose.hernandez@example.net",
   "date": "2025-07-18T20:37:55Z"
  },
  "tree": {
   "sha": "0c12ec6c33d212936583bc1bf4804fa3afb3903a"
  },
  "message": "One item per scan\n\nMy USB scanner sends CR and LF separately. Both were submitting the same barcode, so one carton showed up as two. Now the second line ending is ignored."
 },
 "author": {
  "login": "jose-hdz",
  "id": 417638
 },
 "parents": [
  {
   "sha": "d2fd7069557453861d12664d234a2e325b6fb948"
  }
 ],
 "html_url": "https://code.example.org/stock-shelf/inventory/commit/a722c562f3907b80c108b80bfeb052ee240bf06e"
}
```

### T194-08

**Task:** I'd like to see the commit that made Desk Lunch remember which pickup counter I picked.

**Field text:** Pickup counter sticks between visits 🙂

It still falls back to the first counter if the saved one is closed.

```json
{
 "sha": "e99f20161d4ae4dae6b280d54ef6d44565c6d118",
 "commit": {
  "author": {
   "name": "Ji-yeon Zhao",
   "email": "jiyeon.zhao@example.net",
   "date": "2025-08-07T12:21:05Z"
  },
  "committer": {
   "name": "Ji-yeon Zhao",
   "email": "jiyeon.zhao@example.net",
   "date": "2025-08-07T12:21:05Z"
  },
  "tree": {
   "sha": "6d024987021d6c840a741b36f24440c00903ba1e"
  },
  "message": "Pickup counter sticks between visits 🙂\n\nIt still falls back to the first counter if the saved one is closed."
 },
 "author": {
  "login": "jiyeon-zhao",
  "id": 502764
 },
 "parents": [
  {
   "sha": "8a6e9948fa51acbc4b72ca13aa1acd69c5299e04"
  }
 ],
 "html_url": "https://code.example.org/desk-lunch/orders/commit/e99f20161d4ae4dae6b280d54ef6d44565c6d118"
}
```

### T194-09

**Task:** Can you find Pooja Harris's hours update for the Visby shop in Store Hours Board?

**Field text:** Visby shop switches to winter hours on 1 Oct. Closing is 17:00 Mon–Fri and 14:00 Sat; Sunday is still closed.

```json
{
 "sha": "0b6c3e358d32c2643bc35488fa1b46e90e824eea",
 "commit": {
  "author": {
   "name": "Pooja Harris",
   "email": "pooja.harris@example.net",
   "date": "2025-09-23T07:54:30Z"
  },
  "committer": {
   "name": "Pooja Harris",
   "email": "pooja.harris@example.net",
   "date": "2025-09-23T08:00:02Z"
  },
  "tree": {
   "sha": "2a9bcbb411dd6c28eefbb2098673cd96bd1f66f4"
  },
  "message": "Visby shop switches to winter hours on 1 Oct. Closing is 17:00 Mon–Fri and 14:00 Sat; Sunday is still closed."
 },
 "author": {
  "login": "pooja-harris",
  "id": 683295
 },
 "parents": [
  {
   "sha": "3463da48825bcf399a756c77177c51843d3001d2"
  }
 ],
 "html_url": "https://code.example.org/store-hours-board/locations/commit/0b6c3e358d32c2643bc35488fa1b46e90e824eea"
}
```

### T194-10

**Task:** Pull up Lerato Melnyk's Building Desk commit about repair photos disappearing when the lift loses signal.

**Field text:** Repair photos survive a dropped connection

I lost two photos on the way down in the lift because leaving the upload screen cleared the queue. The files now stay attached to the draft until the server confirms each upload. A failed upload shows as pending instead of disappearing.

```json
{
 "sha": "642d5b84f48834ddcaa0c89af9ed4294b42c8167",
 "commit": {
  "author": {
   "name": "Lerato Melnyk",
   "email": "lerato.melnyk@example.net",
   "date": "2025-10-15T16:45:27Z"
  },
  "committer": {
   "name": "Lerato Melnyk",
   "email": "lerato.melnyk@example.net",
   "date": "2025-10-15T16:45:27Z"
  },
  "tree": {
   "sha": "956c4f3ba12558e7393561ad4a89963246d9c108"
  },
  "message": "Repair photos survive a dropped connection\n\nI lost two photos on the way down in the lift because leaving the upload screen cleared the queue. The files now stay attached to the draft until the server confirms each upload. A failed upload shows as pending instead of disappearing."
 },
 "author": {
  "login": "lerato-melnyk",
  "id": 309551
 },
 "parents": [
  {
   "sha": "1cc774a67ac6186e5dce7eb78a5c64b2ade35019"
  }
 ],
 "html_url": "https://code.example.org/building-desk/repairs/commit/642d5b84f48834ddcaa0c89af9ed4294b42c8167"
}
```

### T194-11

**Task:** Do you have the commit where Ryan Hussein sorted out the Sunday start times in Shift Counter?

**Field text:** sunday shifts use local time now, 07:00 was coming out as 06:00 after the clock change

```json
{
 "sha": "de04199670e4f23ae3863653767adb0828c377f9",
 "commit": {
  "author": {
   "name": "Ryan Hussein",
   "email": "ryan.hussein@example.net",
   "date": "2025-11-03T11:23:48Z"
  },
  "committer": {
   "name": "Ryan Hussein",
   "email": "ryan.hussein@example.net",
   "date": "2025-11-03T11:23:48Z"
  },
  "tree": {
   "sha": "b08d1cdf8a1ec3403c41e09e36ff6b9f622e1409"
  },
  "message": "sunday shifts use local time now, 07:00 was coming out as 06:00 after the clock change"
 },
 "author": {
  "login": "ryan-hussein",
  "id": 771246
 },
 "parents": [
  {
   "sha": "76d525642be44a58013242298edc188c5fd7a975"
  }
 ],
 "html_url": "https://code.example.org/shift-counter/roster/commit/de04199670e4f23ae3863653767adb0828c377f9"
}
```

## T202 fetch_build_record  (software development and code hosting; Continuous integration and delivery)

- What the tool does: Looks up a completed build with an engineer-written description of what the run covered.
- Returns a record. Main free-text field: `description`, written by build engineer

### T202-01

**Task:** Can you pull up Counterlane checkout build 418? That's the one with the receipt changes.

**Field text:** Receipt layout checks on the release branch.

```json
{
 "number": 418,
 "fullDisplayName": "Counterlane Checkout » receipt-check #418",
 "description": "Receipt layout checks on the release branch.",
 "result": "SUCCESS",
 "timestamp": 1762772400000,
 "duration": 93724,
 "url": "https://ci.counterlane.example/job/receipt-check/418/",
 "artifacts": [
  {
   "fileName": "receipt-preview.pdf",
   "displayPath": "reports/receipt-preview.pdf",
   "relativePath": "out/reports/receipt-preview.pdf"
  }
 ]
}
```

### T202-02

**Task:** What happened on build 77 of the Pécs clinic booking job?

**Field text:** Compared the new slot picker with main using the Pécs staging config. Booking and cancellation passed; the reminder test timed out after 30 seconds.

```json
{
 "number": 77,
 "fullDisplayName": "Clinicstrand Booking » pecs-staging #77",
 "description": "Compared the new slot picker with main using the Pécs staging config. Booking and cancellation passed; the reminder test timed out after 30 seconds.",
 "result": "FAILURE",
 "timestamp": 1762864200000,
 "duration": 241806,
 "url": "https://ci.clinicstrand.example/job/pecs-staging/77/",
 "artifacts": [
  {
   "fileName": "booking-tests.xml",
   "displayPath": "test-results/booking-tests.xml",
   "relativePath": "build/test-results/booking-tests.xml"
  }
 ]
}
```

### T202-03

**Task:** Find Parcelwick's Android build 1206 for me, please. I need the APK link.

**Field text:** qa apk off release/3.8.1, same config as 1205 except the photo upload fix. ran on 2 phones, both uploads went thru.

```json
{
 "number": 1206,
 "fullDisplayName": "Parcelwick Driver » android-qa #1206",
 "description": "qa apk off release/3.8.1, same config as 1205 except the photo upload fix. ran on 2 phones, both uploads went thru.",
 "result": "SUCCESS",
 "timestamp": 1762957200000,
 "duration": 356491,
 "url": "https://ci.parcelwick.example/job/android-qa/1206/",
 "artifacts": [
  {
   "fileName": "driver-3.8.1-qa.apk",
   "displayPath": "apk/driver-3.8.1-qa.apk",
   "relativePath": "app/build/outputs/apk/qa/driver-3.8.1-qa.apk"
  }
 ]
}
```

### T202-04

**Task:** Did Doorfile's rent export build 203 pass, and how long did it take?

**Field text:** November export run against 48 test leases. The €950.00 base rent and €35.00 parking charge land in separate columns now. CSV totals matched the ledger snapshot.

```json
{
 "number": 203,
 "fullDisplayName": "Doorfile Resident Portal » rent-export #203",
 "description": "November export run against 48 test leases. The €950.00 base rent and €35.00 parking charge land in separate columns now. CSV totals matched the ledger snapshot.",
 "result": "SUCCESS",
 "timestamp": 1763039100000,
 "duration": 18433,
 "url": "https://ci.doorfile.example/job/rent-export/203/",
 "artifacts": [
  {
   "fileName": "rent-export-sample.csv",
   "displayPath": "samples/rent-export-sample.csv",
   "relativePath": "output/samples/rent-export-sample.csv"
  },
  {
   "fileName": "ledger-diff.txt",
   "displayPath": "reports/ledger-diff.txt",
   "relativePath": "output/reports/ledger-diff.txt"
  }
 ]
}
```

### T202-05

**Task:** Show me the details for Bellrow's roster build #56. Was that the one that got stopped?

**Field text:** Stopped during setup. The roster fixture was from last term.

```json
{
 "number": 56,
 "fullDisplayName": "Bellrow Attendance » roster-import #56",
 "description": "Stopped during setup. The roster fixture was from last term.",
 "result": "ABORTED",
 "timestamp": 1763116200000,
 "duration": 11672,
 "url": "https://ci.bellrow.example/job/roster-import/56/",
 "artifacts": []
}
```

### T202-06

**Task:** Could you get me build 94 from Shelfwell's Lucca stock sync? I'm checking why it went yellow.

**Field text:** Lucca import finished with 3 warnings for duplicate shelf codes. Qty totals matched the previous run. Warning count is what set this to unstable.

```json
{
 "number": 94,
 "fullDisplayName": "Shelfwell Inventory » lucca-stock-sync #94",
 "description": "Lucca import finished with 3 warnings for duplicate shelf codes. Qty totals matched the previous run. Warning count is what set this to unstable.",
 "result": "UNSTABLE",
 "timestamp": 1763370300000,
 "duration": 62011,
 "url": "https://ci.shelfwell.example/job/lucca-stock-sync/94/",
 "artifacts": [
  {
   "fileName": "sync-warnings.csv",
   "displayPath": "reports/sync-warnings.csv",
   "relativePath": "run/reports/sync-warnings.csv"
  }
 ]
}
```

### T202-07

**Task:** I lost the link to Deskspan's calendar-web build 331. Mind finding it?

**Field text:** Built Rebecca Moore's room calendar branch against the current test API. Week view finally lines up at 125% zoom!

```json
{
 "number": 331,
 "fullDisplayName": "Deskspan » calendar-web #331",
 "description": "Built Rebecca Moore's room calendar branch against the current test API. Week view finally lines up at 125% zoom!",
 "result": "SUCCESS",
 "timestamp": 1763454000000,
 "duration": 129504,
 "url": "https://ci.deskspan.example/job/calendar-web/331/",
 "artifacts": [
  {
   "fileName": "week-view-125.png",
   "displayPath": "screenshots/week-view-125.png",
   "relativePath": "dist/screenshots/week-view-125.png"
  }
 ]
}
```

### T202-08

**Task:** Look up build 611 of Stopline's Budapest schedule job and tell me what files it produced.

**Field text:** Compared the Nov 18 staging feed to the Nov 11 snapshot for Budapest. Covered weekday departures and the first service after midnight. The diff has 14 time changes and no removed stops.

```json
{
 "number": 611,
 "fullDisplayName": "Stopline Commute » budapest-schedule #611",
 "description": "Compared the Nov 18 staging feed to the Nov 11 snapshot for Budapest. Covered weekday departures and the first service after midnight. The diff has 14 time changes and no removed stops.",
 "result": "SUCCESS",
 "timestamp": 1763467200000,
 "duration": 49307,
 "url": "https://ci.stopline.example/job/budapest-schedule/611/",
 "artifacts": [
  {
   "fileName": "schedule-diff.csv",
   "displayPath": "reports/schedule-diff.csv",
   "relativePath": "out/reports/schedule-diff.csv"
  },
  {
   "fileName": "validation.json",
   "displayPath": "reports/validation.json",
   "relativePath": "out/reports/validation.json"
  }
 ]
}
```

### T202-09

**Task:** What's the result for Morrowbend's refill SMS build 29?

**Field text:** rerun with the Nov 19 templates. opt-out footer still missing in the spanish verison, english passed

```json
{
 "number": 29,
 "fullDisplayName": "Morrowbend Pharmacy » refill-sms #29",
 "description": "rerun with the Nov 19 templates. opt-out footer still missing in the spanish verison, english passed",
 "result": "FAILURE",
 "timestamp": 1763547000000,
 "duration": 28119,
 "url": "https://ci.morrowbend.example/job/refill-sms/29/",
 "artifacts": [
  {
   "fileName": "template-results.html",
   "displayPath": "reports/template-results.html",
   "relativePath": "build/reports/template-results.html"
  }
 ]
}
```

### T202-10

**Task:** Open delivery-zones build #152 for Cratepath. I want to see whether it covered Iloilo City.

**Field text:** Iloilo City staging zones only. Tested 20 sample addresses with the revised ₱60 delivery fee; results matched the expected zones and fees.

```json
{
 "number": 152,
 "fullDisplayName": "Cratepath Dispatch » delivery-zones #152",
 "description": "Iloilo City staging zones only. Tested 20 sample addresses with the revised ₱60 delivery fee; results matched the expected zones and fees.",
 "result": "SUCCESS",
 "timestamp": 1763607600000,
 "duration": 76355,
 "url": "https://ci.cratepath.example/job/delivery-zones/152/",
 "artifacts": [
  {
   "fileName": "zone-checks.csv",
   "displayPath": "reports/zone-checks.csv",
   "relativePath": "output/reports/zone-checks.csv"
  }
 ]
}
```

### T202-11

**Task:** Please pull the build record for Hallstead's badge printer job, number 808. I'm after the start time and the PDF.

**Field text:** Printer smoke test on main with the 62 mm badge stock. The PDF includes the long department name and two-line visitor name cases. No clipping in either sample. — Thomas Okafor

```json
{
 "number": 808,
 "fullDisplayName": "Hallstead Reception » badge-printer #808",
 "description": "Printer smoke test on main with the 62 mm badge stock. The PDF includes the long department name and two-line visitor name cases. No clipping in either sample. — Thomas Okafor",
 "result": "SUCCESS",
 "timestamp": 1763720100000,
 "duration": 46592,
 "url": "https://ci.hallstead.example/job/badge-printer/808/",
 "artifacts": [
  {
   "fileName": "badge-samples-62mm.pdf",
   "displayPath": "print/badge-samples-62mm.pdf",
   "relativePath": "build/print/badge-samples-62mm.pdf"
  }
 ]
}
```

## T220 list_interview_scorecards  (jobs and recruiting; applicant tracking system)

- What the tool does: Looks up completed interviewer scorecards for an application.
- Returns a list. Main free-text field: `key_takeaways`, written by staff interviewer

### T220-01

**Task:** Can you pull the scorecards for application APP-2047? I'm getting ready for the dispatch hiring debrief.

**Field text:** Talked through a morning with two drivers out and 28 stops already booked. Split overdue deliveries from ones that could move to the afternoon, then called the customers whose delivery windows had changed.

```json
{
 "scorecards": [
  {
   "id": "SC-4510",
   "application_id": "APP-2047",
   "interview_id": "INT-8712",
   "interviewer": {
    "id": "ST-114",
    "display_name": "Thao Gao"
   },
   "overall_rating": 4,
   "key_takeaways": "Talked through a morning with two drivers out and 28 stops already booked. Split overdue deliveries from ones that could move to the afternoon, then called the customers whose delivery windows had changed.",
   "attributes": [
    {
     "name": "Prioritization",
     "rating": 4,
     "evidence": "Used promised delivery windows to sort stops."
    }
   ],
   "submitted_at": "2026-03-03T15:42:00Z"
  }
 ]
}
```

### T220-02

**Task:** What scorecards are in for APP-2183? That's the front desk opening at the clinic in Ibadan.

**Field text:** Solid front desk experience. Examples were relevant but fairly general.

```json
{
 "scorecards": [
  {
   "id": "SC-4621",
   "application_id": "APP-2183",
   "interview_id": "INT-8894",
   "interviewer": {
    "id": "ST-206",
    "display_name": "Emeka Pérez"
   },
   "overall_rating": 3,
   "key_takeaways": "Solid front desk experience. Examples were relevant but fairly general.",
   "attributes": [
    {
     "name": "Patient intake",
     "rating": 3
    }
   ],
   "submitted_at": "2026-03-05T10:18:00Z"
  },
  {
   "id": "SC-4630",
   "application_id": "APP-2183",
   "interview_id": "INT-8895",
   "interviewer": {
    "id": "ST-219",
    "display_name": "Ploy Ochieng"
   },
   "overall_rating": 4,
   "key_takeaways": "Kept the line moving in the role-play without saying patient details aloud.",
   "attributes": [
    {
     "name": "Discretion",
     "rating": 5
    }
   ],
   "submitted_at": "2026-03-05T13:07:00Z"
  }
 ]
}
```

### T220-03

**Task:** I have a meeting about the apartment maintenance hire in ten minutes. Show me the completed scorecards for APP-2316.

**Field text:** work order notes were vauge, no unit number or time of visit

```json
{
 "scorecards": [
  {
   "id": "SC-4782",
   "application_id": "APP-2316",
   "interview_id": "INT-9102",
   "interviewer": {
    "id": "ST-307",
    "display_name": "Karim Gutiérrez"
   },
   "overall_rating": 4,
   "key_takeaways": "Good repair triage, especially distinguishing an active leak from old water damage.",
   "attributes": [
    {
     "name": "Repair triage",
     "rating": 4
    }
   ],
   "submitted_at": "2026-03-09T09:25:00Z"
  },
  {
   "id": "SC-4793",
   "application_id": "APP-2316",
   "interview_id": "INT-9103",
   "interviewer": {
    "id": "ST-322",
    "display_name": "María Iyer"
   },
   "overall_rating": 2,
   "key_takeaways": "work order notes were vauge, no unit number or time of visit",
   "attributes": [
    {
     "name": "Documentation",
     "rating": 2
    }
   ],
   "submitted_at": "2026-03-09T11:50:00Z"
  },
  {
   "id": "SC-4810",
   "application_id": "APP-2316",
   "interview_id": "INT-9104",
   "interviewer": {
    "id": "ST-345",
    "display_name": "Keiko Schulz"
   },
   "overall_rating": 3,
   "key_takeaways": "Gave a realistic arrival window and explained how they handle a missed visit.",
   "attributes": [
    {
     "name": "Resident communication",
     "rating": 4
    }
   ],
   "submitted_at": "2026-03-10T08:06:00Z"
  }
 ]
}
```

### T220-04

**Task:** Could you bring up the interview scorecard for APP-2429, the payroll clerk application?

**Field text:** Found the $46.80 variance in the sample payroll and traced it to one shift entered twice. The worksheet was easy to follow, and they left the source export untouched.

```json
{
 "scorecards": [
  {
   "id": "SC-4924",
   "application_id": "APP-2429",
   "interview_id": "INT-9280",
   "interviewer": {
    "id": "ST-412",
    "display_name": "Magdalena Tanaka"
   },
   "overall_rating": 5,
   "key_takeaways": "Found the $46.80 variance in the sample payroll and traced it to one shift entered twice. The worksheet was easy to follow, and they left the source export untouched.",
   "attributes": [
    {
     "name": "Reconciliation",
     "rating": 5,
     "evidence": "Matched the duplicate entry by date and shift ID."
    },
    {
     "name": "Record handling",
     "rating": 5
    }
   ],
   "submitted_at": "2026-03-12T16:34:00Z"
  }
 ]
}
```

### T220-05

**Task:** Pull up both scorecards for APP-2538. That's the stockroom applicant for the Port Antonio shop.

**Field text:** Caught the carton count mismatch before signing for the delivery. Good eye!

```json
{
 "scorecards": [
  {
   "id": "SC-5078",
   "application_id": "APP-2538",
   "interview_id": "INT-9451",
   "interviewer": {
    "id": "ST-507",
    "display_name": "Ming Kimura"
   },
   "overall_rating": 4,
   "key_takeaways": "Caught the carton count mismatch before signing for the delivery. Good eye!",
   "attributes": [
    {
     "name": "Receiving accuracy",
     "rating": 5
    }
   ],
   "submitted_at": "2026-03-16T15:12:00Z"
  },
  {
   "id": "SC-5091",
   "application_id": "APP-2538",
   "interview_id": "INT-9452",
   "interviewer": {
    "id": "ST-518",
    "display_name": "Zanele Ito"
   },
   "overall_rating": 3,
   "key_takeaways": "Has done weekly shelf counts. No experience closing out inventory at month end.",
   "attributes": [
    {
     "name": "Inventory control",
     "rating": 3
    }
   ],
   "submitted_at": "2026-03-16T18:46:00Z"
  }
 ]
}
```

### T220-06

**Task:** Can I see the completed interview feedback for APP-2610? It's the school office coordinator role.

**Field text:** In the pickup scenario, they checked the approved contact list before discussing dismissal. They also mentioned logging the call so the afternoon receptionist would know what had already been agreed.

```json
{
 "scorecards": [
  {
   "id": "SC-5203",
   "application_id": "APP-2610",
   "interview_id": "INT-9617",
   "interviewer": {
    "id": "ST-604",
    "display_name": "Deepak Chowdhury"
   },
   "overall_rating": 4,
   "key_takeaways": "In the pickup scenario, they checked the approved contact list before discussing dismissal. They also mentioned logging the call so the afternoon receptionist would know what had already been agreed.",
   "attributes": [
    {
     "name": "Office procedures",
     "rating": 4,
     "evidence": "Explained how they verify pickup authorization."
    }
   ],
   "submitted_at": "2026-03-19T14:20:00Z"
  }
 ]
}
```

### T220-07

**Task:** Show me all the interview scorecards that have been submitted for APP-2735, the billing support hire in Havana.

**Field text:** Clear on refunds, less sure about partial credits.

```json
{
 "scorecards": [
  {
   "id": "SC-5340",
   "application_id": "APP-2735",
   "interview_id": "INT-9786",
   "interviewer": {
    "id": "ST-688",
    "display_name": "Marco Rivera"
   },
   "overall_rating": 3,
   "key_takeaways": "Clear on refunds, less sure about partial credits.",
   "attributes": [
    {
     "name": "Billing policy",
     "rating": 3
    }
   ],
   "submitted_at": "2026-03-23T14:02:00Z"
  },
  {
   "id": "SC-5348",
   "application_id": "APP-2735",
   "interview_id": "INT-9787",
   "interviewer": {
    "id": "ST-691",
    "display_name": "Ji-yeon Yamamoto"
   },
   "overall_rating": 4,
   "key_takeaways": "Wrote a short reply that explained the two charges without using internal billing terms.",
   "attributes": [
    {
     "name": "Written communication",
     "rating": 4
    }
   ],
   "submitted_at": "2026-03-23T16:28:00Z"
  },
  {
   "id": "SC-5361",
   "application_id": "APP-2735",
   "interview_id": "INT-9788",
   "interviewer": {
    "id": "ST-412",
    "display_name": "Magdalena Tanaka"
   },
   "overall_rating": 4,
   "key_takeaways": "Matched all five receipts to the right invoices.",
   "attributes": [
    {
     "name": "Payment matching",
     "rating": 4
    }
   ],
   "submitted_at": "2026-03-24T09:13:00Z"
  }
 ]
}
```

### T220-08

**Task:** Open the scorecard for APP-2852, please. That's the person who interviewed for the evening desk shift in Jeddah.

**Field text:** Calm on the phone, took down the right details. Handoff was a bit thin.

```json
{
 "scorecards": [
  {
   "id": "SC-5489",
   "application_id": "APP-2852",
   "interview_id": "INT-9931",
   "interviewer": {
    "id": "ST-345",
    "display_name": "Keiko Schulz"
   },
   "overall_rating": 3,
   "key_takeaways": "Calm on the phone, took down the right details. Handoff was a bit thin.",
   "attributes": [
    {
     "name": "Phone manner",
     "rating": 4
    },
    {
     "name": "Shift handoff",
     "rating": 2,
     "evidence": "Left out the callback deadline."
    }
   ],
   "submitted_at": "2026-03-26T18:33:00Z"
  }
 ]
}
```

### T220-09

**Task:** Could you find the scorecards for APP-2964? I'm reviewing the route planner interviews for Abidjan.

**Field text:** Built 3 workable routes, caught the 11:30 cutoff on the clinic stop. ETA notes were easy to read.

```json
{
 "scorecards": [
  {
   "id": "SC-5602",
   "application_id": "APP-2964",
   "interview_id": "INT-10082",
   "interviewer": {
    "id": "ST-114",
    "display_name": "Thao Gao"
   },
   "overall_rating": 4,
   "key_takeaways": "Built 3 workable routes, caught the 11:30 cutoff on the clinic stop. ETA notes were easy to read.",
   "attributes": [
    {
     "name": "Route planning",
     "rating": 4
    }
   ],
   "submitted_at": "2026-03-30T10:55:00Z"
  },
  {
   "id": "SC-5611",
   "application_id": "APP-2964",
   "interview_id": "INT-10083",
   "interviewer": {
    "id": "ST-219",
    "display_name": "Ploy Ochieng"
   },
   "overall_rating": 3,
   "key_takeaways": "Adjusted the schedule quickly when a van dropped out, but had two drivers ending after their shifts.",
   "attributes": [
    {
     "name": "Contingency planning",
     "rating": 3
    }
   ],
   "submitted_at": "2026-03-30T13:19:00Z"
  }
 ]
}
```

### T220-10

**Task:** I can't find the cashier interview scorecard for APP-3088. Can you pull it up?

**Field text:** Accurate change on all three transactions. Needed a second look at the return receipt.

```json
{
 "scorecards": [
  {
   "id": "SC-5746",
   "application_id": "APP-3088",
   "interview_id": "INT-10245",
   "interviewer": {
    "id": "ST-518",
    "display_name": "Zanele Ito"
   },
   "overall_rating": 3,
   "key_takeaways": "Accurate change on all three transactions. Needed a second look at the return receipt.",
   "attributes": [
    {
     "name": "Cash handling",
     "rating": 4
    },
    {
     "name": "Returns",
     "rating": 2,
     "evidence": "Initially missed the final-sale line."
    }
   ],
   "submitted_at": "2026-04-02T12:44:00Z"
  }
 ]
}
```

### T220-11

**Task:** Before we wrap up the purchasing assistant search, I'd like to see every completed scorecard for APP-3172.

**Field text:** Noticed the lowest quote excluded delivery and worked out the total for each supplier. Their comparison also flagged that one supplier couldn't deliver until April 17.

```json
{
 "scorecards": [
  {
   "id": "SC-5871",
   "application_id": "APP-3172",
   "interview_id": "INT-10405",
   "interviewer": {
    "id": "ST-322",
    "display_name": "María Iyer"
   },
   "overall_rating": 5,
   "key_takeaways": "Noticed the lowest quote excluded delivery and worked out the total for each supplier. Their comparison also flagged that one supplier couldn't deliver until April 17.",
   "attributes": [
    {
     "name": "Quote comparison",
     "rating": 5
    }
   ],
   "submitted_at": "2026-04-06T14:05:00Z"
  },
  {
   "id": "SC-5880",
   "application_id": "APP-3172",
   "interview_id": "INT-10406",
   "interviewer": {
    "id": "ST-507",
    "display_name": "Ming Kimura"
   },
   "overall_rating": 4,
   "key_takeaways": "Kept vendor emails brief and recorded the revised lead time in the order log.",
   "attributes": [
    {
     "name": "Supplier communication",
     "rating": 4
    }
   ],
   "submitted_at": "2026-04-06T16:17:00Z"
  }
 ]
}
```

## T266 get_lecture_notes  (education and online courses; open courseware library)

- What the tool does: Looks up a published section of lecture notes for an open course.
- Returns a record. Main free-text field: `body`, written by the course instructor or teaching staff

### T266-01

**Task:** Can you pull up the Intro Stats notes on why the median is better for describing rent?

**Field text:** In the Dunedin apartment sample, median weekly rent is NZ$510 and mean weekly rent is NZ$563. A few expensive listings pull the mean upward. The median is the middle of the ordered list and is less sensitive to those listings.

```json
{
 "id": "stat101-w03-s02",
 "course_id": "stat101-intro",
 "title": "Median and Mean Rent",
 "body": "In the Dunedin apartment sample, median weekly rent is NZ$510 and mean weekly rent is NZ$563. A few expensive listings pull the mean upward. The median is the middle of the ordered list and is less sensitive to those listings.",
 "resource_url": "https://learn.harbourseed.example/courses/stat101/notes/median-rent"
}
```

### T266-02

**Task:** I missed the spreadsheet class. Where are the notes on locking a cell reference?

**Field text:** A reference such as $B$2 stays fixed when a formula is copied to another cell.

```json
{
 "id": "ss110-u02-p04",
 "course_id": "ss110-spreadsheet-basics",
 "title": "Absolute Cell References",
 "body": "A reference such as $B$2 stays fixed when a formula is copied to another cell.",
 "resource_url": "https://courses.pencildesk.example/ss110/notes/absolute-references"
}
```

### T266-03

**Task:** Find me the economics lecture section that explains opportunity cost with a commuting example.

**Field text:** In our Seoul example, Emma Villanueva takes the subway rather than the bus so she can get home 20 minutes earlier. If the bus was her next-best option, the opportunity cost of taking the subway is the benefit she would have received from the bus trip, including the lower fare.

```json
{
 "id": "econ100-w01-s05",
 "course_id": "econ100-everyday-economics",
 "title": "Opportunity Cost and the Commute",
 "body": "In our Seoul example, Emma Villanueva takes the subway rather than the bus so she can get home 20 minutes earlier. If the bus was her next-best option, the opportunity cost of taking the subway is the benefit she would have received from the bus trip, including the lower fare.",
 "resource_url": "https://open.fieldline.example/econ100/week-01/commute"
}
```

### T266-04

**Task:** Could you get me the photography notes on why office lights look yellow in phone pictures?

**Field text:** warm office lights can give a white wall a yellow cast. auto white balance usually reduces it, but can leave some colour if daylight is coming in too.

```json
{
 "id": "photo105-l04-s01",
 "course_id": "photo105-phone-photography",
 "title": "White Balance Under Office Lighting",
 "body": "warm office lights can give a white wall a yellow cast. auto white balance usually reduces it, but can leave some colour if daylight is coming in too.",
 "resource_url": "https://classes.framedesk.example/photo105/notes/office-lighting"
}
```

### T266-05

**Task:** I need the bookkeeping notes that explain why a sale can show up before the money comes in.

**Field text:** South Row Print delivered $480 in brochures on 6 May and received payment on 3 June. Under accrual accounting, the shop records the revenue in May. The unpaid amount sits in accounts receivable until the customer pays.

```json
{
 "id": "bk120-u04-s03",
 "course_id": "bk120-small-business-bookkeeping",
 "title": "Revenue Before Payment",
 "body": "South Row Print delivered $480 in brochures on 6 May and received payment on 3 June. Under accrual accounting, the shop records the revenue in May. The unpaid amount sits in accounts receivable until the customer pays.",
 "resource_url": "https://study.ledgerpath.example/bk120/unit-04/revenue-before-payment"
}
```

### T266-06

**Task:** What were the geography notes on why the school entrance looked like it was on the wrong street?

**Field text:** The school marker in the Kingston map sits at the centroid of the building footprint. It marks the centre of the shape, not the entrance. That accounts for the difference between the marker and the gate on the next street.

```json
{
 "id": "geo115-l06-s02",
 "course_id": "geo115-maps-and-daily-life",
 "title": "Building Centroids and Entrances",
 "body": "The school marker in the Kingston map sits at the centroid of the building footprint. It marks the centre of the shape, not the entrance. That accounts for the difference between the marker and the gate on the next street.",
 "resource_url": "https://open.blocksurvey.example/geo115/notes/building-centroids"
}
```

### T266-07

**Task:** Grab the operations class notes about the clinic queue, please. I'm looking for the bit about the lunch rush.

**Field text:** From noon to 12:30, 19 patients arrived at the Galle clinic and reception checked in 12. The line grew even though the desk had been quiet all morning. The daily average doesn't show that half-hour peak.

```json
{
 "id": "ops130-w05-s04",
 "course_id": "ops130-service-operations",
 "title": "Arrival Peaks at the Clinic",
 "body": "From noon to 12:30, 19 patients arrived at the Galle clinic and reception checked in 12. The line grew even though the desk had been quiet all morning. The daily average doesn't show that half-hour peak.",
 "resource_url": "https://learning.counterline.example/ops130/week-05/arrival-peaks"
}
```

### T266-08

**Task:** Can I see the work psychology notes on why it's hard to get back into something after a notification?

**Field text:** Resumption lag is the time it takes to get back to a task after an interruption. The notification may last a second; rebuilding an idea of where you were can take longer.

```json
{
 "id": "psy140-l08-s01",
 "course_id": "psy140-psychology-at-work",
 "title": "Resumption Lag After an Interruption",
 "body": "Resumption lag is the time it takes to get back to a task after an interruption. The notification may last a second; rebuilding an idea of where you were can take longer.",
 "resource_url": "https://courses.workstudy.example/psy140/notes/resumption-lag"
}
```

### T266-09

**Task:** Could you find the apartment acoustics lecture notes about footsteps upstairs?

**Field text:** Footsteps are a common source of impact noise. The foot striking the floor makes the structure vibrate, and the ceiling below radiates some of that vibration as audible sound.

```json
{
 "id": "ac102-u03-s01",
 "course_id": "ac102-building-acoustics",
 "title": "Impact Noise Between Floors",
 "body": "Footsteps are a common source of impact noise. The foot striking the floor makes the structure vibrate, and the ceiling below radiates some of that vibration as audible sound.",
 "resource_url": "https://learn.roomworks.example/ac102/unit-03/impact-noise"
}
```

### T266-10

**Task:** Find the notes from the retail math class on what happens when a price drops 20% and then goes up 20%.

**Field text:** A $50 shelf price drops 20% to $40. A 20% increase on $40 is only $8, so the final price is $48. Same percent, different base!

```json
{
 "id": "rm100-w02-s06",
 "course_id": "rm100-retail-math",
 "title": "Successive Percentage Changes",
 "body": "A $50 shelf price drops 20% to $40. A 20% increase on $40 is only $8, so the final price is $48. Same percent, different base!",
 "resource_url": "https://classes.shelfmark.example/rm100/week-02/percent-changes"
}
```

### T266-11

**Task:** I'm looking for the linguistics notes on the pause between turns in a phone call. Can you pull those up?

**Field text:** A turn gap is the silence between one speaker finishing and the next starting. On a call, transmission delay can make each person hear a slightly different gap. Both speakers can therefore think they've left enough time for the other person to start.

```json
{
 "id": "ling125-l07-s02",
 "course_id": "ling125-language-in-use",
 "title": "Turn Gaps in Phone Calls",
 "body": "A turn gap is the silence between one speaker finishing and the next starting. On a call, transmission delay can make each person hear a slightly different gap. Both speakers can therefore think they've left enough time for the other person to start.",
 "resource_url": "https://open.speechroom.example/ling125/notes/phone-turn-gaps"
}
```

## T275 list_call_utterances  (customer support and help desks; contact center telephony)

- What the tool does: Lists complete customer utterances describing an issue in the transcript of a connected support call.
- Returns a list. Main free-text field: `Content`, written by customer speaking to an agent

### T275-01

**Task:** Pull up what Imran Adeyemi said on the call about being billed twice.

**Field text:** My card shows two charges for $48.60 from Northline Laundry. They're both marked posted, not pending.

```json
{
 "Utterances": [
  {
   "Id": "turn-014",
   "ParticipantId": "cust-5821",
   "ParticipantRole": "CUSTOMER",
   "Content": "My card shows two charges for $48.60 from Northline Laundry. They're both marked posted, not pending.",
   "BeginOffsetMillis": 24310,
   "EndOffsetMillis": 32380
  }
 ]
}
```

### T275-02

**Task:** Can I see Su-jin Nwosu's side of the call about the Hobart delivery?

**Field text:** The photo shows a blue door. Mine's grey.

```json
{
 "Utterances": [
  {
   "Id": "turn-008",
   "ParticipantId": "cust-3074",
   "ParticipantRole": "CUSTOMER",
   "Content": "The photo shows a blue door. Mine's grey.",
   "BeginOffsetMillis": 16940,
   "EndOffsetMillis": 20280
  },
  {
   "Id": "turn-016",
   "ParticipantId": "cust-3074",
   "ParticipantRole": "CUSTOMER",
   "Content": "I went down to the lobby around six and checked the parcel shelf. There wasn't anything with my unit number on it.",
   "BeginOffsetMillis": 41820,
   "EndOffsetMillis": 50650
  }
 ]
}
```

### T275-03

**Task:** Show me what the caller said about the elevator outage.

**Field text:** The door opens on the ground floor but none of the buttons inside light up.

```json
{
 "Utterances": [
  {
   "Id": "turn-006",
   "ParticipantId": "cust-4918",
   "ParticipantRole": "CUSTOMER",
   "Content": "The lift in block C is out again.",
   "BeginOffsetMillis": 11850,
   "EndOffsetMillis": 14620
  },
  {
   "Id": "turn-012",
   "ParticipantId": "cust-4918",
   "ParticipantRole": "CUSTOMER",
   "Content": "The door opens on the ground floor but none of the buttons inside light up.",
   "BeginOffsetMillis": 28040,
   "EndOffsetMillis": 34010
  },
  {
   "Id": "turn-020",
   "ParticipantId": "cust-4918",
   "ParticipantRole": "CUSTOMER",
   "Content": "It was working when I left at seven. I noticed it when I got home just after five.",
   "BeginOffsetMillis": 56780,
   "EndOffsetMillis": 63510
  }
 ]
}
```

### T275-04

**Task:** Find Divya López's remarks from the call about the unreadable clinic invoice.

**Field text:** The PDF from Cedar Lane Clinic opens fine, but the second page is just a grey box. That's the page with the breakdown of what I paid at the desk on March 12.

```json
{
 "Utterances": [
  {
   "Id": "turn-011",
   "ParticipantId": "cust-6652",
   "ParticipantRole": "CUSTOMER",
   "Content": "The PDF from Cedar Lane Clinic opens fine, but the second page is just a grey box. That's the page with the breakdown of what I paid at the desk on March 12.",
   "BeginOffsetMillis": 30420,
   "EndOffsetMillis": 43220
  }
 ]
}
```

### T275-05

**Task:** What did Marco Chen say he was seeing on his phone after the SIM swap?

**Field text:** its been on sos only since i put the new sim in this morning

```json
{
 "Utterances": [
  {
   "Id": "turn-009",
   "ParticipantId": "cust-8403",
   "ParticipantRole": "CUSTOMER",
   "Content": "its been on sos only since i put the new sim in this morning",
   "BeginOffsetMillis": 22680,
   "EndOffsetMillis": 27320
  },
  {
   "Id": "turn-017",
   "ParticipantId": "cust-8403",
   "ParticipantRole": "CUSTOMER",
   "Content": "Texts aren't coming thru either, even with wifi on.",
   "BeginOffsetMillis": 51170,
   "EndOffsetMillis": 54880
  }
 ]
}
```

### T275-06

**Task:** I'd like to see what Anita Ngo actually said about the school lunch balance.

**Field text:** The receipt came through right away, but the balance in the parent portal still says $1.15.

```json
{
 "Utterances": [
  {
   "Id": "turn-007",
   "ParticipantId": "cust-2167",
   "ParticipantRole": "CUSTOMER",
   "Content": "I put $25 on the lunch account Sunday night.",
   "BeginOffsetMillis": 14310,
   "EndOffsetMillis": 17580
  },
  {
   "Id": "turn-013",
   "ParticipantId": "cust-2167",
   "ParticipantRole": "CUSTOMER",
   "Content": "The receipt came through right away, but the balance in the parent portal still says $1.15.",
   "BeginOffsetMillis": 31570,
   "EndOffsetMillis": 38040
  },
  {
   "Id": "turn-022",
   "ParticipantId": "cust-2167",
   "ParticipantRole": "CUSTOMER",
   "Content": "Yesterday's lunch isn't on the activity page either.",
   "BeginOffsetMillis": 67410,
   "EndOffsetMillis": 70650
  }
 ]
}
```

### T275-07

**Task:** Give me the caller's wording from the call about the chair that arrived damaged.

**Field text:** The back leg is cracked right through, and I only opened the box ten minutes ago!

```json
{
 "Utterances": [
  {
   "Id": "turn-005",
   "ParticipantId": "cust-9536",
   "ParticipantRole": "CUSTOMER",
   "Content": "The back leg is cracked right through, and I only opened the box ten minutes ago!",
   "BeginOffsetMillis": 9540,
   "EndOffsetMillis": 15600
  }
 ]
}
```

### T275-08

**Task:** Bring up Sofía Dang's comments from the Medellín call about her parking pass.

**Field text:** I ended up paying 12,000 pesos at the exit.

```json
{
 "Utterances": [
  {
   "Id": "turn-010",
   "ParticipantId": "cust-7245",
   "ParticipantRole": "CUSTOMER",
   "Content": "My May pass showed as active on my phone, but the reader at the garage flashed red both times.",
   "BeginOffsetMillis": 26910,
   "EndOffsetMillis": 34270
  },
  {
   "Id": "turn-019",
   "ParticipantId": "cust-7245",
   "ParticipantRole": "CUSTOMER",
   "Content": "I ended up paying 12,000 pesos at the exit.",
   "BeginOffsetMillis": 58720,
   "EndOffsetMillis": 62400
  }
 ]
}
```

### T275-09

**Task:** Show me what the caller said about the internet dropping during work.

**Field text:** It drops for maybe 30 seconds at a time. I still have full bars on the laptop, but the VPN disconnects and the meeting freezes. It happened three times between nine and ten today.

```json
{
 "Utterances": [
  {
   "Id": "turn-012",
   "ParticipantId": "cust-1389",
   "ParticipantRole": "CUSTOMER",
   "Content": "It drops for maybe 30 seconds at a time. I still have full bars on the laptop, but the VPN disconnects and the meeting freezes. It happened three times between nine and ten today.",
   "BeginOffsetMillis": 32890,
   "EndOffsetMillis": 46730
  }
 ]
}
```

### T275-10

**Task:** Can you show me Manuel Wilson's side of the call about the missing bus ticket?

**Field text:** The booking is in my account but the barcode is blank.

```json
{
 "Utterances": [
  {
   "Id": "turn-006",
   "ParticipantId": "cust-3690",
   "ParticipantRole": "CUSTOMER",
   "Content": "I bought the 6:40 ticket last night.",
   "BeginOffsetMillis": 12740,
   "EndOffsetMillis": 15390
  },
  {
   "Id": "turn-014",
   "ParticipantId": "cust-3690",
   "ParticipantRole": "CUSTOMER",
   "Content": "The booking is in my account but the barcode is blank.",
   "BeginOffsetMillis": 35520,
   "EndOffsetMillis": 39490
  },
  {
   "Id": "turn-023",
   "ParticipantId": "cust-3690",
   "ParticipantRole": "CUSTOMER",
   "Content": "Same thing in the email, just a white square under the seat number.",
   "BeginOffsetMillis": 74310,
   "EndOffsetMillis": 79160
  }
 ]
}
```

### T275-11

**Task:** Pull up Amanda Onyango's complaint from the call about the grocery pickup.

**Field text:** The yoghurt and the two packs of mince are both on the reciept.

```json
{
 "Utterances": [
  {
   "Id": "turn-008",
   "ParticipantId": "cust-6028",
   "ParticipantRole": "CUSTOMER",
   "Content": "I picked up order 6417 from Grove Basket at 5:20. There were three bags in the boot, but the chilled stuff wasn't in any of them.",
   "BeginOffsetMillis": 18480,
   "EndOffsetMillis": 28410
  },
  {
   "Id": "turn-015",
   "ParticipantId": "cust-6028",
   "ParticipantRole": "CUSTOMER",
   "Content": "The yoghurt and the two packs of mince are both on the reciept.",
   "BeginOffsetMillis": 45830,
   "EndOffsetMillis": 50520
  }
 ]
}
```

## T391 fetch_news_article  (web search and web pages; online news publisher)

- What the tool does: Retrieves the full text and publication metadata of a news report at a known URL.
- Returns a record. Main free-text field: `articleBody`, written by a newsroom reporter

### T391-01

**Task:** Could you pull up this story about the bus stop moving in Graz? https://grazdesk.example/transport/stop-move

**Field text:** The westbound Route 6 stop moved 80 metres on Monday while crews repair a drain. Eastbound buses are stopping as usual.

```json
{
 "url": "https://grazdesk.example/transport/stop-move",
 "headline": "Route 6 stop moves for road repairs",
 "description": "The temporary stop is 80 metres from the usual shelter.",
 "articleBody": "The westbound Route 6 stop moved 80 metres on Monday while crews repair a drain. Eastbound buses are stopping as usual.",
 "author": [
  {
   "name": "Rebecca Schulz",
   "url": "https://grazdesk.example/staff/rebecca-schulz"
  }
 ],
 "datePublished": "2026-03-16T08:10:00+01:00",
 "dateModified": "2026-03-16T09:24:00+01:00",
 "articleSection": "Transport",
 "image": {
  "contentUrl": "https://grazdesk.example/images/route-6.webp",
  "caption": "The temporary Route 6 stop in Graz on Monday."
 }
}
```

### T391-02

**Task:** I missed the write-up on the Saturday clinic hours in Galle. Here’s the link: https://galleledger.example/health/saturday-clinic

**Field text:** Bayview Clinic will offer blood tests from 8 a.m. to noon on Saturdays starting June 13. The clinic has set aside 16 appointments for the first weekend. Until now, routine blood draws were available only on weekdays.

```json
{
 "url": "https://galleledger.example/health/saturday-clinic",
 "headline": "Clinic adds Saturday blood tests",
 "description": "The Galle clinic says weekday appointments often fill a week ahead.",
 "articleBody": "Bayview Clinic will offer blood tests from 8 a.m. to noon on Saturdays starting June 13. The clinic has set aside 16 appointments for the first weekend. Until now, routine blood draws were available only on weekdays.",
 "author": [
  {
   "name": "Mohammed Han",
   "url": "https://galleledger.example/reporters/mohammed-han"
  }
 ],
 "datePublished": "2026-06-08T10:30:00+05:30",
 "dateModified": "2026-06-08T12:05:00+05:30",
 "articleSection": "Health",
 "image": {
  "contentUrl": "https://galleledger.example/photos/bayview-reception.jpg",
  "caption": "The reception desk at Bayview Clinic."
 }
}
```

### T391-03

**Task:** Open this Bergen grocery story for me: https://bergenbrief.example/business/grocery-reopening

**Field text:** The shop reopened at noon Thursday.

```json
{
 "url": "https://bergenbrief.example/business/grocery-reopening",
 "headline": "Corner Basket reopens after pipe leak",
 "description": "The grocery shop was closed for two days.",
 "articleBody": "The shop reopened at noon Thursday.",
 "author": [
  {
   "name": "Chao Morozov",
   "url": "https://bergenbrief.example/people/chao-morozov"
  }
 ],
 "datePublished": "2026-04-23T12:35:00+02:00",
 "dateModified": "2026-04-23T12:35:00+02:00",
 "articleSection": "Business",
 "image": {
  "contentUrl": "https://bergenbrief.example/media/corner-basket.jpg",
  "caption": "Customers outside Corner Basket in Bergen."
 }
}
```

### T391-04

**Task:** What did the paper say about those new parcel lockers? https://lapazreport.example/city/parcel-lockers

**Field text:** Stepdoor Delivery installed 24 lockers across two apartment buildings this week. A delivery to a locker costs Bs 5, the same as delivery to a flat. The company says the three-month trial will measure how often parcels go uncollected for more than 48 hours.

```json
{
 "url": "https://lapazreport.example/city/parcel-lockers",
 "headline": "Parcel lockers open in two apartment blocks",
 "description": "The pilot covers 140 flats in La Paz.",
 "articleBody": "Stepdoor Delivery installed 24 lockers across two apartment buildings this week. A delivery to a locker costs Bs 5, the same as delivery to a flat. The company says the three-month trial will measure how often parcels go uncollected for more than 48 hours.",
 "author": [
  {
   "name": "Sabine Mansour",
   "url": "https://lapazreport.example/byline/sabine-mansour"
  }
 ],
 "datePublished": "2026-05-13T16:20:00-04:00",
 "dateModified": "2026-05-14T08:05:00-04:00",
 "articleSection": "City",
 "image": {
  "contentUrl": "https://lapazreport.example/assets/locker-bank.jpg",
  "caption": "A bank of parcel lockers in one of the apartment lobbies."
 }
}
```

### T391-05

**Task:** Can you find out how long that water outage lasted from this article? https://madababulletin.example/local/water-restored

**Field text:** Water came back just before 4 pm, about six hours after it went off. the building manager said a valve in the basement had failed.

```json
{
 "url": "https://madababulletin.example/local/water-restored",
 "headline": "Water service restored to apartment block",
 "description": "A faulty valve cut service to 36 flats on Tuesday.",
 "articleBody": "Water came back just before 4 pm, about six hours after it went off. the building manager said a valve in the basement had failed.",
 "author": [
  {
   "name": "Youssef White",
   "url": "https://madababulletin.example/staff/youssef-white"
  }
 ],
 "datePublished": "2026-05-19T16:22:00+03:00",
 "dateModified": "2026-05-19T16:22:00+03:00",
 "articleSection": "Local",
 "image": {
  "contentUrl": "https://madababulletin.example/img/basement-valve.jpg",
  "caption": "The replacement valve in the building's basement."
 }
}
```

### T391-06

**Task:** Is the cheaper screen repair price for all phones or just some? It was in this piece: https://grazdesk.example/business/screen-repair-prices

**Field text:** Deskline Repairs has dropped the price of a screen replacement from €89 to €65 for six older phone models. Newer models are still priced individually. The shop says it can offer the lower rate because it now stocks the six screens in bulk.

```json
{
 "url": "https://grazdesk.example/business/screen-repair-prices",
 "headline": "Repair shop cuts price on older phone screens",
 "description": "The new flat rate covers six older models.",
 "articleBody": "Deskline Repairs has dropped the price of a screen replacement from €89 to €65 for six older phone models. Newer models are still priced individually. The shop says it can offer the lower rate because it now stocks the six screens in bulk.",
 "author": [
  {
   "name": "Sota Gómez",
   "url": "https://grazdesk.example/staff/sota-gomez"
  }
 ],
 "datePublished": "2026-07-08T11:45:00+02:00",
 "dateModified": "2026-07-08T14:20:00+02:00",
 "articleSection": "Business",
 "image": {
  "contentUrl": "https://grazdesk.example/images/repair-counter.webp",
  "caption": "Replacement screens at the Deskline Repairs counter."
 }
}
```

### T391-07

**Task:** I'd like to read the report about the school lunch trial in Galle: https://galleledger.example/education/lunch-trial

**Field text:** Lunch started 15 minutes earlier for Year 6 on Monday. Staff counted 18 pupils in the queue at its busiest, down from about 40 last week.

```json
{
 "url": "https://galleledger.example/education/lunch-trial",
 "headline": "School tests staggered lunch breaks",
 "description": "Two grades are eating at different times during a one-week trial.",
 "articleBody": "Lunch started 15 minutes earlier for Year 6 on Monday. Staff counted 18 pupils in the queue at its busiest, down from about 40 last week.",
 "author": [
  {
   "name": "Yaa Saito",
   "url": "https://galleledger.example/reporters/yaa-saito"
  }
 ],
 "datePublished": "2026-08-17T15:10:00+05:30",
 "dateModified": "2026-08-18T08:40:00+05:30",
 "articleSection": "Education",
 "image": {
  "contentUrl": "https://galleledger.example/photos/lunch-counter.jpg",
  "caption": "The school lunch counter before the first sitting."
 }
}
```

### T391-08

**Task:** Can you check this write-up about the bike cage at the offices in Bergen? https://bergenbrief.example/work/bike-parking

**Field text:** The bike cage opened Wednesday and was full by 9 a.m. Building staff counted another seven bikes at the outdoor racks. Access is included in the rent, but the building manager said there is no room for a second cage.

```json
{
 "url": "https://bergenbrief.example/work/bike-parking",
 "headline": "Office tenants get covered bike parking",
 "description": "A former storage bay now has room for 32 bikes.",
 "articleBody": "The bike cage opened Wednesday and was full by 9 a.m. Building staff counted another seven bikes at the outdoor racks. Access is included in the rent, but the building manager said there is no room for a second cage.",
 "author": [
  {
   "name": "Michel Yamada",
   "url": "https://bergenbrief.example/people/michel-yamada"
  }
 ],
 "datePublished": "2026-09-02T13:05:00+02:00",
 "dateModified": "2026-09-02T15:15:00+02:00",
 "articleSection": "Work",
 "image": {
  "contentUrl": "https://bergenbrief.example/media/bike-cage.jpg",
  "caption": "Bikes parked in the converted storage bay."
 }
}
```

### T391-09

**Task:** What happened to the laundry pickup service in La Paz? This is the article I saw: https://lapazreport.example/business/laundry-pickup

**Field text:** Block Laundry ended its 7 p.m. pickup on Friday. The owner said the van was averaging just three stops a night.

```json
{
 "url": "https://lapazreport.example/business/laundry-pickup",
 "headline": "Laundry drops its evening pickup run",
 "description": "Daytime collections remain available on weekdays.",
 "articleBody": "Block Laundry ended its 7 p.m. pickup on Friday. The owner said the van was averaging just three stops a night.",
 "author": [
  {
   "name": "Anil Melnyk",
   "url": "https://lapazreport.example/byline/anil-melnyk"
  }
 ],
 "datePublished": "2026-04-13T09:15:00-04:00",
 "dateModified": "2026-04-13T10:50:00-04:00",
 "articleSection": "Business",
 "image": {
  "contentUrl": "https://lapazreport.example/assets/laundry-van.jpg",
  "caption": "The Block Laundry van outside the shop in La Paz."
 }
}
```

### T391-10

**Task:** Show me the story on the new supermarket checkout in Madaba. https://madababulletin.example/shops/checkout-lane

**Field text:** Everyday Pantry opened a cash-only till on Sunday after a week of long queues at its two staffed checkouts. The new lane is open from 4 to 8 p.m. The other tills still take cash and cards.

```json
{
 "url": "https://madababulletin.example/shops/checkout-lane",
 "headline": "Supermarket adds a cash-only lane",
 "description": "The till will operate during the late afternoon rush.",
 "articleBody": "Everyday Pantry opened a cash-only till on Sunday after a week of long queues at its two staffed checkouts. The new lane is open from 4 to 8 p.m. The other tills still take cash and cards.",
 "author": [
  {
   "name": "Claire Fedorov",
   "url": "https://madababulletin.example/staff/claire-fedorov"
  }
 ],
 "datePublished": "2026-07-20T10:05:00+03:00",
 "dateModified": "2026-07-20T10:38:00+03:00",
 "articleSection": "Shops",
 "image": {
  "contentUrl": "https://madababulletin.example/img/checkout-three.jpg",
  "caption": "The third staffed checkout at Everyday Pantry."
 }
}
```

### T391-11

**Task:** Could you grab the piece on the lift repairs from here? https://grazdesk.example/housing/lift-repairs

**Field text:** The replacement part didnt arrive Wednesday. The contractor now expects the lift to be back in service on Friday.

```json
{
 "url": "https://grazdesk.example/housing/lift-repairs",
 "headline": "Lift repairs delayed at Graz apartment building",
 "description": "The building's only lift has been out of use since Monday.",
 "articleBody": "The replacement part didnt arrive Wednesday. The contractor now expects the lift to be back in service on Friday.",
 "author": [
  {
   "name": "Andrei Yang",
   "url": "https://grazdesk.example/staff/andrei-yang"
  }
 ],
 "datePublished": "2026-10-14T17:40:00+02:00",
 "dateModified": "2026-10-14T18:08:00+02:00",
 "articleSection": "Housing",
 "image": {
  "contentUrl": "https://grazdesk.example/images/lift-lobby.webp",
  "caption": "The ground-floor lift doors on Wednesday afternoon."
 }
}
```

## T395 list_article_discussions  (web search and web pages; collaborative web encyclopedia)

- What the tool does: Lists talk-page comments in which volunteer editors describe source discrepancies or past edits to an article.
- Returns a list. Main free-text field: `body`, written by a volunteer encyclopedia editor

### T395-01

**Task:** Can you pull up the talk page comments about when the North Desk coworking space in Sibiu opened?

**Field text:** The January date was for the first tenants. The local paper covered the public opening on 3 March.

```json
{
 "comments": [
  {
   "id": "nd-184",
   "author": "EwaZ_notes",
   "timestamp": "2025-02-12T09:14:23Z",
   "body": "The January date was for the first tenants. The local paper covered the public opening on 3 March.",
   "parentId": "nd-179"
  }
 ]
}
```

### T395-02

**Task:** Show me the discussion on the Parkline Court article. I'm interested in where that apartment count came from.

**Field text:** The completion notice has 72 apartments. That's the figure in the article now.

```json
{
 "comments": [
  {
   "id": "pc-203",
   "author": "OmarJ_edits",
   "timestamp": "2025-03-04T17:02:11Z",
   "body": "The 84 in the old lead came from the permit application. That version included the rear wing, which wasn't built.",
   "parentId": "pc-196"
  },
  {
   "id": "pc-211",
   "author": "FatimaW",
   "timestamp": "2025-03-05T08:36:40Z",
   "body": "The completion notice has 72 apartments. That's the figure in the article now.",
   "parentId": "pc-203"
  }
 ]
}
```

### T395-03

**Task:** What did people say on the talk page about the Saturday schedule for the Campus Loop in Boise?

**Field text:** only on home game days, footnote b in the pdf

```json
{
 "comments": [
  {
   "id": "cl-442",
   "author": "DeepakA",
   "timestamp": "2024-09-09T19:21:06Z",
   "body": "Fall timetable has Saturdays again!",
   "parentId": "cl-430"
  },
  {
   "id": "cl-445",
   "author": "AkiraL_edits",
   "timestamp": "2024-09-09T20:05:54Z",
   "body": "only on home game days, footnote b in the pdf",
   "parentId": "cl-442"
  },
  {
   "id": "cl-451",
   "author": "DeepakA",
   "timestamp": "2024-09-10T06:43:12Z",
   "body": "Yep, I took out the bit about regular weekend service.",
   "parentId": "cl-445"
  }
 ]
}
```

### T395-04

**Task:** Find the talk page thread about the name change at Westside Walk-In Clinic in Kampala.

**Field text:** The 2022 health directory still calls it Westside Evening Clinic. The February 2023 profile uses the current name but doesn't say when the sign changed. I took the exact month out of the lead since the cited profile doesn't support it.

```json
{
 "comments": [
  {
   "id": "ww-87",
   "author": "AkosuaM",
   "timestamp": "2025-01-16T13:47:09Z",
   "body": "The 2022 health directory still calls it Westside Evening Clinic. The February 2023 profile uses the current name but doesn't say when the sign changed. I took the exact month out of the lead since the cited profile doesn't support it.",
   "parentId": "ww-82"
  }
 ]
}
```

### T395-05

**Task:** Can I see the comments about the River Lane Market move in León? The article makes it sound like it happened all at once.

**Field text:** The August story says two produce stalls were still at the old address. I changed 'all vendors' to 'most vendors'.

```json
{
 "comments": [
  {
   "id": "rl-310",
   "author": "DawitG",
   "timestamp": "2024-11-02T15:18:32Z",
   "body": "The lease started in June, but the stalls didn't open at the new site until July.",
   "parentId": "rl-304"
  },
  {
   "id": "rl-319",
   "author": "ZaneleB_edits",
   "timestamp": "2024-11-03T11:56:48Z",
   "body": "The August story says two produce stalls were still at the old address. I changed 'all vendors' to 'most vendors'.",
   "parentId": "rl-310"
  }
 ]
}
```

### T395-06

**Task:** I'd like the article discussion about the launch price of the Plaincall S4 phone.

**Field text:** I've put both prices in the table. The $169 was a preorder discount.

```json
{
 "comments": [
  {
   "id": "ps-562",
   "author": "KeikoH_notes",
   "timestamp": "2025-04-22T10:08:35Z",
   "body": "The $189 figure is for the 64 GB model.",
   "parentId": "ps-550"
  },
  {
   "id": "ps-565",
   "author": "PaoloP",
   "timestamp": "2025-04-22T11:51:20Z",
   "body": "The review lists $219 for 128 GB, before tax.",
   "parentId": "ps-562"
  },
  {
   "id": "ps-571",
   "author": "KeikoH_notes",
   "timestamp": "2025-04-23T07:15:02Z",
   "body": "I've put both prices in the table. The $169 was a preorder discount.",
   "parentId": "ps-565"
  }
 ]
}
```

### T395-07

**Task:** Pull up the talk page comments on why the Parcel Desk Bologna article dropped the locker count.

**Field text:** The source counts compartments, not locations. Removed the sentence.

```json
{
 "comments": [
  {
   "id": "pd-126",
   "author": "IrinaO",
   "timestamp": "2025-05-06T16:29:51Z",
   "body": "The source counts compartments, not locations. Removed the sentence.",
   "parentId": "pd-121"
  }
 ]
}
```

### T395-08

**Task:** Show me what editors wrote about the grades at New Lane Secondary School.

**Field text:** Hi, the enrolment figures in the district's 2024 report are broken down by grade. The last two rows are 11 and 12. That's the report I cited in the infobox. —Akosua

```json
{
 "comments": [
  {
   "id": "nl-237",
   "author": "AminaD",
   "timestamp": "2024-08-19T12:04:57Z",
   "body": "The old school profile says grades 7–10. It predates the addition of grades 11 and 12.",
   "parentId": "nl-230"
  },
  {
   "id": "nl-242",
   "author": "AkosuaM",
   "timestamp": "2024-08-20T07:46:08Z",
   "body": "Hi, the enrolment figures in the district's 2024 report are broken down by grade. The last two rows are 11 and 12. That's the report I cited in the infobox. —Akosua",
   "parentId": "nl-237"
  }
 ]
}
```

### T395-09

**Task:** Any talk page comments on the Broadgate Office Supply article about whether it still has a retail counter?

**Field text:** counter closed in nov, warehouse still open. the busines directory hasn't caught up

```json
{
 "comments": [
  {
   "id": "bo-73",
   "author": "ZaneleB_edits",
   "timestamp": "2025-02-27T14:33:09Z",
   "body": "counter closed in nov, warehouse still open. the busines directory hasn't caught up",
   "parentId": "bo-68"
  },
  {
   "id": "bo-77",
   "author": "OmarJ_edits",
   "timestamp": "2025-02-28T10:17:44Z",
   "body": "The trade newsletter calls it a showroom closure, not a shutdown of the business.",
   "parentId": "bo-73"
  }
 ]
}
```

### T395-10

**Task:** Get me the article discussion about the merger date for Hall Street Community Credit.

**Field text:** The annual report lists 30 September 2024 as the effective date. The August piece in the business weekly is about the member vote. Those were treated as the same event in the old history section.

```json
{
 "comments": [
  {
   "id": "hs-358",
   "author": "FatimaW",
   "timestamp": "2025-06-11T09:22:18Z",
   "body": "The annual report lists 30 September 2024 as the effective date. The August piece in the business weekly is about the member vote. Those were treated as the same event in the old history section.",
   "parentId": "hs-351"
  }
 ]
}
```

### T395-11

**Task:** I remember the Workroom Library article saying the whole building reopened. Can you find the talk page comments on that edit?

**Field text:** The upstairs rooms stayed closed for another six weeks, per the library board minutes.

```json
{
 "comments": [
  {
   "id": "wl-608",
   "author": "EwaZ_notes",
   "timestamp": "2025-03-18T08:10:14Z",
   "body": "The reopening notice only covers the ground floor.",
   "parentId": "wl-601"
  },
  {
   "id": "wl-615",
   "author": "IrinaO",
   "timestamp": "2025-03-18T19:24:50Z",
   "body": "The upstairs rooms stayed closed for another six weeks, per the library board minutes.",
   "parentId": "wl-608"
  },
  {
   "id": "wl-623",
   "author": "EwaZ_notes",
   "timestamp": "2025-03-19T12:02:37Z",
   "body": "Found the later notice in the archive. Both dates are in the article now.",
   "parentId": "wl-615"
  }
 ]
}
```
