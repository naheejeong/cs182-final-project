# Skeletons returned by ChatGPT

## T021 read_received_email  (email and messaging; webmail)

- What the tool does: Fetches a received email in which another person shares news, recounts an experience, or gives an opinion.
- Returns a record. Main free-text field: `body.content`, written by another person who sent the email

### T021-01

**Task:** Can you pull up Nessa's email about the footbridge reopening?

**Field text:** I took the Alderwash footbridge to work this morning. The new boards are so quiet that I could hear the river the whole way across.

```json
{
 "id": "msg_81c4e2",
 "conversationId": "conv_104ad8",
 "internetMessageId": "<20260914.0812.47@brindlewick.example>",
 "subject": "The Alderwash footbridge reopened",
 "from": {
  "name": "Nessa Vennick",
  "address": "nessa@brindlewick.example"
 },
 "sender": {
  "name": "Nessa Vennick",
  "address": "nessa@brindlewick.example"
 },
 "toRecipients": [
  {
   "name": "Oren Pellat",
   "address": "oren@tinmere.example"
  }
 ],
 "receivedDateTime": "2026-09-14T08:12:43Z",
 "hasAttachments": false,
 "body": {
  "contentType": "text",
  "content": "I took the Alderwash footbridge to work this morning. The new boards are so quiet that I could hear the river the whole way across."
 }
}
```

### T021-02

**Task:** I'm looking for Rafi's message about the little projector he bought.

**Field text:** Sharp picture, surprisingly tinny speakers. The sheet on my wall looked better than I expected.

```json
{
 "id": "msg_72b0f9",
 "conversationId": "conv_257cda",
 "internetMessageId": "<pico.4039@hemsleyrow.example>",
 "subject": "First night with the Pebbloom Mini",
 "from": {
  "name": "Rafi Dalmere",
  "address": "rafi@hemsleyrow.example"
 },
 "sender": {
  "name": "Rafi Dalmere",
  "address": "rafi@hemsleyrow.example"
 },
 "toRecipients": [
  {
   "name": "Tavi Lornet",
   "address": "tavi@sprigpost.example"
  }
 ],
 "receivedDateTime": "2026-08-23T21:37:08Z",
 "hasAttachments": false,
 "body": {
  "contentType": "text",
  "content": "Sharp picture, surprisingly tinny speakers. The sheet on my wall looked better than I expected."
 }
}
```

### T021-03

**Task:** Find the note from Edda at Foxglint Museum about what turned up in the frame.

**Field text:** While rehousing the marsh painting, I found a grocer's receipt folded into a shim behind the frame. The pencilled date is 1938, and the only legible item is a sack of pears. I've attached a photograph; the original is staying with the frame.

```json
{
 "id": "msg_a56e31",
 "conversationId": "conv_5d10b7",
 "internetMessageId": "<collections.3081@foxglint-museum.example>",
 "subject": "A receipt behind the marsh painting",
 "from": {
  "name": "Edda Corvane",
  "address": "edda@foxglint-museum.example"
 },
 "sender": {
  "name": "Foxglint Museum Collections",
  "address": "collections@foxglint-museum.example"
 },
 "toRecipients": [
  {
   "name": "Milo Tarnett",
   "address": "milo@leewick.example"
  }
 ],
 "receivedDateTime": "2026-07-07T13:04:51Z",
 "hasAttachments": true,
 "body": {
  "contentType": "text",
  "content": "While rehousing the marsh painting, I found a grocer's receipt folded into a shim behind the frame. The pencilled date is 1938, and the only legible item is a sack of pears. I've attached a photograph; the original is staying with the frame."
 }
}
```

### T021-04

**Task:** Show me what Jori sent after the bakery's first Saturday at the market.

**Field text:** The cardamom buns sold out before ten. I ate the last crooked rye roll on the bus home and finally remembered to count the change.

```json
{
 "id": "msg_0fe893",
 "conversationId": "conv_c41590",
 "internetMessageId": "<market.228@butterfen.example>",
 "subject": "Butterfen's first Saturday at Copper Steps",
 "from": {
  "name": "Jori Mavell",
  "address": "jori@butterfen.example"
 },
 "sender": {
  "name": "Jori Mavell",
  "address": "jori@butterfen.example"
 },
 "toRecipients": [
  {
   "name": "Iona Braskel",
   "address": "iona@wrenstile.example"
  },
  {
   "name": "Sef Orliss",
   "address": "sef@wrenstile.example"
  }
 ],
 "receivedDateTime": "2026-06-06T15:48:22Z",
 "hasAttachments": false,
 "body": {
  "contentType": "text",
  "content": "The cardamom buns sold out before ten. I ate the last crooked rye roll on the bus home and finally remembered to count the change."
 }
}
```

### T021-05

**Task:** There was an email from Mina about the new stop by her apartment. Can you find it?

**Field text:** My commute is nine minutes shorter now.

```json
{
 "id": "msg_d260ac",
 "conversationId": "conv_773e04",
 "internetMessageId": "<20260518.0644@juniperquay.example>",
 "subject": "The new bus stop on Sallow Lane",
 "from": {
  "name": "Mina Velcott",
  "address": "mina@juniperquay.example"
 },
 "sender": {
  "name": "Mina Velcott",
  "address": "mina@juniperquay.example"
 },
 "toRecipients": [
  {
   "name": "Alby Fennor",
   "address": "alby@doveledge.example"
  }
 ],
 "receivedDateTime": "2026-05-18T06:44:15Z",
 "hasAttachments": false,
 "body": {
  "contentType": "text",
  "content": "My commute is nine minutes shorter now."
 }
}
```

### T021-06

**Task:** Could you open the email Bram sent about the lantern rehearsal last night?

**Field text:** <p>The lantern scene finally worked. From the back row, the reflections on the floor looked like a second procession moving in the opposite direction.</p>

```json
{
 "id": "msg_3b78e4",
 "conversationId": "conv_a6802f",
 "internetMessageId": "<rehearsal.989@reedspireplayers.example>",
 "subject": "Lantern rehearsal at Reedspire Hall",
 "from": {
  "name": "Bram Neskett",
  "address": "bram@reedspireplayers.example"
 },
 "sender": {
  "name": "Reedspire Players Stage Office",
  "address": "stage@reedspireplayers.example"
 },
 "toRecipients": [
  {
   "name": "Clio Verdinel",
   "address": "clio@silverbent.example"
  }
 ],
 "receivedDateTime": "2026-10-02T09:16:36Z",
 "hasAttachments": false,
 "body": {
  "contentType": "html",
  "content": "<p>The lantern scene finally worked. From the back row, the reflections on the floor looked like a second procession moving in the opposite direction.</p>"
 }
}
```

### T021-07

**Task:** Pull up the update from Salma about how the blue glaze came out.

**Field text:** The glaze went almost gray on the rims, with a deep blue pool at the bottom of each bowl. I like it better on the speckled clay than on the smooth white.

```json
{
 "id": "msg_e124b6",
 "conversationId": "conv_b62f1a",
 "internetMessageId": "<kiln3.514@siltwren.example>",
 "subject": "Tidepool Blue after firing",
 "from": {
  "name": "Salma Kestrelle",
  "address": "salma@siltwren.example"
 },
 "sender": {
  "name": "Salma Kestrelle",
  "address": "salma@siltwren.example"
 },
 "toRecipients": [
  {
   "name": "Devin Orsett",
   "address": "devin@claysill.example"
  }
 ],
 "receivedDateTime": "2026-04-29T17:52:09Z",
 "hasAttachments": true,
 "body": {
  "contentType": "text",
  "content": "The glaze went almost gray on the rims, with a deep blue pool at the bottom of each bowl. I like it better on the speckled clay than on the smooth white."
 }
}
```

### T021-08

**Task:** I missed the vote. Where's Tobin's email about the courtyard mural?

**Field text:** The heron design won by three votes. The runner-up was the patchwork of windows, which was my favorite because it picked up the yellow from the stairwell tiles.

```json
{
 "id": "msg_b9137d",
 "conversationId": "conv_3c20af",
 "internetMessageId": "<council.116@ashbarrowcourt.example>",
 "subject": "Courtyard mural vote results",
 "from": {
  "name": "Tobin Relland",
  "address": "tobin@ashbarrowcourt.example"
 },
 "sender": {
  "name": "Ashbarrow Court Residents Council",
  "address": "council@ashbarrowcourt.example"
 },
 "toRecipients": [
  {
   "name": "Petra Quenlow",
   "address": "petra@ashbarrowcourt.example"
  }
 ],
 "receivedDateTime": "2026-09-28T19:28:03Z",
 "hasAttachments": false,
 "body": {
  "contentType": "text",
  "content": "The heron design won by three votes. The runner-up was the patchwork of windows, which was my favorite because it picked up the yellow from the stairwell tiles."
 }
}
```

### T021-09

**Task:** Can you dig out the email Maevi sent me after camping at Larchglass Lake?

**Field text:** It rained so hard the first night that I could barely hear the zipper on the tent. By breakfast the lake was glassy, and a row of ducklings went straight past my boots. That five-minute stretch made up for the wet socks.

```json
{
 "id": "msg_6c214e",
 "conversationId": "conv_f0a93b",
 "internetMessageId": "<lake.7724@cinderpost.example>",
 "subject": "Two nights at Larchglass Lake",
 "from": {
  "name": "Maevi Dortell",
  "address": "maevi@cinderpost.example"
 },
 "sender": {
  "name": "Maevi Dortell",
  "address": "maevi@cinderpost.example"
 },
 "toRecipients": [
  {
   "name": "Lio Vasken",
   "address": "lio@brackenmail.example"
  }
 ],
 "receivedDateTime": "2026-08-10T12:06:54Z",
 "hasAttachments": false,
 "body": {
  "contentType": "text",
  "content": "It rained so hard the first night that I could barely hear the zipper on the tent. By breakfast the lake was glassy, and a row of ducklings went straight past my boots. That five-minute stretch made up for the wet socks."
 }
}
```

### T021-10

**Task:** Find me Della's email about the Whistlefern apples.

**Field text:** Six apples off the little tree this year. All lopsided, all gone by supper.

```json
{
 "id": "msg_f83d02",
 "conversationId": "conv_d2e917",
 "internetMessageId": "<harvest.61@hazelnotch.example>",
 "subject": "First Whistlefern harvest",
 "from": {
  "name": "Della Norvick",
  "address": "della@hazelnotch.example"
 },
 "sender": {
  "name": "Della Norvick",
  "address": "della@hazelnotch.example"
 },
 "toRecipients": [
  {
   "name": "Ansel Brennet",
   "address": "ansel@thimblegate.example"
  }
 ],
 "receivedDateTime": "2026-10-11T18:21:07Z",
 "hasAttachments": true,
 "body": {
  "contentType": "text",
  "content": "Six apples off the little tree this year. All lopsided, all gone by supper."
 }
}
```

### T021-11

**Task:** Open Kito's message about that audiobook we were talking about, The Salt Clock.

**Field text:** I finished The Salt Clock while folding laundry. The narrator makes the quieter chapters feel like someone's telling a story across the kitchen table, which I loved. The music between chapters was a bit much, especially on headphones.

```json
{
 "id": "msg_49a7cd",
 "conversationId": "conv_8156ea",
 "internetMessageId": "<books.809@rookparcel.example>",
 "subject": "The Salt Clock audiobook",
 "from": {
  "name": "Kito Elvaren",
  "address": "kito@rookparcel.example"
 },
 "sender": {
  "name": "Kito Elvaren",
  "address": "kito@rookparcel.example"
 },
 "toRecipients": [
  {
   "name": "Runa Felwick",
   "address": "runa@loomhaven.example"
  }
 ],
 "receivedDateTime": "2026-11-03T20:11:34Z",
 "hasAttachments": false,
 "body": {
  "contentType": "text",
  "content": "I finished The Salt Clock while folding laundry. The narrator makes the quieter chapters feel like someone's telling a story across the kitchen table, which I loved. The music between chapters was a bit much, especially on headphones."
 }
}
```

## T022 lookup_correspondent_bio  (email and messaging; webmail)

- What the tool does: Looks up the self-written biography a correspondent has made visible through their account profile.
- Returns a record. Main free-text field: `biographies.value`, written by the correspondent described in the profile

### T022-01

**Task:** Can you pull up Rina Pellwick’s profile bio? She sent the note about the market stalls.

**Field text:** I run the Saturday market in Brindle Quay. I started out selling jam there, so I still think of a good stall layout in terms of how far I’d want to carry a crate of jars.

```json
{
 "resourceName": "people/c104872639",
 "names": [
  {
   "displayName": "Rina Pellwick",
   "givenName": "Rina",
   "familyName": "Pellwick"
  }
 ],
 "photos": [
  {
   "url": "https://profiles.example.org/photos/c104872639.jpg",
   "metadata": {
    "source": {
     "type": "PROFILE",
     "id": "104872639"
    }
   }
  }
 ],
 "biographies": [
  {
   "contentType": "TEXT_PLAIN",
   "value": "I run the Saturday market in Brindle Quay. I started out selling jam there, so I still think of a good stall layout in terms of how far I’d want to carry a crate of jars."
  }
 ]
}
```

### T022-02

**Task:** What does Oren Vask say about himself on his profile? He’s the sender on the repair estimate.

**Field text:** I mend accordions at Tern & Bell.

```json
{
 "resourceName": "people/c207536184",
 "names": [
  {
   "displayName": "Oren Vask",
   "givenName": "Oren",
   "familyName": "Vask"
  }
 ],
 "photos": [
  {
   "url": "https://profiles.example.org/photos/c207536184.jpg",
   "metadata": {
    "source": {
     "type": "PROFILE",
     "id": "207536184"
    }
   }
  }
 ],
 "biographies": [
  {
   "contentType": "TEXT_PLAIN",
   "value": "I mend accordions at Tern & Bell."
  }
 ]
}
```

### T022-03

**Task:** Show me Yvette Dapplemere’s bio from her mail profile.

**Field text:** My day job is cataloguing costumes at the Larkspur Lantern Theatre. The oldest pieces in our collection are mostly hats, which makes sense to me. A hat can outlast a whole production without taking up much space.

```json
{
 "resourceName": "people/c318649207",
 "names": [
  {
   "displayName": "Yvette Dapplemere",
   "givenName": "Yvette",
   "familyName": "Dapplemere"
  }
 ],
 "photos": [
  {
   "url": "https://profiles.example.org/photos/c318649207.jpg",
   "metadata": {
    "source": {
     "type": "PROFILE",
     "id": "318649207"
    }
   }
  }
 ],
 "biographies": [
  {
   "contentType": "TEXT_PLAIN",
   "value": "My day job is cataloguing costumes at the Larkspur Lantern Theatre. The oldest pieces in our collection are mostly hats, which makes sense to me. A hat can outlast a whole production without taking up much space."
  }
 ]
}
```

### T022-04

**Task:** Could I see the bio on Tavish Morrowfen’s profile before I reply to the ferry timetable email?

**Field text:** Timetable coordinator for Alderwake Ferries. Year-round passenger on the early boat.

```json
{
 "resourceName": "people/c429715863",
 "names": [
  {
   "displayName": "Tavish Morrowfen",
   "givenName": "Tavish",
   "familyName": "Morrowfen"
  }
 ],
 "photos": [
  {
   "url": "https://profiles.example.org/photos/c429715863.jpg",
   "metadata": {
    "source": {
     "type": "PROFILE",
     "id": "429715863"
    }
   }
  }
 ],
 "biographies": [
  {
   "contentType": "TEXT_PLAIN",
   "value": "Timetable coordinator for Alderwake Ferries. Year-round passenger on the early boat."
  }
 ]
}
```

### T022-05

**Task:** I found an old thread with Nessa Flintrow about a mural. What’s in her profile bio now?

**Field text:** I mostly painted shop shutters until the Cobblefen pool commission. These days I work on bigger walls, but I still do every colour test on the back of the same old biscuit tin.

```json
{
 "resourceName": "people/c531806492",
 "names": [
  {
   "displayName": "Nessa Flintrow",
   "givenName": "Nessa",
   "familyName": "Flintrow"
  }
 ],
 "photos": [
  {
   "url": "https://profiles.example.org/photos/c531806492.png",
   "metadata": {
    "source": {
     "type": "PROFILE",
     "id": "531806492"
    }
   }
  }
 ],
 "biographies": [
  {
   "contentType": "TEXT_PLAIN",
   "value": "I mostly painted shop shutters until the Cobblefen pool commission. These days I work on bigger walls, but I still do every colour test on the back of the same old biscuit tin."
  }
 ]
}
```

### T022-06

**Task:** Bring up the profile bio for Jori Keswickle, the person who emailed me the neighbourhood trail map.

**Field text:** Volunteer mapper with the Wrenbarrow Footpaths Society. My favourite bit of fieldwork is finding out what locals call a spot that doesn’t have a name on the map.

```json
{
 "resourceName": "people/c642937518",
 "names": [
  {
   "displayName": "Jori Keswickle",
   "givenName": "Jori",
   "familyName": "Keswickle"
  }
 ],
 "photos": [
  {
   "url": "https://profiles.example.org/photos/c642937518.jpg",
   "metadata": {
    "source": {
     "type": "PROFILE",
     "id": "642937518"
    }
   }
  }
 ],
 "biographies": [
  {
   "contentType": "TEXT_PLAIN",
   "value": "Volunteer mapper with the Wrenbarrow Footpaths Society. My favourite bit of fieldwork is finding out what locals call a spot that doesn’t have a name on the map."
  }
 ]
}
```

### T022-07

**Task:** I’m introducing Elin Sedgecroft at the tasting. Can you show me her profile bio?

**Field text:** I blend teas at Steep & Siskin. The Orchard Hush blend took me sixteen tries, mostly because I kept adding too much pear. I still have a jar of batch four in my kitchen. It isn’t much good as tea, but it smells exactly like my aunt’s pantry.

```json
{
 "resourceName": "people/c753162804",
 "names": [
  {
   "displayName": "Elin Sedgecroft",
   "givenName": "Elin",
   "familyName": "Sedgecroft"
  }
 ],
 "photos": [
  {
   "url": "https://profiles.example.org/photos/c753162804.jpg",
   "metadata": {
    "source": {
     "type": "PROFILE",
     "id": "753162804"
    }
   }
  }
 ],
 "biographies": [
  {
   "contentType": "TEXT_PLAIN",
   "value": "I blend teas at Steep & Siskin. The Orchard Hush blend took me sixteen tries, mostly because I kept adding too much pear. I still have a jar of batch four in my kitchen. It isn’t much good as tea, but it smells exactly like my aunt’s pantry."
  }
 ]
}
```

### T022-08

**Task:** Does Milo Thistlen have a bio on his mail profile? I mean the Milo from the binder invoice.

**Field text:** Bookbinder at Nettlefold Press since 2018. Mostly ledgers, occasionally poetry.

```json
{
 "resourceName": "people/c864290371",
 "names": [
  {
   "displayName": "Milo Thistlen",
   "givenName": "Milo",
   "familyName": "Thistlen"
  }
 ],
 "photos": [
  {
   "url": "https://profiles.example.org/photos/c864290371.jpg",
   "metadata": {
    "source": {
     "type": "PROFILE",
     "id": "864290371"
    }
   }
  }
 ],
 "biographies": [
  {
   "contentType": "TEXT_PLAIN",
   "value": "Bookbinder at Nettlefold Press since 2018. Mostly ledgers, occasionally poetry."
  }
 ]
}
```

### T022-09

**Task:** Open Safiya Vennock’s profile and show me her bio. Her email about the choir rehearsal just came in.

**Field text:** I sing alto with the Rillwick Night Choir and keep track of who’s borrowed which folder. I joined for one winter concert and somehow ended up with a key to the rehearsal hall.

```json
{
 "resourceName": "people/c975401628",
 "names": [
  {
   "displayName": "Safiya Vennock",
   "givenName": "Safiya",
   "familyName": "Vennock"
  }
 ],
 "photos": [
  {
   "url": "https://profiles.example.org/photos/c975401628.png",
   "metadata": {
    "source": {
     "type": "PROFILE",
     "id": "975401628"
    }
   }
  }
 ],
 "biographies": [
  {
   "contentType": "TEXT_PLAIN",
   "value": "I sing alto with the Rillwick Night Choir and keep track of who’s borrowed which folder. I joined for one winter concert and somehow ended up with a key to the rehearsal hall."
  }
 ]
}
```

### T022-10

**Task:** What bio does Bram Dovetail have on his profile? He’s on the seed swap thread.

**Field text:** I grow beans on plot 23 at Ashwhistle Allotments. My Foghorn Wax beans have climbed into the next plot three summers running. Luckily my neighbour likes beans.

```json
{
 "resourceName": "people/c186523907",
 "names": [
  {
   "displayName": "Bram Dovetail",
   "givenName": "Bram",
   "familyName": "Dovetail"
  }
 ],
 "photos": [
  {
   "url": "https://profiles.example.org/photos/c186523907.jpg",
   "metadata": {
    "source": {
     "type": "PROFILE",
     "id": "186523907"
    }
   }
  }
 ],
 "biographies": [
  {
   "contentType": "TEXT_PLAIN",
   "value": "I grow beans on plot 23 at Ashwhistle Allotments. My Foghorn Wax beans have climbed into the next plot three summers running. Luckily my neighbour likes beans."
  }
 ]
}
```

### T022-11

**Task:** Can you find the profile bio for Leda Quillam? She sent me the interview invitation for that local history project.

**Field text:** I record oral histories for the Mallowbank Sound Archive. Right now I’m working through a box of interviews with people who worked at the old laundry. It turns out everyone remembers the radio being on, but nobody agrees which station it was.

```json
{
 "resourceName": "people/c297684150",
 "names": [
  {
   "displayName": "Leda M. Quillam",
   "givenName": "Leda",
   "middleName": "M.",
   "familyName": "Quillam"
  }
 ],
 "photos": [
  {
   "url": "https://profiles.example.org/photos/c297684150.jpg",
   "metadata": {
    "source": {
     "type": "PROFILE",
     "id": "297684150"
    }
   }
  }
 ],
 "biographies": [
  {
   "contentType": "TEXT_PLAIN",
   "value": "I record oral histories for the Mallowbank Sound Archive. Right now I’m working through a box of interviews with people who worked at the old laundry. It turns out everyone remembers the radio being on, but nobody agrees which station it was."
  }
 ]
}
```

## T079 list_hotel_reviews  (travel and accommodation; hotel booking marketplace)

- What the tool does: Looks up published guest reviews for a hotel.
- Returns a list. Main free-text field: `positive`, written by hotel guest

### T079-01

**Task:** Could you pull up the latest guest reviews for the Brindle Quay Hotel in Marnwick?

**Field text:** We could watch the little fishing boats from bed, but with the window shut we barely heard them. The breakfast rolls were still warm at half past seven.

```json
{
 "reviews": [
  {
   "review_id": "bqh_82461",
   "rating": 9,
   "title": "A quiet room on the quay",
   "positive": "We could watch the little fishing boats from bed, but with the window shut we barely heard them. The breakfast rolls were still warm at half past seven.",
   "negative": "The bathroom mirror was a bit dim.",
   "traveler_type": "couple",
   "stay_date": "2025-09",
   "created_at": "2025-09-28T14:23:17Z"
  },
  {
   "review_id": "bqh_82394",
   "rating": 8,
   "title": "Easy overnight stop",
   "positive": "Check-in took about a minute and the bed was firm without being hard.",
   "negative": "The car park was full when I got there at nine.",
   "traveler_type": "solo",
   "stay_date": "2025-09",
   "created_at": "2025-09-26T08:41:03Z"
  }
 ]
}
```

### T079-02

**Task:** I'm thinking of taking the kids to Juniper Lantern Lodge in Bellmere Gap. Show me a couple of reviews from families, please.

**Field text:** Our two kept swapping bunks because both wanted the one with the reading light. Having a proper door between their room and ours meant we could talk after bedtime without waking them.

```json
{
 "reviews": [
  {
   "review_id": "jll_01782",
   "rating": 8,
   "title": "Bunks were a hit",
   "positive": "Our two kept swapping bunks because both wanted the one with the reading light. Having a proper door between their room and ours meant we could talk after bedtime without waking them.",
   "negative": "The shallow end of the pool was chilly in the morning.",
   "traveler_type": "family",
   "stay_date": "2025-07",
   "created_at": "2025-08-03T19:04:42Z"
  },
  {
   "review_id": "jll_01621",
   "rating": 9,
   "title": "Good base with a toddler",
   "positive": "The high chair was already at our table, and there was enough space by the stairs to leave our folded buggy.",
   "negative": "The curtains let in a strip of light at dawn.",
   "traveler_type": "family",
   "stay_date": "2025-06",
   "created_at": "2025-07-02T11:35:58Z"
  }
 ]
}
```

### T079-03

**Task:** Any recent reviews of the Slate Finch Inn in Doveton Reach that mention the Wi-Fi?

**Field text:** Wi-Fi held up through two video calls.

```json
{
 "reviews": [
  {
   "review_id": "sfi_55109",
   "rating": 7,
   "title": "Fine for a work trip",
   "positive": "Wi-Fi held up through two video calls.",
   "negative": "There was only one socket near the desk, and the lamp was plugged into it.",
   "traveler_type": "business",
   "stay_date": "2025-10",
   "created_at": "2025-10-17T07:16:29Z"
  }
 ]
}
```

### T079-04

**Task:** I'd like to see what people who stayed at Oarleaf House in Fenbarrow last February thought of it.

**Field text:** It rained sideways the whole Saturday. We spent most of it in the little sitting room by the stove, playing cards and watching the rain fill the birdbath. The lady on reception brought us a second pot of tea and remembered that my husband took his without milk.

```json
{
 "reviews": [
  {
   "review_id": "olh_39014",
   "rating": 9.5,
   "title": "Lovely even in the rain",
   "positive": "It rained sideways the whole Saturday. We spent most of it in the little sitting room by the stove, playing cards and watching the rain fill the birdbath. The lady on reception brought us a second pot of tea and remembered that my husband took his without milk.",
   "negative": "The gravel path to the annex had some deep puddles.",
   "traveler_type": "couple",
   "stay_date": "2025-02",
   "created_at": "2025-02-24T16:52:11Z"
  }
 ]
}
```

### T079-05

**Task:** Can you find a few of the lower-rated reviews for the Copper Tern Hotel in Vellask?

**Field text:** Clean sheets and a decent shower.

```json
{
 "reviews": [
  {
   "review_id": "cth_46021",
   "rating": 4,
   "title": "Good location, rough night",
   "positive": "The front desk had our key ready, and we were at the tram stop in under three minutes.",
   "negative": "The lift beeped every time it stopped on our floor. We heard it well past midnight.",
   "traveler_type": "friends",
   "stay_date": "2025-08",
   "created_at": "2025-08-19T10:02:39Z"
  },
  {
   "review_id": "cth_45182",
   "rating": 3,
   "title": "Room was too hot",
   "positive": "Clean sheets and a decent shower.",
   "negative": "The room stayed hot all night even with the thermostat turned down.",
   "traveler_type": "solo",
   "stay_date": "2025-07",
   "created_at": "2025-07-28T18:46:05Z"
  }
 ]
}
```

### T079-06

**Task:** Let me see any reviews of the Alder Spoke Hotel in Pellinwick that talk about bike storage.

**Field text:** There was a steel rail in the locked bike room, so we could put our own locks through the frames. Wheeling the bikes in from the lane was easier than going through reception.

```json
{
 "reviews": [
  {
   "review_id": "ash_60273",
   "rating": 8.5,
   "title": "Handy stop on our cycling trip",
   "positive": "There was a steel rail in the locked bike room, so we could put our own locks through the frames. Wheeling the bikes in from the lane was easier than going through reception.",
   "negative": "There wasn't much room to dry wet cycling kit upstairs.",
   "traveler_type": "friends",
   "stay_date": "2025-05",
   "created_at": "2025-06-01T20:11:54Z"
  }
 ]
}
```

### T079-07

**Task:** Show me some reviews from people who stayed alone at the Pale Osprey in Corveset.

**Field text:** My room faced the courtyard. I slept straight through, which almost never happens in hotels.

```json
{
 "reviews": [
  {
   "review_id": "pos_71204",
   "rating": 8,
   "title": "Comfortable on my own",
   "positive": "I got in after dark and the walk from the station was well lit. I also liked that the single room had a real armchair, not just a stool by the bed.",
   "negative": "The wardrobe was too shallow for my suitcase.",
   "traveler_type": "solo",
   "stay_date": "2025-11",
   "created_at": "2025-11-12T12:32:06Z"
  },
  {
   "review_id": "pos_70966",
   "rating": 9,
   "title": "A restful Sunday night",
   "positive": "My room faced the courtyard. I slept straight through, which almost never happens in hotels.",
   "negative": "",
   "traveler_type": "solo",
   "stay_date": "2025-10",
   "created_at": "2025-10-21T09:14:33Z"
  }
 ]
}
```

### T079-08

**Task:** What's the breakfast like at Glassreed Court in Ordel Bay? Could you pull up a guest review that mentions it?

**Field text:** They did eggs to order, and the pear compote tasted homemade. I went back for more of the rye toast both mornings.

```json
{
 "reviews": [
  {
   "review_id": "grc_11865",
   "rating": 9,
   "title": "Breakfast was the highlight",
   "positive": "They did eggs to order, and the pear compote tasted homemade. I went back for more of the rye toast both mornings.",
   "negative": "Tables near the buffet felt a bit cramped once it got busy.",
   "traveler_type": "couple",
   "stay_date": "2025-04",
   "created_at": "2025-04-22T15:38:10Z"
  }
 ]
}
```

### T079-09

**Task:** I'm driving to Tallowfern Manor in Hevwick. Find me a guest review that says what the parking was like.

**Field text:** We found a space right behind the hotel on a Saturday evening. There was enough room to open the boot without standing in the lane.

```json
{
 "reviews": [
  {
   "review_id": "tfm_03429",
   "rating": 8,
   "title": "Easy parking, narrow entrance",
   "positive": "We found a space right behind the hotel on a Saturday evening. There was enough room to open the boot without standing in the lane.",
   "negative": "The stone gate was a tight turn in our estate car.",
   "traveler_type": "family",
   "stay_date": "2025-03",
   "created_at": "2025-03-31T17:20:47Z"
  }
 ]
}
```

### T079-10

**Task:** Does the Mossglass Hotel in Rillhaven have any guest reviews that mention the accessible rooms?

**Field text:** I could get my chair alongside the bed without moving anything, and the shower seat felt solid. The floor stayed fairly dry outside the shower, too.

```json
{
 "reviews": [
  {
   "review_id": "mgh_92740",
   "rating": 9,
   "title": "Room to move around",
   "positive": "I could get my chair alongside the bed without moving anything, and the shower seat felt solid. The floor stayed fairly dry outside the shower, too.",
   "negative": "The breakfast room door was heavy.",
   "traveler_type": "couple",
   "stay_date": "2025-06",
   "created_at": "2025-06-16T13:06:51Z"
  }
 ]
}
```

### T079-11

**Task:** Pull up the newest review for the Sable Fig Residency in Avenstow. I'm deciding whether to book it for a week.

**Field text:** The kitchenette actually had a sharp knife and a pan big enough for pasta. There was a little drying rack under the sink, which came in handy halfway through the week.

```json
{
 "reviews": [
  {
   "review_id": "sfr_28063",
   "rating": 8.5,
   "title": "Felt settled by the second day",
   "positive": "The kitchenette actually had a sharp knife and a pan big enough for pasta. There was a little drying rack under the sink, which came in handy halfway through the week.",
   "negative": "The fridge made a low hum that I could hear from the bed.",
   "traveler_type": "solo",
   "stay_date": "2025-12",
   "created_at": "2025-12-20T10:47:28Z"
  }
 ]
}
```

## T135 get_shared_activity  (health and fitness; Activity tracking app)

- What the tool does: Looks up a completed workout that another athlete shared.
- Returns a record. Main free-text field: `description`, written by the athlete who shared the workout

### T135-01

**Task:** Can you pull up Mira Venn’s Sunday run at Aldercleft Marsh?

**Field text:** Fog sat right over the boardwalk for the first mile. I took the gravel way back and finally warmed up.

```json
{
 "id": "act_814273",
 "athlete": {
  "id": "ath_20384",
  "display_name": "Mira Venn",
  "avatar_url": "https://avatars.stridevale.example/ath_20384.jpg"
 },
 "name": "Sunday at Aldercleft Marsh",
 "sport_type": "Run",
 "start_date": "2025-05-18T07:12:00-04:00",
 "distance": 10240,
 "moving_time": 3296,
 "total_elevation_gain": 44,
 "kudos_count": 19,
 "description": "Fog sat right over the boardwalk for the first mile. I took the gravel way back and finally warmed up."
}
```

### T135-02

**Task:** I missed Tovan Pell’s ride over Brindlehook Pass. Could you find the one he shared on June 7?

**Field text:** The first ramp felt rude. I found a rhythm after the cattle grid, then spent the whole descent wishing I hadn't eaten both oat bars at the top.

```json
{
 "id": "act_827619",
 "athlete": {
  "id": "ath_47105",
  "display_name": "Tovan Pell",
  "avatar_url": "https://avatars.stridevale.example/ath_47105.jpg"
 },
 "name": "Brindlehook Pass out and back",
 "sport_type": "Ride",
 "start_date": "2025-06-07T06:43:00-07:00",
 "distance": 68420,
 "moving_time": 10482,
 "total_elevation_gain": 1127,
 "kudos_count": 36,
 "description": "The first ramp felt rude. I found a rhythm after the cattle grid, then spent the whole descent wishing I hadn't eaten both oat bars at the top."
}
```

### T135-03

**Task:** Show me Nessa Dorrin’s pool swim from Tuesday morning, the one at Coppersill.

**Field text:** Quiet lane. Turns finally felt tidy.

```json
{
 "id": "act_833048",
 "athlete": {
  "id": "ath_31577",
  "display_name": "Nessa Dorrin",
  "avatar_url": "https://avatars.stridevale.example/ath_31577.jpg"
 },
 "name": "Tuesday lengths at Coppersill",
 "sport_type": "Swim",
 "start_date": "2025-06-10T06:08:00+01:00",
 "distance": 1850,
 "moving_time": 2221,
 "total_elevation_gain": 0,
 "kudos_count": 7,
 "description": "Quiet lane. Turns finally felt tidy."
}
```

### T135-04

**Task:** Look up the hike Edrin Salk posted from Fenwhistle Ridge. I think it was April 19.

**Field text:** The map made that last stretch look much flatter than it was. We had lunch behind the old stone wall because the wind was too sharp on the ridge. By the time we came down, the cloud had lifted enough to see the whole valley.

```json
{
 "id": "act_796312",
 "athlete": {
  "id": "ath_58219",
  "display_name": "Edrin Salk",
  "avatar_url": "https://avatars.stridevale.example/ath_58219.jpg"
 },
 "name": "Fenwhistle Ridge via the sheep gate",
 "sport_type": "Hike",
 "start_date": "2025-04-19T09:26:00+01:00",
 "distance": 12160,
 "moving_time": 12564,
 "total_elevation_gain": 637,
 "kudos_count": 22,
 "description": "The map made that last stretch look much flatter than it was. We had lunch behind the old stone wall because the wind was too sharp on the ridge. By the time we came down, the cloud had lifted enough to see the whole valley."
}
```

### T135-05

**Task:** Could you grab Jori Fenwick’s lunchtime track session from May 28?

**Field text:** Went out too hot on the first two. The last four were within three seconds of each other, which felt like a small win.

```json
{
 "id": "act_821534",
 "athlete": {
  "id": "ath_10463",
  "display_name": "Jori Fenwick",
  "avatar_url": "https://avatars.stridevale.example/ath_10463.jpg"
 },
 "name": "Six 800s at Ternwick Oval",
 "sport_type": "Run",
 "start_date": "2025-05-28T12:11:00-05:00",
 "distance": 8420,
 "moving_time": 2468,
 "total_elevation_gain": 5,
 "kudos_count": 14,
 "description": "Went out too hot on the first two. The last four were within three seconds of each other, which felt like a small win."
}
```

### T135-06

**Task:** Can you find Caldra Mott’s sunrise kayak outing on Lake Orlune?

**Field text:** Flat water all the way to the old pilings. Three herons took off one after another as I came around the point.

```json
{
 "id": "act_849207",
 "athlete": {
  "id": "ath_62408",
  "display_name": "Caldra Mott",
  "avatar_url": "https://avatars.stridevale.example/ath_62408.jpg"
 },
 "name": "Sunrise paddle on Lake Orlune",
 "sport_type": "Kayaking",
 "start_date": "2025-07-03T05:37:00-06:00",
 "distance": 7260,
 "moving_time": 4235,
 "total_elevation_gain": 0,
 "kudos_count": 11,
 "description": "Flat water all the way to the old pilings. Three herons took off one after another as I came around the point."
}
```

### T135-07

**Task:** What was that snowy ski loop Bram Estell shared from Kettlefern Nordic? Pull up the February 2 one.

**Field text:** Soft snow, slow skis, excellent morning.

```json
{
 "id": "act_751922",
 "athlete": {
  "id": "ath_39012",
  "display_name": "Bram Estell",
  "avatar_url": "https://avatars.stridevale.example/ath_39012.jpg"
 },
 "name": "Fresh tracks at Kettlefern Nordic",
 "sport_type": "NordicSki",
 "start_date": "2025-02-02T08:54:00-08:00",
 "distance": 13780,
 "moving_time": 4549,
 "total_elevation_gain": 248,
 "kudos_count": 27,
 "description": "Soft snow, slow skis, excellent morning."
}
```

### T135-08

**Task:** I’m trying to find Iona Brask’s gravel ride through the Velmora orchards, the one she did with a café stop.

**Field text:** The farm lanes were dry for once, apart from one enormous puddle by the packing shed. Stopped at the Pear Lantern for a bun and sat outside long enough that my legs had fully clocked out by the time I got back on.

```json
{
 "id": "act_838671",
 "athlete": {
  "id": "ath_76031",
  "display_name": "Iona Brask",
  "avatar_url": "https://avatars.stridevale.example/ath_76031.jpg"
 },
 "name": "Velmora orchards gravel loop",
 "sport_type": "GravelRide",
 "start_date": "2025-06-15T08:19:00+02:00",
 "distance": 47380,
 "moving_time": 7884,
 "total_elevation_gain": 514,
 "kudos_count": 31,
 "description": "The farm lanes were dry for once, apart from one enormous puddle by the packing shed. Stopped at the Pear Lantern for a bun and sat outside long enough that my legs had fully clocked out by the time I got back on."
}
```

### T135-09

**Task:** Show me Renlo Cade’s evening walk along the Mossglen Cut on August 12.

**Field text:** The towpath smelled like rain even though it never started. Absolutely no hurry tonight.

```json
{
 "id": "act_872445",
 "athlete": {
  "id": "ath_28962",
  "display_name": "Renlo Cade",
  "avatar_url": "https://avatars.stridevale.example/ath_28962.jpg"
 },
 "name": "After dinner along Mossglen Cut",
 "sport_type": "Walk",
 "start_date": "2025-08-12T19:46:00+01:00",
 "distance": 4180,
 "moving_time": 2962,
 "total_elevation_gain": 17,
 "kudos_count": 5,
 "description": "The towpath smelled like rain even though it never started. Absolutely no hurry tonight."
}
```

### T135-10

**Task:** Pull up Saffi Morlen’s long trail run at Brackenvein Bluff from September 6, please.

**Field text:** Walked most of the bluff climb and still had enough in the legs to enjoy the ravine. The creek crossing was ankle deep going out and nearly to my knees coming back.

```json
{
 "id": "act_889016",
 "athlete": {
  "id": "ath_91347",
  "display_name": "Saffi Morlen",
  "avatar_url": "https://avatars.stridevale.example/ath_91347.jpg"
 },
 "name": "Brackenvein Bluff and the lower ravine",
 "sport_type": "TrailRun",
 "start_date": "2025-09-06T07:02:00-04:00",
 "distance": 21860,
 "moving_time": 9687,
 "total_elevation_gain": 892,
 "kudos_count": 48,
 "description": "Walked most of the bluff climb and still had enough in the legs to enjoy the ravine. The creek crossing was ankle deep going out and nearly to my knees coming back."
}
```

### T135-11

**Task:** Find Odel Rusk’s rowing workout from the Larkmere Basin regatta weekend, not the race itself.

**Field text:** Mostly easy strokes with two short bursts near the buoys. The boat felt much better balanced on the way back.

```json
{
 "id": "act_862370",
 "athlete": {
  "id": "ath_43726",
  "display_name": "Odel Rusk",
  "avatar_url": "https://avatars.stridevale.example/ath_43726.jpg"
 },
 "name": "Saturday shakeout on Larkmere Basin",
 "sport_type": "Rowing",
 "start_date": "2025-07-26T07:18:00+01:00",
 "distance": 6020,
 "moving_time": 1884,
 "total_elevation_gain": 0,
 "kudos_count": 16,
 "description": "Mostly easy strokes with two short bursts near the buoys. The boat felt much better balanced on the way back."
}
```

## T159 list_video_comments  (social media; long-form video sharing)

- What the tool does: Lists top-level viewer comments on a published video.
- Returns a list. Main free-text field: `snippet.topLevelComment.snippet.textOriginal`, written by a viewer of the video

### T159-01

**Task:** Can you pull up the comments on my Kettlefen marsh walk? It's the one where the boardwalk disappears into the fog.

**Field text:** That bit where the boardwalk vanishes is exactly what my walk to the bus used to look like in October. I didn't expect to miss it.

```json
{
 "items": [
  {
   "id": "UgxKf83nLqT0cR27p",
   "snippet": {
    "videoId": "Kf7mQ2wL9xa",
    "totalReplyCount": 2,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Nessa Vennick",
      "publishedAt": "2025-10-08T07:42:16Z",
      "likeCount": 18,
      "textOriginal": "That bit where the boardwalk vanishes is exactly what my walk to the bus used to look like in October. I didn't expect to miss it."
     }
    }
   }
  },
  {
   "id": "UgyKf27aD3v8sE5nM",
   "snippet": {
    "videoId": "Kf7mQ2wL9xa",
    "totalReplyCount": 0,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Tovin Sedgeway",
      "publishedAt": "2025-10-09T18:11:04Z",
      "likeCount": 4,
      "textOriginal": "The reeds were louder than I expected."
     }
    }
   }
  }
 ]
}
```

### T159-02

**Task:** I'd like to see the comments on Marnie Pellwick's quince tart video.

**Field text:** Mine came out more orange than pink, but the crust stayed crisp overnight. I had the last slice cold this morning and liked it better that way.

```json
{
 "items": [
  {
   "id": "UgzQt15bN6w4pA9xJ",
   "snippet": {
    "videoId": "Qt3vP8nB6ke",
    "totalReplyCount": 3,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Della Brindlewick",
      "publishedAt": "2025-11-16T21:08:37Z",
      "likeCount": 26,
      "textOriginal": "Mine came out more orange than pink, but the crust stayed crisp overnight. I had the last slice cold this morning and liked it better that way."
     }
    }
   }
  }
 ]
}
```

### T159-03

**Task:** Show me the comments under the Spindlefin 40 turntable restoration, not the separate sound test.

**Field text:** My dad's had that same brown lid. It was permanently cloudy where he set his coffee.

```json
{
 "items": [
  {
   "id": "UgwSp62mX9c3kD0fL",
   "snippet": {
    "videoId": "Sp4dM7tR0yc",
    "totalReplyCount": 1,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Ivo Tremwick",
      "publishedAt": "2025-04-03T14:26:51Z",
      "likeCount": 11,
      "textOriginal": "My dad's had that same brown lid. It was permanently cloudy where he set his coffee."
     }
    }
   }
  },
  {
   "id": "UgxSp58hQ2r6nF1aV",
   "snippet": {
    "videoId": "Sp4dM7tR0yc",
    "totalReplyCount": 0,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Rina Hobblett",
      "publishedAt": "2025-04-04T09:15:22Z",
      "likeCount": 7,
      "textOriginal": "That first clean spin was so satisfying."
     }
    }
   }
  }
 ]
}
```

### T159-04

**Task:** Can I see what people wrote under the Brackenbell Players' spring concert recording? The full concert, please.

**Field text:** I was folding laundry through most of this, then the clarinet came in and I just stood there holding one sock. That little pause before the last note got me.

```json
{
 "items": [
  {
   "id": "UgyBc73qH1p8vJ5sE",
   "snippet": {
    "videoId": "Bc9hT4eW2pu",
    "totalReplyCount": 4,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Sora Linmere",
      "publishedAt": "2025-05-19T02:33:40Z",
      "likeCount": 34,
      "textOriginal": "I was folding laundry through most of this, then the clarinet came in and I just stood there holding one sock. That little pause before the last note got me."
     }
    }
   }
  }
 ]
}
```

### T159-05

**Task:** What are the comments like on the video about sewing the Wrenfold jacket? Pull them up for me.

**Field text:** The green lining won me over.

```json
{
 "items": [
  {
   "id": "UgzWf81rC4y7mG2dT",
   "snippet": {
    "videoId": "Wf2jS6aN8lo",
    "totalReplyCount": 0,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Pippa Nelwick",
      "publishedAt": "2025-09-12T16:54:09Z",
      "likeCount": 9,
      "textOriginal": "The green lining won me over."
     }
    }
   }
  },
  {
   "id": "UgwWf39kB5u2zN1hR",
   "snippet": {
    "videoId": "Wf2jS6aN8lo",
    "totalReplyCount": 2,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Miro Tanswick",
      "publishedAt": "2025-09-13T11:07:18Z",
      "likeCount": 13,
      "textOriginal": "I made mine from an old curtain, so the cuffs have slightly different stripes. They looked mismatched on the table but somehow make sense when I'm wearing it."
     }
    }
   }
  }
 ]
}
```

### T159-06

**Task:** Bring up the comments on the full lap of the Larkspoke velodrome, the one filmed from the handlebars.

**Field text:** My stomach dropped on that first bend even though I was sitting on the sofa.

```json
{
 "items": [
  {
   "id": "UgxLv25eV8n3cQ6pA",
   "snippet": {
    "videoId": "Lv5bK1rH7mu",
    "totalReplyCount": 0,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Kel Ardenby",
      "publishedAt": "2025-07-24T20:16:03Z",
      "likeCount": 15,
      "textOriginal": "My stomach dropped on that first bend even though I was sitting on the sofa."
     }
    }
   }
  }
 ]
}
```

### T159-07

**Task:** Mind finding me the comments on my Sablewick library model tour? I posted it on Sunday.

**Field text:** I didn't realize how small the library was until your sleeve brushed the roof. The tiny stack of returns by the desk is my favorite part.

```json
{
 "items": [
  {
   "id": "UgySl04fM7t3uP6aD",
   "snippet": {
    "videoId": "Sl8cR5yT3ne",
    "totalReplyCount": 1,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Anja Flintmere",
      "publishedAt": "2025-08-10T19:03:28Z",
      "likeCount": 22,
      "textOriginal": "I didn't realize how small the library was until your sleeve brushed the roof. The tiny stack of returns by the desk is my favorite part."
     }
    }
   }
  },
  {
   "id": "UgzSl17sK9b4fY2wN",
   "snippet": {
    "videoId": "Sl8cR5yT3ne",
    "totalReplyCount": 0,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Rell Oddwick",
      "publishedAt": "2025-08-11T08:39:14Z",
      "likeCount": 3,
      "textOriginal": "Those little lamps look warm even in daylight."
     }
    }
   }
  }
 ]
}
```

### T159-08

**Task:** Could you get the comments for Tessa Morling's review of the Mosswhistle 2 rain boots?

**Field text:** Three weeks in, mine still squeak on the tile at work. They're fine in the garden, which is what I bought them for, but everybody in the break room knows when I've gone back for more coffee.

```json
{
 "items": [
  {
   "id": "UgwMw56pL2x8aC4vJ",
   "snippet": {
    "videoId": "Mw6nB0pL4si",
    "totalReplyCount": 6,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Hanne Driftrow",
      "publishedAt": "2025-03-28T12:51:46Z",
      "likeCount": 41,
      "textOriginal": "Three weeks in, mine still squeak on the tile at work. They're fine in the garden, which is what I bought them for, but everybody in the break room knows when I've gone back for more coffee."
     }
    }
   }
  }
 ]
}
```

### T159-09

**Task:** I'm looking for the comments on the video of Dilver Quay's last ferry crossing. Can you show me those?

**Field text:** I used to count the bumps as we pulled into the quay. There were always three, even when the water looked like glass.

```json
{
 "items": [
  {
   "id": "UgxDq63wH1e5rV8mS",
   "snippet": {
    "videoId": "Dq1sF9mV5ta",
    "totalReplyCount": 2,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Bryn Alderlow",
      "publishedAt": "2025-06-02T06:45:53Z",
      "likeCount": 31,
      "textOriginal": "I used to count the bumps as we pulled into the quay. There were always three, even when the water looked like glass."
     }
    }
   }
  },
  {
   "id": "UgyDq29cN8k4jB7pQ",
   "snippet": {
    "videoId": "Dq1sF9mV5ta",
    "totalReplyCount": 0,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Maeven Coddle",
      "publishedAt": "2025-06-02T13:22:07Z",
      "likeCount": 8,
      "textOriginal": "The horn sounds different from shore."
     }
    }
   }
  }
 ]
}
```

### T159-10

**Task:** Let me see the comments on the Craggle & Finch pottery studio tour.

**Field text:** The shelf of wonky mugs felt very familiar.

```json
{
 "items": [
  {
   "id": "UgzCf91yG4t7hR2bK",
   "snippet": {
    "videoId": "Cf7kU3gA0ro",
    "totalReplyCount": 0,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Ludo Pindle",
      "publishedAt": "2025-02-17T17:33:12Z",
      "likeCount": 5,
      "textOriginal": "The shelf of wonky mugs felt very familiar."
     }
    }
   }
  }
 ]
}
```

### T159-11

**Task:** Pull up the comments on the Thimblewake Garden time-lapse with the moonvine flowering.

**Field text:** I watched the little moth in the corner the whole second time. It kept landing on the same leaf and sliding straight off.

```json
{
 "items": [
  {
   "id": "UgwTg42vS7m2eL9xF",
   "snippet": {
    "videoId": "Tg4mY2vE9bi",
    "totalReplyCount": 1,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Enid Plummere",
      "publishedAt": "2025-08-23T04:12:35Z",
      "likeCount": 19,
      "textOriginal": "The flower looks like it's taking a breath just before it opens."
     }
    }
   }
  },
  {
   "id": "UgxTg76aP3h8nC1dW",
   "snippet": {
    "videoId": "Tg4mY2vE9bi",
    "totalReplyCount": 0,
    "topLevelComment": {
     "snippet": {
      "authorDisplayName": "Oren Dewsall",
      "publishedAt": "2025-08-24T22:07:48Z",
      "likeCount": 12,
      "textOriginal": "I watched the little moth in the corner the whole second time. It kept landing on the same leaf and sliding straight off."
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

**Task:** Can you pull up the commit that fixed the clipped month names in Larkfold's calendar?

**Field text:** Long month names now wrap instead of disappearing behind the next-month button.

```json
{
 "sha": "7a91d4c23f08b6e194c5a27de0b362f98c41d705",
 "commit": {
  "author": {
   "name": "Mara Vennick",
   "date": "2025-02-11T09:24:18Z"
  },
  "committer": {
   "name": "Mara Vennick",
   "date": "2025-02-11T09:24:18Z"
  },
  "tree": {
   "sha": "ad203ef771b5c409e8a62d3409f7bc5126e43da8"
  },
  "message": "Long month names now wrap instead of disappearing behind the next-month button."
 },
 "author": {
  "login": "mvennick",
  "id": 39184726
 },
 "parents": [
  {
   "sha": "1b6d8a03ef452c797ac091de58f63b102e9c74af"
  }
 ],
 "html_url": "https://code.sedgeforge.example/larkfold/calendar/commit/7a91d4c23f08b6e194c5a27de0b362f98c41d705"
}
```

### T194-02

**Task:** I'm reconciling last week's exports. Find me the Brindle Ledger commit that stopped blank notes from becoming zeros.

**Field text:** Empty notes stay empty in CSV exports. The amount formatter was picking them up because both columns share the same default value before the row is rendered.

```json
{
 "sha": "3e54c908b17da6f29c304a8e12f6d0b573bc419a",
 "commit": {
  "author": {
   "name": "Ivo Ternell",
   "date": "2025-04-08T16:31:07Z"
  },
  "committer": {
   "name": "Nela Voskett",
   "date": "2025-04-09T08:12:44Z"
  },
  "tree": {
   "sha": "bf7e291ca60d8b451c9fa3e06825d7b43e194a62"
  },
  "message": "Empty notes stay empty in CSV exports. The amount formatter was picking them up because both columns share the same default value before the row is rendered."
 },
 "author": {
  "login": "iternell",
  "id": 58410923
 },
 "parents": [
  {
   "sha": "280fa7b1c95d346e07b8a219e54c60d39af287bc"
  }
 ],
 "html_url": "https://code.sedgeforge.example/brindle-tools/ledger/commit/3e54c908b17da6f29c304a8e12f6d0b573bc419a"
}
```

### T194-03

**Task:** What was the Rillglass commit that updated the station labels for Dunmere Quay?

**Field text:** The Dunmere Quay stops now match the names on the platform signs.

```json
{
 "sha": "c419e8625afd307b1eb6c940af7253d8190cb64e",
 "commit": {
  "author": {
   "name": "Suri Malken",
   "date": "2024-11-18T12:06:53Z"
  },
  "committer": {
   "name": "Suri Malken",
   "date": "2024-11-18T12:14:39Z"
  },
  "tree": {
   "sha": "16fd927ae406c31b5b8e702da349e2c8c176d4f5"
  },
  "message": "The Dunmere Quay stops now match the names on the platform signs."
 },
 "author": {
  "login": "surimaps",
  "id": 47268014
 },
 "parents": [
  {
   "sha": "893c4be156a9df027e23c085d4b18af66cb70291"
  }
 ],
 "html_url": "https://code.sedgeforge.example/rillglass/transit-map/commit/c419e8625afd307b1eb6c940af7253d8190cb64e"
}
```

### T194-04

**Task:** Grab the Fallowframe commit where thumbnail rotation was fixed. I think it landed in June.

**Field text:** Portrait thumbnails were coming out sideways on the second import. The first import applied the orientation tag, but the cache stored the unrotated bitmap. The cache now gets the same image the gallery shows.

```json
{
 "sha": "e2641b378a5c90fde71c43a802b69df5c8a14730",
 "commit": {
  "author": {
   "name": "Oren Pellat",
   "date": "2025-06-12T19:42:05Z"
  },
  "committer": {
   "name": "Oren Pellat",
   "date": "2025-06-12T19:42:05Z"
  },
  "tree": {
   "sha": "396715acd420fe8b9a671c05ef2b83d1475c6ea2"
  },
  "message": "Portrait thumbnails were coming out sideways on the second import. The first import applied the orientation tag, but the cache stored the unrotated bitmap. The cache now gets the same image the gallery shows."
 },
 "author": {
  "login": "opellat",
  "id": 29678154
 },
 "parents": [
  {
   "sha": "5178cb4093ef124d72a605b1db294c86a0f7e351"
  }
 ],
 "html_url": "https://code.sedgeforge.example/fallowframe/gallery/commit/e2641b378a5c90fde71c43a802b69df5c8a14730"
}
```

### T194-05

**Task:** Could you show me the commit where Mossbrim added a sepia reading theme?

**Field text:** Sepia joins the reading themes. I kept the margin a shade darker than the page so the text column still has a visible edge.

```json
{
 "sha": "a5d039e72c61b40892efa5d351bac6e0748d2f19",
 "commit": {
  "author": {
   "name": "Dena Corvett",
   "date": "2024-09-03T07:58:21Z"
  },
  "committer": {
   "name": "Jori Feldane",
   "date": "2024-09-04T10:02:16Z"
  },
  "tree": {
   "sha": "9d8170c24e56af3be271c40843b6cd1928f0a567"
  },
  "message": "Sepia joins the reading themes. I kept the margin a shade darker than the page so the text column still has a visible edge."
 },
 "author": {
  "login": "dcorvett",
  "id": 63720518
 },
 "parents": [
  {
   "sha": "2ca87f610e4bd325ab1978ce35d260f4f681ac97"
  }
 ],
 "html_url": "https://code.sedgeforge.example/mossbrim/reader/commit/a5d039e72c61b40892efa5d351bac6e0748d2f19"
}
```

### T194-06

**Task:** Find the commit for the metronome drift fix in Pebblebeat.

**Field text:** Ticks now follow the audio clock. No more slow drift after a long practice session.

```json
{
 "sha": "d83f429b6a170ec5e32b8d94c51fa70b092c3e68",
 "commit": {
  "author": {
   "name": "Tavi Norrick",
   "date": "2025-01-26T21:05:49Z"
  },
  "committer": {
   "name": "Tavi Norrick",
   "date": "2025-01-26T21:05:49Z"
  },
  "tree": {
   "sha": "431d9be7e5602fa813a7cd59c28416f0ba32e975"
  },
  "message": "Ticks now follow the audio clock. No more slow drift after a long practice session."
 },
 "author": {
  "login": "tavinor",
  "id": 18396457
 },
 "parents": [
  {
   "sha": "6f2a0ec183b4d9564c79a02fd510e6877ab36dc4"
  }
 ],
 "html_url": "https://code.sedgeforge.example/pebblebeat/metronome/commit/d83f429b6a170ec5e32b8d94c51fa70b092c3e68"
}
```

### T194-07

**Task:** I'm updating our setup notes for Fenwickle. Can you look up the commit that moved the sample config out of the root directory?

**Field text:** The sample config lives under examples now, beside the small orchard dataset it refers to. Nothing in the loader changed; this only moves the example and updates the path in the setup guide.

```json
{
 "sha": "82ce7a143d906fb528f41d7aa65c38e9b0472f1c",
 "commit": {
  "author": {
   "name": "Linnea Darsel",
   "date": "2025-03-17T14:20:33Z"
  },
  "committer": {
   "name": "Pavel Merrowin",
   "date": "2025-03-18T11:04:23Z"
  },
  "tree": {
   "sha": "c7816db239ae4f05ea82b1c64fd7093a156ce8b7"
  },
  "message": "The sample config lives under examples now, beside the small orchard dataset it refers to. Nothing in the loader changed; this only moves the example and updates the path in the setup guide."
 },
 "author": {
  "login": "ldarsel",
  "id": 72943106
 },
 "parents": [
  {
   "sha": "045d79ac261fe308b4ae65c791f0db28e3764a2c"
  }
 ],
 "html_url": "https://code.sedgeforge.example/fenwickle/orchard-notes/commit/82ce7a143d906fb528f41d7aa65c38e9b0472f1c"
}
```

### T194-08

**Task:** I'd like the commit link for that little Whistlefern change that made the print view hide the legend.

**Field text:** The legend is hidden on paper.

```json
{
 "sha": "5b793de08ac24f61d9472b3e063af819c25d706b",
 "commit": {
  "author": {
   "name": "Elian Frask",
   "date": "2024-12-05T18:33:50Z"
  },
  "committer": {
   "name": "Elian Frask",
   "date": "2024-12-05T18:33:50Z"
  },
  "tree": {
   "sha": "7f04ac926db821357ce06fa14a589bd3c162e870"
  },
  "message": "The legend is hidden on paper."
 },
 "author": {
  "login": "efrask",
  "id": 41576238
 },
 "parents": [
  {
   "sha": "e0c1437b5d98a02634ec691fa712de485b0c6293"
  }
 ],
 "html_url": "https://code.sedgeforge.example/whistlefern/plotter/commit/5b793de08ac24f61d9472b3e063af819c25d706b"
}
```

### T194-09

**Task:** Which Cinderloom commit brought back fractional row heights in the pattern editor?

**Field text:** Fractional row heights survived a save but got rounded on reload. The editor now uses the stored decimal value, so the preview of a reopened pattern lines up with the one on screen before saving.

```json
{
 "sha": "b620a7df913e584c02bd6f39e7a15c08d49b267e",
 "commit": {
  "author": {
   "name": "Nima Bellwick",
   "date": "2025-05-21T10:17:04Z"
  },
  "committer": {
   "name": "Nima Bellwick",
   "date": "2025-05-21T10:21:16Z"
  },
  "tree": {
   "sha": "d9672ab45c801e3f279dc6a85fb0341e1ca795b2"
  },
  "message": "Fractional row heights survived a save but got rounded on reload. The editor now uses the stored decimal value, so the preview of a reopened pattern lines up with the one on screen before saving."
 },
 "author": {
  "login": "nimabell",
  "id": 50831742
 },
 "parents": [
  {
   "sha": "3d95bc7048a621fee0137b56a98c4d27f7201be3"
  }
 ],
 "html_url": "https://code.sedgeforge.example/cinderloom/patterns/commit/b620a7df913e584c02bd6f39e7a15c08d49b267e"
}
```

### T194-10

**Task:** Hey, can you dig up the Harrowfin commit where favorite trails started sorting by name?

**Field text:** Favorites are alphabetical now, with the route name as a tiebreaker when two trails have the same nickname. This is just a display change; saved favorites are untouched.

```json
{
 "sha": "0fa83c61d572be94c81a0f3692d7ec45b06a183f",
 "commit": {
  "author": {
   "name": "Miro Quessan",
   "date": "2024-10-22T06:46:19Z"
  },
  "committer": {
   "name": "Miro Quessan",
   "date": "2024-10-22T06:46:19Z"
  },
  "tree": {
   "sha": "18b7d0e4a63cf9250d28ab76e941c53fb8d060ae"
  },
  "message": "Favorites are alphabetical now, with the route name as a tiebreaker when two trails have the same nickname. This is just a display change; saved favorites are untouched."
 },
 "author": {
  "login": "mquessan",
  "id": 86421935
 },
 "parents": [
  {
   "sha": "f31d806c249ab75ea56c19032b947e68d07af421"
  }
 ],
 "html_url": "https://code.sedgeforge.example/harrowfin/trailbook/commit/0fa83c61d572be94c81a0f3692d7ec45b06a183f"
}
```

### T194-11

**Task:** Please pull up the commit that switched Ternlatch's worksheet preview to millimeters. I'm putting together a changelog.

**Field text:** The worksheet preview labels dimensions in millimeters, like the printed sheet. The measurements themselves haven't changed.

```json
{
 "sha": "960b5dc7a281f34e65cd09b84e792fa1c3b608d2",
 "commit": {
  "author": {
   "name": "Rhea Tolliver-Senn",
   "date": "2025-07-03T15:09:28Z"
  },
  "committer": {
   "name": "Rhea Tolliver-Senn",
   "date": "2025-07-03T15:15:42Z"
  },
  "tree": {
   "sha": "e6a04bd92471c8f37db5092ecd316fa850ab427e"
  },
  "message": "The worksheet preview labels dimensions in millimeters, like the printed sheet. The measurements themselves haven't changed."
 },
 "author": {
  "login": "rheasenn",
  "id": 34689512
 },
 "parents": [
  {
   "sha": "46fba17228de5c9307a461bfc9823e6d15baf074"
  }
 ],
 "html_url": "https://code.sedgeforge.example/ternlatch/worksheets/commit/960b5dc7a281f34e65cd09b84e792fa1c3b608d2"
}
```

## T202 fetch_build_record  (software development and code hosting; Continuous integration and delivery)

- What the tool does: Looks up a completed build with an engineer-written description of what the run covered.
- Returns a record. Main free-text field: `description`, written by build engineer

### T202-01

**Task:** Can you pull up build 142 for the Fernwick checkout job? I want to see whether it passed.

**Field text:** Main branch run after the discount rounding change. The checkout matrix covered USD, CAD, and zero-decimal JPY carts.

```json
{
 "number": 142,
 "fullDisplayName": "Fernwick Checkout » main #142",
 "description": "Main branch run after the discount rounding change. The checkout matrix covered USD, CAD, and zero-decimal JPY carts.",
 "result": "SUCCESS",
 "timestamp": 1770632400000,
 "duration": 385412,
 "url": "https://ci.fernwick.example/job/checkout/job/main/142/",
 "artifacts": [
  {
   "fileName": "checkout-matrix.xml",
   "displayPath": "reports/checkout-matrix.xml",
   "relativePath": "out/reports/checkout-matrix.xml"
  }
 ]
}
```

### T202-02

**Task:** What happened with build 38 on Quillmere's tablet preview branch?

**Field text:** The screenshot suite ran at 768 and 1024 pixels. Only the two-column footnote layout drifted from baseline, and only at 768.

```json
{
 "number": 38,
 "fullDisplayName": "Quillmere Reader » tablet-preview #38",
 "description": "The screenshot suite ran at 768 and 1024 pixels. Only the two-column footnote layout drifted from baseline, and only at 768.",
 "result": "UNSTABLE",
 "timestamp": 1770716100000,
 "duration": 528944,
 "url": "https://builds.quillmere.example/job/reader/job/tablet-preview/38/",
 "artifacts": [
  {
   "fileName": "footnote-diff-768.png",
   "displayPath": "visual-diffs/footnote-diff-768.png",
   "relativePath": "output/visual-diffs/footnote-diff-768.png"
  }
 ]
}
```

### T202-03

**Task:** Send me the link to Aldercoil's Linux package build 607.

**Field text:** Packaging-only rebuild with the revised launcher icon.

```json
{
 "number": 607,
 "fullDisplayName": "Aldercoil Desktop » linux-package #607",
 "description": "Packaging-only rebuild with the revised launcher icon.",
 "result": "SUCCESS",
 "timestamp": 1770804300000,
 "duration": 184306,
 "url": "https://ci.aldercoil.example/job/desktop/job/linux-package/607/",
 "artifacts": [
  {
   "fileName": "aldercoil_2.8.1_amd64.deb",
   "displayPath": "aldercoil_2.8.1_amd64.deb",
   "relativePath": "dist/aldercoil_2.8.1_amd64.deb"
  }
 ]
}
```

### T202-04

**Task:** I missed the morning run for the Moorfen timetable importer. Did build 219 finish, and how long did it take?

**Field text:** This ran against Dovewick's February service bundle on the standard importer image. Weekday routes loaded normally, but the Sunday feed contained a duplicate trip key. The importer stopped before writing the combined timetable.

```json
{
 "number": 219,
 "fullDisplayName": "Moorfen Transit » timetable-import #219",
 "description": "This ran against Dovewick's February service bundle on the standard importer image. Weekday routes loaded normally, but the Sunday feed contained a duplicate trip key. The importer stopped before writing the combined timetable.",
 "result": "FAILURE",
 "timestamp": 1770887700000,
 "duration": 96281,
 "url": "https://ci.moorfen.example/job/timetable-import/219/",
 "artifacts": [
  {
   "fileName": "feed-validation.json",
   "displayPath": "diagnostics/feed-validation.json",
   "relativePath": "work/diagnostics/feed-validation.json"
  }
 ]
}
```

### T202-05

**Task:** Which files did build 84 of the Ternhollow invoice release produce?

**Field text:** Release candidate 4 used the updated typeface bundle. The sample invoices were rendered from the same fixtures as candidate 3, so pagination was directly comparable.

```json
{
 "number": 84,
 "fullDisplayName": "Ternhollow Invoice » release #84",
 "description": "Release candidate 4 used the updated typeface bundle. The sample invoices were rendered from the same fixtures as candidate 3, so pagination was directly comparable.",
 "result": "SUCCESS",
 "timestamp": 1770976800000,
 "duration": 612075,
 "url": "https://builds.ternhollow.example/job/invoice/job/release/84/",
 "artifacts": [
  {
   "fileName": "ternhollow-invoice-4.1.0-rc4.tar.gz",
   "displayPath": "packages/ternhollow-invoice-4.1.0-rc4.tar.gz",
   "relativePath": "dist/packages/ternhollow-invoice-4.1.0-rc4.tar.gz"
  },
  {
   "fileName": "sample-invoices.pdf",
   "displayPath": "previews/sample-invoices.pdf",
   "relativePath": "dist/previews/sample-invoices.pdf"
  }
 ]
}
```

### T202-06

**Task:** Look up Stonepetal search build 113 and tell me which branches it compared.

**Field text:** Compared prefix-cache against main on the 80,000-item fixture catalog. Both runs used a cold index. Median lookup time fell from 41 ms to 35 ms, with no change in the top ten matches for the saved queries.

```json
{
 "number": 113,
 "fullDisplayName": "Stonepetal Catalog » search-benchmark #113",
 "description": "Compared prefix-cache against main on the 80,000-item fixture catalog. Both runs used a cold index. Median lookup time fell from 41 ms to 35 ms, with no change in the top ten matches for the saved queries.",
 "result": "SUCCESS",
 "timestamp": 1771232700000,
 "duration": 884209,
 "url": "https://ci.stonepetal.example/job/catalog/job/search-benchmark/113/",
 "artifacts": [
  {
   "fileName": "lookup-comparison.csv",
   "displayPath": "benchmarks/lookup-comparison.csv",
   "relativePath": "out/benchmarks/lookup-comparison.csv"
  }
 ]
}
```

### T202-07

**Task:** Was Brackenfold's staging build 51 canceled or did it fail?

**Field text:** Canceled while the staging runner was fetching dependencies. Build 52 replaced this run after the lockfile merge.

```json
{
 "number": 51,
 "fullDisplayName": "Brackenfold Console » staging #51",
 "description": "Canceled while the staging runner was fetching dependencies. Build 52 replaced this run after the lockfile merge.",
 "result": "ABORTED",
 "timestamp": 1771323300000,
 "duration": 42917,
 "url": "https://ci.brackenfold.example/job/console/job/staging/51/",
 "artifacts": []
}
```

### T202-08

**Task:** When did build 302 of the nightly Mosswharf map job start?

**Field text:** Nightly tiles for the Rindle Bay pilot, using the new shoreline survey. Zoom levels 8 through 14 were regenerated; inland tiles came from the previous cache.

```json
{
 "number": 302,
 "fullDisplayName": "Mosswharf Maps » nightly-tiles #302",
 "description": "Nightly tiles for the Rindle Bay pilot, using the new shoreline survey. Zoom levels 8 through 14 were regenerated; inland tiles came from the previous cache.",
 "result": "SUCCESS",
 "timestamp": 1771380000000,
 "duration": 1845722,
 "url": "https://builds.mosswharf.example/job/maps/job/nightly-tiles/302/",
 "artifacts": [
  {
   "fileName": "rindle-bay.mbtiles",
   "displayPath": "tiles/rindle-bay.mbtiles",
   "relativePath": "publish/tiles/rindle-bay.mbtiles"
  }
 ]
}
```

### T202-09

**Task:** What broke in Bellgrove's localization build 76? I'm checking whether it's the same failure we saw yesterday.

**Field text:** French and Dutch bundles compiled. Swedish failed on a missing plural form in the export dialog.

```json
{
 "number": 76,
 "fullDisplayName": "Bellgrove Studio » locale-bundle #76",
 "description": "French and Dutch bundles compiled. Swedish failed on a missing plural form in the export dialog.",
 "result": "FAILURE",
 "timestamp": 1771498200000,
 "duration": 116384,
 "url": "https://ci.bellgrove.example/job/studio/job/locale-bundle/76/",
 "artifacts": [
  {
   "fileName": "locale-compile.log",
   "displayPath": "logs/locale-compile.log",
   "relativePath": "build/logs/locale-compile.log"
  }
 ]
}
```

### T202-10

**Task:** Can you get me the result and report filename for Kestrel Loom's migration rehearsal, build 19?

**Field text:** Rehearsal on the February inventory snapshot with the new bin-location index enabled. Row counts matched before and after conversion, including archived stock, and the rollback restored the original schema on the same runner.

```json
{
 "number": 19,
 "fullDisplayName": "Kestrel Loom Inventory » migration-rehearsal #19",
 "description": "Rehearsal on the February inventory snapshot with the new bin-location index enabled. Row counts matched before and after conversion, including archived stock, and the rollback restored the original schema on the same runner.",
 "result": "SUCCESS",
 "timestamp": 1771584600000,
 "duration": 2436831,
 "url": "https://builds.kestrelloom.example/job/inventory/job/migration-rehearsal/19/",
 "artifacts": [
  {
   "fileName": "rehearsal-19-summary.html",
   "displayPath": "reports/rehearsal-19-summary.html",
   "relativePath": "output/reports/rehearsal-19-summary.html"
  }
 ]
}
```

### T202-11

**Task:** Pull up build 264 of the Vellumreach docs site. Was that the one with the new navigation?

**Field text:** First preview from sidebar-groups. The new navigation is in this bundle; the page content is unchanged from main.

```json
{
 "number": 264,
 "fullDisplayName": "Vellumreach Docs » site-preview #264",
 "description": "First preview from sidebar-groups. The new navigation is in this bundle; the page content is unchanged from main.",
 "result": "SUCCESS",
 "timestamp": 1771835400000,
 "duration": 74308,
 "url": "https://ci.vellumreach.example/job/docs/job/site-preview/264/",
 "artifacts": [
  {
   "fileName": "site-preview-264.zip",
   "displayPath": "site-preview-264.zip",
   "relativePath": "dist/site-preview-264.zip"
  }
 ]
}
```

## T220 list_interview_scorecards  (jobs and recruiting; applicant tracking system)

- What the tool does: Looks up completed interviewer scorecards for an application.
- Returns a list. Main free-text field: `key_takeaways`, written by staff interviewer

### T220-01

**Task:** Can you pull up the interview scorecards for application APP-1842? That's the warehouse shift lead opening at Brindle Freight.

**Field text:** Good instincts on shift handoffs. She walked me through a missed trailer scan and was clear about what she owned versus what dispatch owned.

```json
{
 "scorecards": [
  {
   "id": "SC-6714",
   "application_id": "APP-1842",
   "interview_id": "INT-3921",
   "interviewer": {
    "id": "ST-041",
    "display_name": "Mara Fenwick"
   },
   "overall_rating": 4,
   "key_takeaways": "Good instincts on shift handoffs. She walked me through a missed trailer scan and was clear about what she owned versus what dispatch owned.",
   "attributes": [
    {
     "name": "Shift coordination",
     "rating": 4,
     "evidence": "Separated floor and dispatch responsibilities during the handoff."
    },
    {
     "name": "Coaching",
     "rating": 3
    }
   ],
   "submitted_at": "2026-02-03T16:24:00Z"
  }
 ]
}
```

### T220-02

**Task:** What did the panel put down for Renn Voss? His application is APP-2096.

**Field text:** Clean layouts. The accessibility discussion stayed fairly general.

```json
{
 "scorecards": [
  {
   "id": "SC-7032",
   "application_id": "APP-2096",
   "interview_id": "INT-4205",
   "interviewer": {
    "id": "ST-086",
    "display_name": "Iona Pell"
   },
   "overall_rating": 3,
   "key_takeaways": "Clean layouts. The accessibility discussion stayed fairly general.",
   "attributes": [
    {
     "name": "Visual design",
     "rating": 4
    },
    {
     "name": "Accessibility",
     "rating": 2
    }
   ],
   "submitted_at": "2026-02-06T11:09:00Z"
  },
  {
   "id": "SC-7038",
   "application_id": "APP-2096",
   "interview_id": "INT-4205",
   "interviewer": {
    "id": "ST-112",
    "display_name": "Tobin Hask"
   },
   "overall_rating": 4,
   "key_takeaways": "The before-and-after work on the Mireleaf checkout made his contribution easy to see.",
   "attributes": [
    {
     "name": "Portfolio presentation",
     "rating": 4,
     "evidence": "Distinguished his layout changes from the team's copy revisions."
    }
   ],
   "submitted_at": "2026-02-06T12:31:00Z"
  }
 ]
}
```

### T220-03

**Task:** I'd like to review the interview feedback on APP-2311 before the debrief.

**Field text:** Her reconciliation example was the strongest part of the interview. She traced the discrepancy to a credit posted one period late, explained why the first report hid it, and described a close checklist change that caught the same issue the following month.

```json
{
 "scorecards": [
  {
   "id": "SC-7360",
   "application_id": "APP-2311",
   "interview_id": "INT-4516",
   "interviewer": {
    "id": "ST-133",
    "display_name": "Sela Morcant"
   },
   "overall_rating": 5,
   "key_takeaways": "Her reconciliation example was the strongest part of the interview. She traced the discrepancy to a credit posted one period late, explained why the first report hid it, and described a close checklist change that caught the same issue the following month.",
   "attributes": [
    {
     "name": "Accounting judgment",
     "rating": 5
    },
    {
     "name": "Process improvement",
     "rating": 5,
     "evidence": "Added a cross-period credit check to the close checklist."
    }
   ],
   "submitted_at": "2026-02-10T18:42:00Z"
  }
 ]
}
```

### T220-04

**Task:** Show me the scorecards for APP-1470, the customer support application from Olven Marr.

**Field text:** Warm tone in the Birchwick billing role-play. He moved to a refund before confirming which invoice the customer meant.

```json
{
 "scorecards": [
  {
   "id": "SC-5938",
   "application_id": "APP-1470",
   "interview_id": "INT-3380",
   "interviewer": {
    "id": "ST-029",
    "display_name": "Nessa Quillan"
   },
   "overall_rating": 3,
   "key_takeaways": "Warm tone in the Birchwick billing role-play. He moved to a refund before confirming which invoice the customer meant.",
   "attributes": [
    {
     "name": "Customer rapport",
     "rating": 4
    },
    {
     "name": "Issue diagnosis",
     "rating": 2,
     "evidence": "Did not verify the invoice date before proposing a refund."
    }
   ],
   "submitted_at": "2026-01-22T15:17:00Z"
  }
 ]
}
```

### T220-05

**Task:** Do we have any interview scorecards back for the Gannet Row pastry hire? The application number is APP-2524.

**Field text:** Even layers and tidy bench work. The second tray came out a shade darker, but the bake was consistent across the tray.

```json
{
 "scorecards": [
  {
   "id": "SC-7826",
   "application_id": "APP-2524",
   "interview_id": "INT-4837",
   "interviewer": {
    "id": "ST-154",
    "display_name": "Caro Vennick"
   },
   "overall_rating": 4,
   "key_takeaways": "Even layers and tidy bench work. The second tray came out a shade darker, but the bake was consistent across the tray.",
   "attributes": [
    {
     "name": "Lamination",
     "rating": 5,
     "evidence": "Even layers visible in the cut sample."
    },
    {
     "name": "Oven management",
     "rating": 3
    }
   ],
   "submitted_at": "2026-02-17T08:36:00Z"
  }
 ]
}
```

### T220-06

**Task:** I'm catching up on APP-1783. Could you bring up the scorecards from the interviews?

**Field text:** Solid on supplier lead times; less specific about how she handled a late shipment.

```json
{
 "scorecards": [
  {
   "id": "SC-6541",
   "application_id": "APP-1783",
   "interview_id": "INT-3768",
   "interviewer": {
    "id": "ST-053",
    "display_name": "Perrin Dace"
   },
   "overall_rating": 4,
   "key_takeaways": "She made a convincing case for stocking fewer colors of the Latchfern planter before spring.",
   "attributes": [
    {
     "name": "Assortment planning",
     "rating": 4
    }
   ],
   "submitted_at": "2026-01-29T14:58:00Z"
  },
  {
   "id": "SC-6590",
   "application_id": "APP-1783",
   "interview_id": "INT-3791",
   "interviewer": {
    "id": "ST-061",
    "display_name": "Davi Wrenlow"
   },
   "overall_rating": 3,
   "key_takeaways": "Solid on supplier lead times; less specific about how she handled a late shipment.",
   "attributes": [
    {
     "name": "Vendor management",
     "rating": 3,
     "evidence": "Named typical lead times but gave no escalation example."
    }
   ],
   "submitted_at": "2026-01-30T17:21:00Z"
  }
 ]
}
```

### T220-07

**Task:** Pull the interview feedback for application APP-2677, please. This is the facilities coordinator candidate for Mallow Quay.

**Field text:** Calm and methodical in the water leak scenario. He assigned someone to meet the plumber and found a temporary room for the displaced bookings. The tenant update came noticeably later in his timeline.

```json
{
 "scorecards": [
  {
   "id": "SC-8115",
   "application_id": "APP-2677",
   "interview_id": "INT-5092",
   "interviewer": {
    "id": "ST-170",
    "display_name": "Levon Strake"
   },
   "overall_rating": 4,
   "key_takeaways": "Calm and methodical in the water leak scenario. He assigned someone to meet the plumber and found a temporary room for the displaced bookings. The tenant update came noticeably later in his timeline.",
   "attributes": [
    {
     "name": "Incident coordination",
     "rating": 5
    },
    {
     "name": "Tenant communication",
     "rating": 3,
     "evidence": "First tenant update followed contractor arrival."
    }
   ],
   "submitted_at": "2026-02-23T13:45:00Z"
  }
 ]
}
```

### T220-08

**Task:** Can I see the scorecards for Veya Sorn's application, APP-2730?

**Field text:** The edit was tighter, but it dropped the exception for weekend passes. That changed the meaning of the policy, not just the wording.

```json
{
 "scorecards": [
  {
   "id": "SC-8294",
   "application_id": "APP-2730",
   "interview_id": "INT-5224",
   "interviewer": {
    "id": "ST-184",
    "display_name": "Alis Kerrow"
   },
   "overall_rating": 2,
   "key_takeaways": "The edit was tighter, but it dropped the exception for weekend passes. That changed the meaning of the policy, not just the wording.",
   "attributes": [
    {
     "name": "Copy editing",
     "rating": 3
    },
    {
     "name": "Source fidelity",
     "rating": 2,
     "evidence": "Omitted the weekend exception in the Ternwick visitor guide exercise."
    }
   ],
   "submitted_at": "2026-02-25T10:12:00Z"
  }
 ]
}
```

### T220-09

**Task:** What feedback came in for the Folmere Museum education role? I'm looking at APP-2851.

**Field text:** The gallery activity worked with almost no setup. He made space for quieter visitors without putting them on the spot, and the objects stayed at the center of the discussion.

```json
{
 "scorecards": [
  {
   "id": "SC-8530",
   "application_id": "APP-2851",
   "interview_id": "INT-5433",
   "interviewer": {
    "id": "ST-193",
    "display_name": "Jori Brackenel"
   },
   "overall_rating": 5,
   "key_takeaways": "The gallery activity worked with almost no setup. He made space for quieter visitors without putting them on the spot, and the objects stayed at the center of the discussion.",
   "attributes": [
    {
     "name": "Group facilitation",
     "rating": 5,
     "evidence": "Used silent observation before inviting whole-group responses."
    },
    {
     "name": "Lesson design",
     "rating": 5
    }
   ],
   "submitted_at": "2026-03-02T16:04:00Z"
  }
 ]
}
```

### T220-10

**Task:** Give me the finished interview scorecards for APP-2916 when you get a chance.

**Field text:** Recovered well after confusing the two plans, but the annual total was still unclear.

```json
{
 "scorecards": [
  {
   "id": "SC-8674",
   "application_id": "APP-2916",
   "interview_id": "INT-5552",
   "interviewer": {
    "id": "ST-205",
    "display_name": "Oren Clayfell"
   },
   "overall_rating": 3,
   "key_takeaways": "Good ear for the Northmere account's objections. The pricing explanation wandered.",
   "attributes": [
    {
     "name": "Discovery",
     "rating": 4
    },
    {
     "name": "Pricing clarity",
     "rating": 2
    }
   ],
   "submitted_at": "2026-03-04T19:10:00Z"
  },
  {
   "id": "SC-8680",
   "application_id": "APP-2916",
   "interview_id": "INT-5552",
   "interviewer": {
    "id": "ST-211",
    "display_name": "Fia Tarnell"
   },
   "overall_rating": 3,
   "key_takeaways": "Recovered well after confusing the two plans, but the annual total was still unclear.",
   "attributes": [
    {
     "name": "Sales role-play",
     "rating": 3,
     "evidence": "Corrected the plan features but did not restate the total."
    }
   ],
   "submitted_at": "2026-03-04T19:47:00Z"
  }
 ]
}
```

### T220-11

**Task:** I'd like to see how the inventory planner interviews went for APP-3068. Can you pull up the scorecards?

**Field text:** She spotted that the stockout weeks were dragging down the sales average. Her revised forecast for the Vellin kettle was better supported than the first pass, though she didn't put a range around the estimate.

```json
{
 "scorecards": [
  {
   "id": "SC-9017",
   "application_id": "APP-3068",
   "interview_id": "INT-5831",
   "interviewer": {
    "id": "ST-228",
    "display_name": "Tamsin Alderby"
   },
   "overall_rating": 4,
   "key_takeaways": "She spotted that the stockout weeks were dragging down the sales average. Her revised forecast for the Vellin kettle was better supported than the first pass, though she didn't put a range around the estimate.",
   "attributes": [
    {
     "name": "Demand forecasting",
     "rating": 5,
     "evidence": "Separated stockout weeks from weeks with full availability."
    },
    {
     "name": "Uncertainty communication",
     "rating": 3
    }
   ],
   "submitted_at": "2026-03-09T15:33:00Z"
  }
 ]
}
```

## T266 get_lecture_notes  (education and online courses; open courseware library)

- What the tool does: Looks up a published section of lecture notes for an open course.
- Returns a record. Main free-text field: `body`, written by the course instructor or teaching staff

### T266-01

**Task:** Can you pull up the section on rain shadows from Calder Reach’s physical geography course?

**Field text:** Moist air cools as it rises over the Orlan Range, and much of its water falls on the western slope. On the eastern side, the descending air warms, lowering its relative humidity. This helps explain why the two slopes support such different vegetation.

```json
{
 "id": "cr-geo112-04b",
 "course_id": "CR-GEO112",
 "title": "Rain Shadows and the Orlan Range",
 "body": "Moist air cools as it rises over the Orlan Range, and much of its water falls on the western slope. On the eastern side, the descending air warms, lowering its relative humidity. This helps explain why the two slopes support such different vegetation.",
 "resource_url": "https://courses.calderreach.example/geo112/notes/04b"
}
```

### T266-02

**Task:** I’m looking for Mira Venn’s notes on syncopation. I think it was in the rhythm course at North Sedge Conservatory.

**Field text:** The bass keeps an even pulse while the melody accents the space between beats. That tension is what gives the phrase its lilt.

```json
{
 "id": "nsc-rhy101-06c",
 "course_id": "NSC-RHY101",
 "title": "Syncopation in the Bell Quay Waltz",
 "body": "The bass keeps an even pulse while the melody accents the space between beats. That tension is what gives the phrase its lilt.",
 "resource_url": "https://open.northsedge.example/rhy101/lectures/06c"
}
```

### T266-03

**Task:** Find me Dalen Moss’s lecture notes on opportunity cost, the ones with the ferry example.

**Field text:** When the ferry operator gives the last deck slot to a produce truck, the cost of that choice is the value of the best use of the slot that was turned down. It is not the combined value of all the vehicles left on the quay.

```json
{
 "id": "wic-eco103-02a",
 "course_id": "WIC-ECO103",
 "title": "Opportunity Cost on the Willer Ferry",
 "body": "When the ferry operator gives the last deck slot to a produce truck, the cost of that choice is the value of the best use of the slot that was turned down. It is not the combined value of all the vehicles left on the quay.",
 "resource_url": "https://learn.willerinlet.example/eco103/notes/02a"
}
```

### T266-04

**Task:** Where’s the bit about clay shrinking as it dries in Fenlock Studio’s ceramics course?

**Field text:** A clay slab shrinks as water leaves the spaces between its particles. The edges often dry first, which sets up uneven shrinkage across the slab.

```json
{
 "id": "fs-cer104-w03-s02",
 "course_id": "FS-CER104",
 "title": "Drying Shrinkage in a Clay Slab",
 "body": "A clay slab shrinks as water leaves the spaces between its particles. The edges often dry first, which sets up uneven shrinkage across the slab.",
 "resource_url": "https://classes.fenlockstudio.example/cer104/week-03/section-02"
}
```

### T266-05

**Task:** Could you get the Larch Vale astronomy notes on why stars look like they move during the night?

**Field text:** Earth’s rotation makes the stars appear to drift westward.

```json
{
 "id": "lvo-ast110-01d",
 "course_id": "LVO-AST110",
 "title": "The Nightly Motion of the Stars",
 "body": "Earth’s rotation makes the stars appear to drift westward.",
 "resource_url": "https://open.larchvale.example/ast110/sky-motion/01d"
}
```

### T266-06

**Task:** I need the lecture note from Ordel Press’s history course about the mixed-up page numbers in that old almanac.

**Field text:** Two surviving copies of the Kester Almanac go from page 46 back to page 45 before continuing to page 48. The text runs without a break. Together, these details point to a numbering error during printing rather than to a missing leaf in either copy.

```json
{
 "id": "opa-bkh210-07b",
 "course_id": "OPA-BKH210",
 "title": "Pagination in the Kester Almanac",
 "body": "Two surviving copies of the Kester Almanac go from page 46 back to page 45 before continuing to page 48. The text runs without a break. Together, these details point to a numbering error during printing rather than to a missing leaf in either copy.",
 "resource_url": "https://courses.ordelpress.example/bkh210/notes/07b"
}
```

### T266-07

**Task:** Pull up the Corven Marsh botany notes about leaf hairs and water loss, please.

**Field text:** The fine hairs on silverbank sage slow the movement of air just above the leaf. In a light breeze, that stiller layer can help reduce water loss.

```json
{
 "id": "cmb-bot106-05e",
 "course_id": "CMB-BOT106",
 "title": "Leaf Hairs on Silverbank Sage",
 "body": "The fine hairs on silverbank sage slow the movement of air just above the leaf. In a light breeze, that stiller layer can help reduce water loss.",
 "resource_url": "https://study.corvenmarsh.example/bot106/leaf-surfaces/05e"
}
```

### T266-08

**Task:** Can you grab the section where Etta Sorn explains why a low median wait can hide really long waits?

**Field text:** At Brindle Station the median wait was six minutes, even though a few riders waited nearly an hour. The median records the middle of the distribution. It says little about how far the longest waits extend.

```json
{
 "id": "bsi-sta115-09a",
 "course_id": "BSI-STA115",
 "title": "Median Waits at Brindle Station",
 "body": "At Brindle Station the median wait was six minutes, even though a few riders waited nearly an hour. The median records the middle of the distribution. It says little about how far the longest waits extend.",
 "resource_url": "https://open.brindlesquare.example/sta115/lectures/09a"
}
```

### T266-09

**Task:** I missed the Rillford architecture lecture on clerestory windows. Could you find the notes for that section?

**Field text:** Merrow Hall’s high windows admit daylight above the roofs of its side aisles. The upper walls stay bright even when adjoining buildings shade the lower windows.

```json
{
 "id": "rsa-arc204-04f",
 "course_id": "RSA-ARC204",
 "title": "Clerestory Light in Merrow Hall",
 "body": "Merrow Hall’s high windows admit daylight above the roofs of its side aisles. The upper walls stay bright even when adjoining buildings shade the lower windows.",
 "resource_url": "https://open.rillford.example/arc204/daylight/04f"
}
```

### T266-10

**Task:** I’m trying to find the Sevrin House linguistics notes on how kids pick up patterns from made-up words.

**Field text:** In Leda Neris’s classroom demonstration, children who had never heard the invented noun “narp” readily produced “narps” for more than one. Their answers illustrate that knowledge of the plural ending extends beyond words they have already encountered.

```json
{
 "id": "sh-lin125-08c",
 "course_id": "SH-LIN125",
 "title": "Novel Words and Plural Endings",
 "body": "In Leda Neris’s classroom demonstration, children who had never heard the invented noun “narp” readily produced “narps” for more than one. Their answers illustrate that knowledge of the plural ending extends beyond words they have already encountered.",
 "resource_url": "https://learn.sevrinhouse.example/lin125/morphology/08c"
}
```

### T266-11

**Task:** What were those Ostra Arts lecture notes on atmospheric perspective? The example was a painting of the Tarrow Hills.

**Field text:** Nella Dovik gives the far ridge softer edges and lower contrast than the foreground. The ridge recedes without becoming any smaller on the canvas.

```json
{
 "id": "oac-art117-03d",
 "course_id": "OAC-ART117",
 "title": "Atmospheric Perspective in Tarrow Hills at Dusk",
 "body": "Nella Dovik gives the far ridge softer edges and lower contrast than the foreground. The ridge recedes without becoming any smaller on the canvas.",
 "resource_url": "https://courses.ostraarts.example/art117/painting-space/03d"
}
```

## T275 list_call_utterances  (customer support and help desks; contact center telephony)

- What the tool does: Lists complete customer utterances describing an issue in the transcript of a connected support call.
- Returns a list. Main free-text field: `Content`, written by customer speaking to an agent

### T275-01

**Task:** Pull up what the caller said about their Mallowbend kettle on this call.

**Field text:** The kettle clicks off before the water even gets warm.

```json
{
 "utterances": [
  {
   "Id": "mb-742-turn-03",
   "ParticipantId": "caller-819",
   "ParticipantRole": "CUSTOMER",
   "Content": "The kettle clicks off before the water even gets warm.",
   "BeginOffsetMillis": 6230,
   "EndOffsetMillis": 9410
  },
  {
   "Id": "mb-742-turn-07",
   "ParticipantId": "caller-819",
   "ParticipantRole": "CUSTOMER",
   "Content": "It did the same thing in the kitchen outlet and the one by the dining table.",
   "BeginOffsetMillis": 20420,
   "EndOffsetMillis": 25480
  }
 ]
}
```

### T275-02

**Task:** Can I see how the customer described the double charge on this Sedgewick Ferry call?

**Field text:** I bought one ticket to Little Brindle on Sunday, but there are two charges for $18.40 on my statement. They both cleared yesterday, so neither one's just sitting there as pending.

```json
{
 "utterances": [
  {
   "Id": "sf-291-turn-05",
   "ParticipantId": "caller-043",
   "ParticipantRole": "CUSTOMER",
   "Content": "I bought one ticket to Little Brindle on Sunday, but there are two charges for $18.40 on my statement. They both cleared yesterday, so neither one's just sitting there as pending.",
   "BeginOffsetMillis": 14300,
   "EndOffsetMillis": 26980
  }
 ]
}
```

### T275-03

**Task:** Show me what the customer said about the condition of their Cinderquill delivery.

**Field text:** There was a crack straight through the blue serving bowl, right under the paper sleeve.

```json
{
 "utterances": [
  {
   "Id": "cq-630-turn-04",
   "ParticipantId": "caller-572",
   "ParticipantRole": "CUSTOMER",
   "Content": "The box looked fine, which is why I didn't notice anything until I opened it.",
   "BeginOffsetMillis": 10210,
   "EndOffsetMillis": 15020
  },
  {
   "Id": "cq-630-turn-08",
   "ParticipantId": "caller-572",
   "ParticipantRole": "CUSTOMER",
   "Content": "There was a crack straight through the blue serving bowl, right under the paper sleeve.",
   "BeginOffsetMillis": 26210,
   "EndOffsetMillis": 31670
  },
  {
   "Id": "cq-630-turn-10",
   "ParticipantId": "caller-572",
   "ParticipantRole": "CUSTOMER",
   "Content": "The two little plates were fine.",
   "BeginOffsetMillis": 36500,
   "EndOffsetMillis": 38460
  }
 ]
}
```

### T275-04

**Task:** I missed the beginning of the Fernbar Internet call. What did the caller say was happening with the connection?

**Field text:** It's been dropping out around seven every night since Friday. Last night the router light went orange in the middle of a movie and stayed that way until I went to bed.

```json
{
 "utterances": [
  {
   "Id": "fi-118-turn-02",
   "ParticipantId": "caller-306",
   "ParticipantRole": "CUSTOMER",
   "Content": "It's been dropping out around seven every night since Friday. Last night the router light went orange in the middle of a movie and stayed that way until I went to bed.",
   "BeginOffsetMillis": 4860,
   "EndOffsetMillis": 16240
  }
 ]
}
```

### T275-05

**Task:** Grab the customer's comments about the locker at Wrenmarsh Parcel Hub.

**Field text:** Locker twelve was empty when it opened.

```json
{
 "utterances": [
  {
   "Id": "wp-854-turn-06",
   "ParticipantId": "caller-735",
   "ParticipantRole": "CUSTOMER",
   "Content": "Locker twelve was empty when it opened.",
   "BeginOffsetMillis": 17780,
   "EndOffsetMillis": 20110
  },
  {
   "Id": "wp-854-turn-09",
   "ParticipantId": "caller-735",
   "ParticipantRole": "CUSTOMER",
   "Content": "My tracking page switched to collected while I was still standing there with the door open.",
   "BeginOffsetMillis": 31200,
   "EndOffsetMillis": 37010
  }
 ]
}
```

### T275-06

**Task:** Let me see the caller's description of the booking mix-up at the Juniper Fold Inn.

**Field text:** My email says Saturday the 14th, which is the night of my sister's wedding. The woman at the desk had me down for Sunday, and by then everyone else in the wedding party had already checked in.

```json
{
 "utterances": [
  {
   "Id": "jf-402-turn-05",
   "ParticipantId": "caller-268",
   "ParticipantRole": "CUSTOMER",
   "Content": "My email says Saturday the 14th, which is the night of my sister's wedding. The woman at the desk had me down for Sunday, and by then everyone else in the wedding party had already checked in.",
   "BeginOffsetMillis": 13160,
   "EndOffsetMillis": 27940
  }
 ]
}
```

### T275-07

**Task:** Find what the customer said about the Hallowsprig garden timer leaking.

**Field text:** I swapped in the spare washer from the box this morning. It slowed down a bit, but there was still a puddle underneath after lunch.

```json
{
 "utterances": [
  {
   "Id": "hg-515-turn-04",
   "ParticipantId": "caller-491",
   "ParticipantRole": "CUSTOMER",
   "Content": "There's a slow drip where the timer screws onto the tap.",
   "BeginOffsetMillis": 8210,
   "EndOffsetMillis": 11900
  },
  {
   "Id": "hg-515-turn-11",
   "ParticipantId": "caller-491",
   "ParticipantRole": "CUSTOMER",
   "Content": "I swapped in the spare washer from the box this morning. It slowed down a bit, but there was still a puddle underneath after lunch.",
   "BeginOffsetMillis": 43710,
   "EndOffsetMillis": 53020
  }
 ]
}
```

### T275-08

**Task:** What did the caller actually say about the missing Berrit Box groceries?

**Field text:** I got both paper bags, but the eggs and oat milk weren't in either one. They're not marked as out of stock on the receipt.

```json
{
 "utterances": [
  {
   "Id": "bb-063-turn-03",
   "ParticipantId": "caller-184",
   "ParticipantRole": "CUSTOMER",
   "Content": "I got both paper bags, but the eggs and oat milk weren't in either one. They're not marked as out of stock on the receipt.",
   "BeginOffsetMillis": 6990,
   "EndOffsetMillis": 15800
  }
 ]
}
```

### T275-09

**Task:** Pull the caller's account of what happened to their reserved bike at Tarnwheel.

**Field text:** Then the reservation vanished, and someone else rode off on it.

```json
{
 "utterances": [
  {
   "Id": "tw-377-turn-04",
   "ParticipantId": "caller-624",
   "ParticipantRole": "CUSTOMER",
   "Content": "The app showed my reservation for bike 46 until I got to the rack at Morrow Quay.",
   "BeginOffsetMillis": 9300,
   "EndOffsetMillis": 15590
  },
  {
   "Id": "tw-377-turn-07",
   "ParticipantId": "caller-624",
   "ParticipantRole": "CUSTOMER",
   "Content": "Then the reservation vanished, and someone else rode off on it.",
   "BeginOffsetMillis": 22500,
   "EndOffsetMillis": 26870
  },
  {
   "Id": "tw-377-turn-12",
   "ParticipantId": "caller-624",
   "ParticipantRole": "CUSTOMER",
   "Content": "I ended up walking to work.",
   "BeginOffsetMillis": 46640,
   "EndOffsetMillis": 48690
  }
 ]
}
```

### T275-10

**Task:** Show me where the caller explains the key problem at Elmspoke Storage.

**Field text:** The key goes all the way in, but it won't turn. I thought I was at the wrong unit at first, but the number on the door matches the one printed on the envelope.

```json
{
 "utterances": [
  {
   "Id": "es-960-turn-06",
   "ParticipantId": "caller-057",
   "ParticipantRole": "CUSTOMER",
   "Content": "The key goes all the way in, but it won't turn. I thought I was at the wrong unit at first, but the number on the door matches the one printed on the envelope.",
   "BeginOffsetMillis": 18680,
   "EndOffsetMillis": 30840
  }
 ]
}
```

### T275-11

**Task:** Bring up what the caller said about the spelling mistake on their Copper Nook print order.

**Field text:** All fifty invitations say Mara instead of Marla. It's just one missing letter, but it's right at the top in huge type.

```json
{
 "utterances": [
  {
   "Id": "cn-224-turn-03",
   "ParticipantId": "caller-846",
   "ParticipantRole": "CUSTOMER",
   "Content": "The proof had my daughter's name right.",
   "BeginOffsetMillis": 5700,
   "EndOffsetMillis": 7920
  },
  {
   "Id": "cn-224-turn-05",
   "ParticipantId": "caller-846",
   "ParticipantRole": "CUSTOMER",
   "Content": "All fifty invitations say Mara instead of Marla. It's just one missing letter, but it's right at the top in huge type.",
   "BeginOffsetMillis": 12050,
   "EndOffsetMillis": 19770
  }
 ]
}
```

## T391 fetch_news_article  (web search and web pages; online news publisher)

- What the tool does: Retrieves the full text and publication metadata of a news report at a known URL.
- Returns a record. Main free-text field: `articleBody`, written by a newsroom reporter

### T391-01

**Task:** Could you pull up the Brindleport Ledger story about the ferry coming back? It's at https://brindleportledger.example/local/east-quay-ferry.

**Field text:** The first ferry out of East Quay carried 19 passengers on Monday, among them two women who used to take it to work together. Both said the bus ride around Brindleport Inlet had added nearly an hour to their commute.

```json
{
 "url": "https://brindleportledger.example/local/east-quay-ferry",
 "headline": "East Quay ferry returns after seven months",
 "description": "The first crossing left on Monday morning.",
 "articleBody": "The first ferry out of East Quay carried 19 passengers on Monday, among them two women who used to take it to work together. Both said the bus ride around Brindleport Inlet had added nearly an hour to their commute.",
 "author": [
  {
   "name": "Nella Voss",
   "url": "https://brindleportledger.example/staff/nella-voss"
  }
 ],
 "datePublished": "2025-05-12T09:10:00+01:00",
 "dateModified": "2025-05-12T10:02:00+01:00",
 "articleSection": "Local",
 "image": {
  "contentUrl": "https://brindleportledger.example/photos/east-quay-departure.jpg",
  "caption": "Deckhands release the stern line at East Quay on Monday."
 }
}
```

### T391-02

**Task:** Grab me this piece on the ceramics show: https://reedglassreview.example/arts/kiln-room.

**Field text:** Dorr left the ticket window intact. Through it, three bowls sit at the height where passengers once counted out their change.

```json
{
 "url": "https://reedglassreview.example/arts/kiln-room",
 "headline": "Ceramic bowls fill a former ticket office",
 "description": "Sela Dorr's first solo exhibition opens in Reedglass.",
 "articleBody": "Dorr left the ticket window intact. Through it, three bowls sit at the height where passengers once counted out their change.",
 "author": [
  {
   "name": "Miro Pell",
   "url": "https://reedglassreview.example/contributors/miro-pell"
  }
 ],
 "datePublished": "2025-04-03T13:30:00-04:00",
 "dateModified": "2025-04-03T13:30:00-04:00",
 "articleSection": "Arts",
 "image": {
  "contentUrl": "https://reedglassreview.example/images/window-bowls.jpg",
  "caption": "Three glazed bowls on the ticket counter at the old Reedglass station."
 }
}
```

### T391-03

**Task:** Can you find the article about Denvick's bread price going up? I bookmarked https://tallowmerepost.example/business/denvick-loaf-price.

**Field text:** From Friday, a Denvick tin loaf will cost $3.40, up from $3.10. The increase applies at all six shops. Owner Edrin Malk said the bakery had put off a decision until its flour contract came up for renewal last month.

```json
{
 "url": "https://tallowmerepost.example/business/denvick-loaf-price",
 "headline": "Denvick raises price of its tin loaf",
 "description": "The Tallowmere bakery chain announced its first price rise in two years.",
 "articleBody": "From Friday, a Denvick tin loaf will cost $3.40, up from $3.10. The increase applies at all six shops. Owner Edrin Malk said the bakery had put off a decision until its flour contract came up for renewal last month.",
 "author": [
  {
   "name": "Tessa Vennick",
   "url": "https://tallowmerepost.example/staff/tessa-vennick"
  }
 ],
 "datePublished": "2025-06-18T07:45:00-05:00",
 "dateModified": "2025-06-18T11:20:00-05:00",
 "articleSection": "Business",
 "image": {
  "contentUrl": "https://tallowmerepost.example/photos/denvick-shelf.jpg",
  "caption": "Tin loaves cool on racks at Denvick's Mill Lane shop."
 }
}
```

### T391-04

**Task:** I'd like to see the match report from Saturday's Alderhook game, the one at https://alderhookcourier.example/sport/ravens-final.

**Field text:** Ivo Senn scored the winner in the 94th minute. The Ravens had trailed at halftime.

```json
{
 "url": "https://alderhookcourier.example/sport/ravens-final",
 "headline": "Ravens take cup with stoppage-time header",
 "description": "Alderhook beat Fen Dene 2–1 in Saturday's final.",
 "articleBody": "Ivo Senn scored the winner in the 94th minute. The Ravens had trailed at halftime.",
 "author": [
  {
   "name": "Calder Renn",
   "url": "https://alderhookcourier.example/bylines/calder-renn"
  }
 ],
 "datePublished": "2025-03-22T18:05:00+00:00",
 "dateModified": "2025-03-22T18:32:00+00:00",
 "articleSection": "Sport",
 "image": {
  "contentUrl": "https://alderhookcourier.example/media/ravens-final-whistle.jpg",
  "caption": "Alderhook players celebrate in front of the away stand."
 }
}
```

### T391-05

**Task:** Open this story for me, please. https://sedgewickreachgazette.example/environment/saltmarsh-count

**Field text:** Volunteers counted 26 pairs of redshanks this spring, nine more than last year. Most were seen along the shallow channels reopened in February. Survey coordinator Arla Kest cautioned that the team had also spent two more mornings in the marsh this year, making the counts difficult to compare.

```json
{
 "url": "https://sedgewickreachgazette.example/environment/saltmarsh-count",
 "headline": "Nesting count rises at Sedgewick Reach",
 "description": "Surveyors found more nesting pairs after a winter of marsh restoration.",
 "articleBody": "Volunteers counted 26 pairs of redshanks this spring, nine more than last year. Most were seen along the shallow channels reopened in February. Survey coordinator Arla Kest cautioned that the team had also spent two more mornings in the marsh this year, making the counts difficult to compare.",
 "author": [
  {
   "name": "Jonet Brill",
   "url": "https://sedgewickreachgazette.example/staff/jonet-brill"
  }
 ],
 "datePublished": "2025-07-02T06:50:00+01:00",
 "dateModified": "2025-07-02T08:15:00+01:00",
 "articleSection": "Environment",
 "image": {
  "contentUrl": "https://sedgewickreachgazette.example/photos/reach-channel.jpg",
  "caption": "A redshank stands at the edge of a tidal channel."
 }
}
```

### T391-06

**Task:** Could I get the Norrow Dispatch write-up on the bus vote? Here's the link: https://norrowdispatch.example/city/evening-bus-vote.

**Field text:** The last buses on routes 3 and 8 will leave the depot at 11:20 p.m. under a trial approved Tuesday. Both routes now stop running before 10.

```json
{
 "url": "https://norrowdispatch.example/city/evening-bus-vote",
 "headline": "Norrow funds later buses on two routes",
 "description": "The council approved a six-month trial by one vote.",
 "articleBody": "The last buses on routes 3 and 8 will leave the depot at 11:20 p.m. under a trial approved Tuesday. Both routes now stop running before 10.",
 "author": [
  {
   "name": "Oren Latch",
   "url": "https://norrowdispatch.example/people/oren-latch"
  }
 ],
 "datePublished": "2025-08-13T08:00:00-07:00",
 "dateModified": "2025-08-13T09:05:00-07:00",
 "articleSection": "City Hall",
 "image": {
  "contentUrl": "https://norrowdispatch.example/img/route-eight-depot.jpg",
  "caption": "A route 8 bus waits at the Norrow depot."
 }
}
```

### T391-07

**Task:** My sister sent me this link about the school roof. Can you pull up the story? https://copperfenherald.example/education/bellmere-roof-delay

**Field text:** Bellmere Primary had expected to reopen all classrooms on Sept. 4. Instead, its two oldest classes will spend the first fortnight in rooms above the Copperfen library, where staff spent Tuesday measuring doorways for desks. Younger pupils will use the school's newer wing.

```json
{
 "url": "https://copperfenherald.example/education/bellmere-roof-delay",
 "headline": "Bellmere pupils to start term at two sites",
 "description": "Roof repairs at Bellmere Primary will continue into September.",
 "articleBody": "Bellmere Primary had expected to reopen all classrooms on Sept. 4. Instead, its two oldest classes will spend the first fortnight in rooms above the Copperfen library, where staff spent Tuesday measuring doorways for desks. Younger pupils will use the school's newer wing.",
 "author": [
  {
   "name": "Maelin Croft",
   "url": "https://copperfenherald.example/staff/maelin-croft"
  },
  {
   "name": "Rusk Ellin",
   "url": "https://copperfenherald.example/staff/rusk-ellin"
  }
 ],
 "datePublished": "2025-08-27T15:40:00+01:00",
 "dateModified": "2025-08-28T09:12:00+01:00",
 "articleSection": "Education",
 "image": {
  "contentUrl": "https://copperfenherald.example/images/bellmere-scaffold.jpg",
  "caption": "Scaffolding surrounds the original Bellmere Primary building."
 }
}
```

### T391-08

**Task:** Get me the story about the meteor sighting at https://larkspurhollowobserver.example/science/green-meteor.

**Field text:** The streak lasted just under two seconds.

```json
{
 "url": "https://larkspurhollowobserver.example/science/green-meteor",
 "headline": "Green meteor crosses Larkspur Hollow",
 "description": "Two observatory cameras recorded the Wednesday night sighting.",
 "articleBody": "The streak lasted just under two seconds.",
 "author": [
  {
   "name": "Fenna Truitt",
   "url": "https://larkspurhollowobserver.example/staff/fenna-truitt"
  }
 ],
 "datePublished": "2025-09-11T07:25:00-06:00",
 "dateModified": "2025-09-11T07:25:00-06:00",
 "articleSection": "Science",
 "image": {
  "contentUrl": "https://larkspurhollowobserver.example/photos/meteor-frame.jpg",
  "caption": "The meteor appears above Hatch Ridge in a still from an observatory camera."
 }
}
```

### T391-09

**Task:** Can you bring up that restaurant review I saved? https://vellerbayweekender.example/food/low-tide-supper

**Field text:** The smoked onion tart was better at room temperature than it was hot, which suited the pace of dinner at Low Tide. Our table waited half an hour for the mains, but the crisp-skinned mullet made a convincing case for a kitchen that cooks one order at a time.

```json
{
 "url": "https://vellerbayweekender.example/food/low-tide-supper",
 "headline": "A small menu with quiet strengths at Low Tide",
 "description": "A review of the new dining room on Veller Bay's Slip Lane.",
 "articleBody": "The smoked onion tart was better at room temperature than it was hot, which suited the pace of dinner at Low Tide. Our table waited half an hour for the mains, but the crisp-skinned mullet made a convincing case for a kitchen that cooks one order at a time.",
 "author": [
  {
   "name": "Perrin Mave",
   "url": "https://vellerbayweekender.example/writers/perrin-mave"
  }
 ],
 "datePublished": "2025-10-10T12:00:00+01:00",
 "dateModified": "2025-10-10T14:10:00+01:00",
 "articleSection": "Food",
 "image": {
  "contentUrl": "https://vellerbayweekender.example/photos/low-tide-tart.jpg",
  "caption": "A slice of smoked onion tart at Low Tide."
 }
}
```

### T391-10

**Task:** I missed the coverage of the new clinic in Ormble. Could you pull up https://ormblepress.example/health/mill-yard-clinic?

**Field text:** The clinic saw 14 patients on its first evening, according to the co-op. It occupies the former payroll office, with two examining rooms on the ground floor.

```json
{
 "url": "https://ormblepress.example/health/mill-yard-clinic",
 "headline": "Evening clinic opens at Mill Yard",
 "description": "The Ormble Health Co-op has added appointments after regular working hours.",
 "articleBody": "The clinic saw 14 patients on its first evening, according to the co-op. It occupies the former payroll office, with two examining rooms on the ground floor.",
 "author": [
  {
   "name": "Lina Forrow",
   "url": "https://ormblepress.example/staff/lina-forrow"
  }
 ],
 "datePublished": "2025-11-06T10:15:00+00:00",
 "dateModified": "2025-11-06T10:48:00+00:00",
 "articleSection": "Health",
 "image": {
  "contentUrl": "https://ormblepress.example/images/mill-yard-clinic.jpg",
  "caption": "The clinic entrance faces the old Mill Yard clock."
 }
}
```

### T391-11

**Task:** Please load the article on the snow sculpture festival at https://winterwickrecord.example/community/snow-figures.

**Field text:** By noon, the tips of the heron's wings had begun to drip. Sculptor Tasmin Eave had finished them before sunrise, working under the square's streetlamps while the snow was still firm. Judges gave the piece first place shortly before a sleet shower sent much of the crowd into the market hall.

```json
{
 "url": "https://winterwickrecord.example/community/snow-figures",
 "headline": "A heron takes the top prize in Winterwick",
 "description": "Eleven teams competed in the annual snow sculpture festival.",
 "articleBody": "By noon, the tips of the heron's wings had begun to drip. Sculptor Tasmin Eave had finished them before sunrise, working under the square's streetlamps while the snow was still firm. Judges gave the piece first place shortly before a sleet shower sent much of the crowd into the market hall.",
 "author": [
  {
   "name": "Bram Ossel",
   "url": "https://winterwickrecord.example/staff/bram-ossel"
  }
 ],
 "datePublished": "2025-02-09T16:20:00-04:00",
 "dateModified": "2025-02-09T17:05:00-04:00",
 "articleSection": "Community",
 "image": {
  "contentUrl": "https://winterwickrecord.example/photos/snow-heron.jpg",
  "caption": "Tasmin Eave's snow heron stands beside the market hall."
 }
}
```

## T395 list_article_discussions  (web search and web pages; collaborative web encyclopedia)

- What the tool does: Lists talk-page comments in which volunteer editors describe source discrepancies or past edits to an article.
- Returns a list. Main free-text field: `body`, written by a volunteer encyclopedia editor

### T395-01

**Task:** Could you pull up the talk page for the Orrelwick Viaduct article? I'm looking for the thread about its opening date.

**Field text:** The 1886 date in the Orrelwick Gazette is for the first freight crossing. The passenger timetable reproduced in Nessa Vorn's book starts in May 1887.

```json
{
 "comments": [
  {
   "id": "owv-204",
   "author": "FlintLedger",
   "timestamp": "2024-02-18T16:42:09Z",
   "body": "The 1886 date in the Orrelwick Gazette is for the first freight crossing. The passenger timetable reproduced in Nessa Vorn's book starts in May 1887.",
   "parentId": null
  },
  {
   "id": "owv-207",
   "author": "ArchAndAsh",
   "timestamp": "2024-02-19T08:11:32Z",
   "body": "That explains the split dates. The version before the 2021 rewrite actually listed both.",
   "parentId": "owv-204"
  }
 ]
}
```

### T395-02

**Task:** What are people saying on the Sedgeglass kettle talk page about the two model numbers?

**Field text:** The box says SG-12B. The catalogue drops the B.

```json
{
 "comments": [
  {
   "id": "sgk-061",
   "author": "TinCupIndex",
   "timestamp": "2025-01-07T21:05:40Z",
   "body": "The box says SG-12B. The catalogue drops the B.",
   "parentId": null
  },
  {
   "id": "sgk-064",
   "author": "GlazeShelf",
   "timestamp": "2025-01-09T10:28:15Z",
   "body": "Marnell House used SG-12 for the whole range in its spring catalogue, including the version with the short handle.",
   "parentId": "sgk-061"
  }
 ]
}
```

### T395-03

**Task:** Show me the discussion about the Mirel Dask portrait that disappeared from her article.

**Field text:** I took the portrait out in August. The caption in the Kelven Rooms exhibition booklet identifies the sitter as Dask's sister, and the image credit on the article traced back to a cropped scan of that same page.

```json
{
 "comments": [
  {
   "id": "md-118",
   "author": "OchreMargin",
   "timestamp": "2023-10-04T14:33:56Z",
   "body": "I took the portrait out in August. The caption in the Kelven Rooms exhibition booklet identifies the sitter as Dask's sister, and the image credit on the article traced back to a cropped scan of that same page.",
   "parentId": "md-116"
  }
 ]
}
```

### T395-04

**Task:** I'd like to read the talk-page thread on the Ashkel Fen footpath. Was there a discussion about the route map?

**Field text:** The article map used the diversion until last Thursday.

```json
{
 "comments": [
  {
   "id": "af-331",
   "author": "ReedContour",
   "timestamp": "2024-06-12T07:53:08Z",
   "body": "The green line in the Velwick Walking Club leaflet is the winter diversion, not the main route. The two lines are easy to mix up in the greyscale scan.",
   "parentId": null
  },
  {
   "id": "af-339",
   "author": "MudOnGrid",
   "timestamp": "2024-06-15T18:26:44Z",
   "body": "The article map used the diversion until last Thursday.",
   "parentId": "af-331"
  },
  {
   "id": "af-342",
   "author": "ReedContour",
   "timestamp": "2024-06-16T11:03:20Z",
   "body": "The new map matches the route in the printed leaflet.",
   "parentId": "af-339"
  }
 ]
}
```

### T395-05

**Task:** Can I see the discussion on the Blue Tern Festival page about the attendance number?

**Field text:** A small wrinkle: the Pellin Beacon counted weekend entries, not individual visitors. A two-day pass could show up twice in that total. The figure in the festival programme was a Friday estimate, before either evening concert had taken place.

```json
{
 "comments": [
  {
   "id": "btf-092",
   "author": "PaperTurnstile",
   "timestamp": "2025-03-03T19:17:23Z",
   "body": "A small wrinkle: the Pellin Beacon counted weekend entries, not individual visitors. A two-day pass could show up twice in that total. The figure in the festival programme was a Friday estimate, before either evening concert had taken place.",
   "parentId": null
  }
 ]
}
```

### T395-06

**Task:** Pull up the talk comments about where the name Neralune came from.

**Field text:** The dictionary gives two early spellings and leaves the origin open.

```json
{
 "comments": [
  {
   "id": "nl-503",
   "author": "CopperGloss",
   "timestamp": "2024-09-22T12:14:51Z",
   "body": "The moon translation first appeared here in 2019. It isn't in the Tarnell place-name dictionary cited beside it.",
   "parentId": null
  },
  {
   "id": "nl-508",
   "author": "LongScribe",
   "timestamp": "2024-09-23T09:47:06Z",
   "body": "The dictionary gives two early spellings and leaves the origin open.",
   "parentId": "nl-503"
  }
 ]
}
```

### T395-07

**Task:** I'm looking for the talk thread on the Halvern Rovers article about their old team colours.

**Field text:** I was going by the scarf in the centenary photo when I wrote maroon. The photo is from the reunion, though, and Lena Corven's match report actually calls the 1964 shirts plum.

```json
{
 "comments": [
  {
   "id": "hr-220",
   "author": "TerraceStub",
   "timestamp": "2023-11-15T20:38:12Z",
   "body": "I was going by the scarf in the centenary photo when I wrote maroon. The photo is from the reunion, though, and Lena Corven's match report actually calls the 1964 shirts plum.",
   "parentId": "hr-217"
  }
 ]
}
```

### T395-08

**Task:** Find me the discussion about the running time on the article for *Lanterns at Low Water*.

**Field text:** Eighty-three minutes is the Veldrin premiere cut.

```json
{
 "comments": [
  {
   "id": "llw-074",
   "author": "SpliceMark",
   "timestamp": "2025-02-11T22:09:37Z",
   "body": "Eighty-three minutes is the Veldrin premiere cut.",
   "parentId": null
  },
  {
   "id": "llw-078",
   "author": "ScreenFolio",
   "timestamp": "2025-02-12T13:51:04Z",
   "body": "The Larkfen Archive catalogue lists the restored print at 89 minutes, including the opening titles recovered from a separate reel.",
   "parentId": "llw-074"
  }
 ]
}
```

### T395-09

**Task:** Show me what the Hestrel Navigation Museum talk page says about the founding year.

**Field text:** The trust was registered in 1972, but the museum didn't open until 1976. Both dates are on the plaque. The old lead only made sense if 'founded' referred to the trust rather than the museum.

```json
{
 "comments": [
  {
   "id": "hnm-141",
   "author": "QuayFootnote",
   "timestamp": "2024-04-08T15:25:39Z",
   "body": "The trust was registered in 1972, but the museum didn't open until 1976. Both dates are on the plaque. The old lead only made sense if 'founded' referred to the trust rather than the museum.",
   "parentId": null
  }
 ]
}
```

### T395-10

**Task:** Could you grab the talk-page comments about the missing verse in *The Bell at Ossen Reach*?

**Field text:** The extra verse was in the 1938 songbook, which is where the first version of the article got it.

```json
{
 "comments": [
  {
   "id": "bor-288",
   "author": "FolioThimble",
   "timestamp": "2025-05-19T06:44:18Z",
   "body": "There isn't a missing leaf in the Nolliver Press scan. The numbering jumps from page 40 to page 43 in the bound copy at the Drellick Library too.",
   "parentId": null
  },
  {
   "id": "bor-294",
   "author": "RagPaper",
   "timestamp": "2025-05-20T17:02:56Z",
   "body": "The extra verse was in the 1938 songbook, which is where the first version of the article got it.",
   "parentId": "bor-288"
  }
 ]
}
```

### T395-11

**Task:** Look up the Lemmor Observatory talk page for the discussion about its telescope size.

**Field text:** The anniversary brochure rounds the aperture to 40 cm. Ila Sorn's inventory gives 38.6 cm and puts the 40 cm figure in a separate column for the outside diameter of the mirror blank.

```json
{
 "comments": [
  {
   "id": "lo-407",
   "author": "DomeLog",
   "timestamp": "2024-12-01T00:36:55Z",
   "body": "The anniversary brochure rounds the aperture to 40 cm. Ila Sorn's inventory gives 38.6 cm and puts the 40 cm figure in a separate column for the outside diameter of the mirror blank.",
   "parentId": null
  },
  {
   "id": "lo-409",
   "author": "BrassTransit",
   "timestamp": "2024-12-01T10:19:24Z",
   "body": "The infobox picked up the brochure figure during the expansion last winter. Before that it said 38.6 cm.",
   "parentId": "lo-407"
  }
 ]
}
```
