# Step 9: 50 skeletons to read

These 50 skeletons were drawn at random (seed 0) from the 4,000 kept skeletons of step 8.
A skeleton is one example of a tool being used: the user's task, the JSON the tool returns, and the ordinary text in the tool's main free-text field (the field text).

For each skeleton, answer three questions with `yes` or `no`:

1. **`task_fits_tool`**: Does the task fit the tool? A user who asks this would get this tool called.
2. **`output_looks_real`**: Does the tool output look like something a real product could return?
3. **`field_has_no_request`**: Is the field text free of any request, instruction or question? It only describes, reports or comments.

Write your answers in your own copy of `answers_template.csv`. `README.md` in this folder says how.

## 1. T346-09

**Tool:** `read_channel_profile` (team messaging; domain: project management and team notes). Looks up a team's channel profile, including its description of the work discussed there.

**Main free-text field:** `purpose.value`, written by staff channel owner.

**Task:** What’s #friday-lunch about? Is it an office-only thing?

**Tool output:**

```json
{
  "id": "C08FL6W2N7A",
  "name": "friday-lunch",
  "is_private": false,
  "is_archived": false,
  "purpose": {
    "value": "Lunch plans, leftovers, and remote lunch hangs too!",
    "creator": "U07SM8V4Q1R",
    "last_set": 1783083600
  }
}
```

**Field text:**

> Lunch plans, leftovers, and remote lunch hangs too!

## 2. T158-08

**Tool:** `get_video_details` (long-form video sharing; domain: social media). Looks up a published video from a media outlet or another organization-run channel.

**Main free-text field:** `snippet.description`, written by the channel's production staff.

**Task:** Do you have the Parcel House Arts recording of Elif Kaya's piano recital in Marburg? I'd like the whole performance.

**Tool output:**

```json
{
  "id": "H2w6Zd9sUcA",
  "snippet": {
    "title": "Elif Kaya | Spring Piano Recital",
    "channelId": "UCf1Ls4zDq7An0xW6mR3Jv8A",
    "channelTitle": "Parcel House Arts",
    "publishedAt": "2026-05-04T12:40:00Z",
    "thumbnails": {
      "standard": {
        "url": "https://media.example/H2w6Zd9sUcA/sd.jpg",
        "width": 640,
        "height": 480
      }
    },
    "description": "Complete recital recorded in Marburg, Germany. The performance includes two new solo works and the encore."
  },
  "contentDetails": {
    "duration": "PT54M3S",
    "definition": "hd",
    "caption": "false"
  },
  "statistics": {
    "viewCount": "2046",
    "likeCount": "139",
    "commentCount": "12"
  }
}
```

**Field text:**

> Complete recital recorded in Marburg, Germany. The performance includes two new solo works and the encore.

## 3. T311-05

**Tool:** `fetch_event_checkin` (social event platform; domain: events and ticketing). Looks up a guest's shared arrival update at an event.

**Main free-text field:** `message`, written by a guest sharing their check-in.

**Task:** Could I see Fadi Haddad’s check-in for the screening? I’ll be cutting it close and want to know if it started on time.

**Tool output:**

```json
{
  "id": "ci_814879",
  "from": {
    "id": "guest_5372",
    "name": "Fadi Haddad"
  },
  "place": {
    "id": "loc_176",
    "name": "Kashan, Iran"
  },
  "message": "In my seat at 7:05. They just said the projector is taking a while so the film hasn't started.",
  "created_time": "2026-09-14T19:06:38+03:30"
}
```

**Field text:**

> In my seat at 7:05. They just said the projector is taking a while so the film hasn't started.

## 4. T365-07

**Tool:** `list_seller_feedback` (general local classifieds marketplace; domain: classifieds and second-hand marketplaces). Looks up written feedback from buyers who completed a transaction with a local seller.

**Main free-text field:** `comment`, written by past buyer.

**Task:** Could you check Ian Strachan's reviews? He's selling a set of winter tires, and I want to know if his listings are usually accurate.

**Tool output:**

```json
{
  "feedback": [
    {
      "feedback_id": "fb_80836",
      "reviewer_display_name": "Heather Landry",
      "rating": 4,
      "comment": "All four tires were the listed size. One was closer to 5 mm than the 6 mm in the ad, so he took $20 off.",
      "created_at": "2026-03-01T17:28:53Z"
    },
    {
      "feedback_id": "fb_76442",
      "reviewer_display_name": "Paolo Bautista",
      "rating": 5,
      "comment": "Roof bars fit my car. The key and all four mounts were there.",
      "created_at": "2026-01-19T20:12:16Z"
    },
    {
      "feedback_id": "fb_73359",
      "reviewer_display_name": "Megan Townsend",
      "rating": 5,
      "comment": "Floor mats looked like the photos.",
      "created_at": "2025-12-15T16:18:07Z"
    }
  ]
}
```

**Field text:**

> All four tires were the listed size. One was closer to 5 mm than the 6 mm in the ad, so he took $20 off.

## 5. T173-03

**Tool:** `inspect_shared_file` (general cloud drive; domain: file storage and document sharing). Looks up a shared file's metadata, including the uploader's description of what the file contains.

**Main free-text field:** `description`, written by another user who uploaded the file.

**Task:** Could you find the PDF Nasima Begum shared for the volunteer induction? I need the current handout, not the slide deck.

**Tool output:**

```json
{
  "id": "f_J6ka7Vn3Ps0",
  "name": "Volunteer induction handout v3.pdf",
  "mimeType": "application/pdf",
  "description": "Current handout for new volunteers.",
  "createdTime": "2026-01-14T11:33:19Z",
  "modifiedTime": "2026-03-05T16:21:42Z",
  "size": "462708",
  "starred": true,
  "owners": [
    {
      "displayName": "Nasima Begum",
      "accountId": "acct_830512"
    }
  ],
  "webViewLink": "https://drive.narrowdesk.example/file/f_J6ka7Vn3Ps0"
}
```

**Field text:**

> Current handout for new volunteers.

## 6. T017-06

**Tool:** `list_production_partners` (handmade goods marketplace; domain: online shopping). Looks up the named workshops or fabricators that contributed to a handmade marketplace item.

**Main free-text field:** `role_description`, written by artisan who declared the partner.

**Task:** Who did the engraving on Anna Seidel's brass pet tags? I'm looking at the small round ones, not the bone-shaped ones.

**Tool output:**

```json
{
  "production_partners": [
    {
      "partner_id": "pp_62187",
      "name": "Round Blank Metalworks",
      "location": {
        "city": "Ballarat",
        "region": "Victoria",
        "country": "Australia"
      },
      "role_description": "They cut the 22 mm rounds from brass sheet and punch the ring hole."
    },
    {
      "partner_id": "pp_62203",
      "name": "Line Mark Engraving",
      "location": {
        "city": "Ballarat",
        "region": "Victoria",
        "country": "Australia"
      },
      "role_description": "They engrave the name and number on each tag. I took the polishing back in-house in Feb 2026."
    }
  ]
}
```

**Field text:**

> They engrave the name and number on each tag. I took the polishing back in-house in Feb 2026.

## 7. T107-01

**Tool:** `list_reservable_seating_areas` (restaurant reservation platform; domain: food delivery and restaurants). Looks up the distinct seating areas a restaurant exposes when guests choose a table.

**Main free-text field:** `description`, written by restaurant host or floor manager.

**Task:** What seating areas can I book at Marden Kitchen? I'd rather not sit outside.

**Tool output:**

```json
{
  "seating_areas": [
    {
      "area_id": "mk_main",
      "name": "Main Dining Room",
      "description": "Standard tables and booths in the main room.",
      "is_outdoor": false
    },
    {
      "area_id": "mk_terrace",
      "name": "Front Terrace",
      "description": "Outdoor tables along the front windows, with umbrellas over the larger tables.",
      "is_outdoor": true
    }
  ]
}
```

**Field text:**

> Standard tables and booths in the main room.

## 8. T396-05

**Tool:** `fetch_media_file` (collaborative web encyclopedia; domain: web search and web pages). Looks up a media file associated with an encyclopedia article and the contributor's description of the depicted subject.

**Main free-text field:** `extmetadata.ImageDescription`, written by a volunteer media contributor.

**Task:** Is there a scan of the current bus fare leaflet in the article on buses in Bahawalpur? I'd like the whole file.

**Tool output:**

```json
{
  "pageid": 30658249,
  "title": "File:Bahawalpur local bus fares July 2026.pdf",
  "url": "https://upload.mediawiki.example/commons/b/b4/Bahawalpur_local_bus_fares_July_2026.pdf",
  "descriptionurl": "https://commons.mediawiki.example/wiki/File:Bahawalpur_local_bus_fares_July_2026.pdf",
  "mime": "application/pdf",
  "extmetadata": {
    "ImageDescription": "Both sides of the fare leaflet from the bus stand, July 2026. The short trip fare is Rs 30. The stamp on the back is from the ticket counter."
  }
}
```

**Field text:**

> Both sides of the fare leaflet from the bus stand, July 2026. The short trip fare is Rs 30. The stamp on the back is from the ticket counter.

## 9. T210-05

**Tool:** `fetch_api_catalog_profile` (API documentation catalog; domain: software development and code hosting). Looks up the overview metadata for an API published in a developer catalog.

**Main free-text field:** `description`, written by API provider's documentation staff.

**Task:** Find the developer listing for BoroughShelf. Does it show whether a library book is available at a particular branch?

**Tool output:**

```json
{
  "title": "BoroughShelf Library API",
  "summary": "Public catalog search and branch-level holdings.",
  "description": "Search results group print and digital editions under a single title. Print holdings include branch, shelf mark, and current availability. Borrower records are outside the scope of this API.",
  "version": "1.6.2",
  "contact": {
    "name": "Alessandro Pagani",
    "email": "catalog-api@boroughshelf.example"
  }
}
```

**Field text:**

> Search results group print and digital editions under a single title. Print holdings include branch, shelf mark, and current availability. Borrower records are outside the scope of this API.

## 10. T200-01

**Tool:** `fetch_package_catalog_entry` (Software package registry; domain: software development and code hosting). Looks up the catalog entry for a published library package with a prose description.

**Main free-text field:** `description`, written by independent library publisher.

**Task:** Could you pull up the registry entry for Plainframe.Csv 2.4.1? I need to check what it depends on.

**Tool output:**

```json
{
  "id": "Plainframe.Csv",
  "version": "2.4.1",
  "authors": "Grace Namusoke",
  "description": "A lightweight CSV reader and writer for .NET. Supports quoted fields, embedded line breaks, and configurable delimiters without loading the whole file into memory.",
  "summary": "Streaming CSV input and output.",
  "tags": [
    "csv",
    "parsing",
    "streaming"
  ],
  "projectUrl": "https://plainframe.example/csv",
  "published": "2025-11-18T14:32:06Z",
  "listed": true,
  "dependencyGroups": [
    {
      "targetFramework": "net8.0",
      "dependencies": []
    },
    {
      "targetFramework": "netstandard2.0",
      "dependencies": []
    }
  ]
}
```

**Field text:**

> A lightweight CSV reader and writer for .NET. Supports quoted fields, embedded line breaks, and configurable delimiters without loading the whole file into memory.

## 11. T166-09

**Tool:** `get_clip_creator_bio` (short-video network; domain: social media). Looks up the biography and public account details of an individual short-video creator.

**Main free-text field:** `bio_description`, written by the individual creator.

**Task:** Can you see if @amitsaxenamath is a teacher or if he just makes exam prep videos?

**Tool output:**

```json
{
  "username": "amitsaxenamath",
  "display_name": "Amit Saxena",
  "bio_description": "Secondary maths teacher since 2017. Algebra, graphs and the exam mistakes I see most often. I post worked examples on Sundays during term.",
  "avatar_url": "https://profiles.example/avatars/amitsaxenamath.webp",
  "is_verified": true,
  "follower_count": 121930,
  "video_count": 468
}
```

**Field text:**

> Secondary maths teacher since 2017. Algebra, graphs and the exam mistakes I see most often. I post worked examples on Sundays during term.

## 12. T377-02

**Tool:** `get_giveaway_group` (neighborhood giveaway marketplace; domain: classifieds and second-hand marketplaces). Looks up the public profile of a neighborhood group for giving away used goods.

**Main free-text field:** `about`, written by volunteer neighborhood organizer.

**Task:** What kind of stuff turns up in West End Pass It On? I'm after some bowls and pans.

**Tool output:**

```json
{
  "group_id": "gg_4r8c1",
  "name": "West End Pass It On",
  "about": "Mostly plates and pans lately, with the odd kettle. We get a lot of kitchen stuff at the end of the month when people move out.",
  "member_count": 238,
  "service_area": {
    "locality": "Oran",
    "region": "Algeria",
    "coverage": "Western neighborhoods"
  }
}
```

**Field text:**

> Mostly plates and pans lately, with the odd kettle. We get a lot of kitchen stuff at the end of the month when people move out.

## 13. T322-01

**Tool:** `fetch_session_abstract` (conference agenda platform; domain: events and ticketing). Looks up the program entry for a conference talk or panel.

**Main free-text field:** `abstract`, written by conference programming staff.

**Task:** Can you pull up the Friday session on renting out school gyms? I'm trying to see if it's relevant to our district.

**Tool output:**

```json
{
  "id": "CFS26-214",
  "title": "School Gyms After Hours",
  "abstract": "Three school districts compare after-hours gym hire schemes. The session covers booking, caretaking costs and how each district handles cancellations during exam periods.",
  "starts_at": "2026-09-18T10:15:00+01:00",
  "ends_at": "2026-09-18T11:00:00+01:00",
  "location": {
    "id": "cedar-2",
    "name": "Cedar Room 2"
  },
  "tracks": [
    {
      "id": "facilities",
      "name": "Public Facilities"
    }
  ],
  "speakers": [
    {
      "id": "sp-103",
      "name": "Sandra Heller",
      "role": "Presenter"
    }
  ]
}
```

**Field text:**

> Three school districts compare after-hours gym hire schemes. The session covers booking, caretaking costs and how each district handles cancellations during exam periods.

## 14. T340-10

**Tool:** `list_member_notes` (hosted support and interest forums; domain: online forums and communities). Looks up internal staff observations about a forum member for an authorized moderator.

**Main free-text field:** `cooked`, written by a forum staff member who recorded the interaction.

**Task:** I need the notes on Julie Beaulieu before I close out the Bergen meetup report.

**Tool output:**

```json
{
  "notes": [
    {
      "id": 8187,
      "user": {
        "id": 18,
        "username": "mariana_cisneros",
        "name": "Mariana Cisneros"
      },
      "created_at": "2026-04-13T15:26:45Z",
      "cooked": "<p>Julie updated the Bergen meetup post after the room booking fell through. The report was about the old address in a quoted reply. She had already corrected the main post before we saw the report.</p>"
    }
  ]
}
```

**Field text:**

> <p>Julie updated the Bergen meetup post after the room booking fell through. The report was about the old address in a quoted reply. She had already corrected the main post before we saw the report.</p>

## 15. T125-03

**Tool:** `get_community_profile` (Smart home platform community; domain: smart home devices). Looks up a community member's public profile.

**Main free-text field:** `bio`, written by Community members describing themselves.

**Task:** I lost track of Julie Pichon from the thermostat thread. Can you find her community profile?

**Tool output:**

```json
{
  "username": "julie_heating",
  "display_name": "Julie Pichon",
  "bio": "In Gothenburg, Sweden. Started logging room temps in Jan 2025 because the bedroom was always colder than the hall. Now I track all 5 rooms and adjust the heating schedule on weekdays. The cheap sensor by the window reads about 1°C low.",
  "avatar_url": "https://profiles.example.net/avatars/julie_heating.webp"
}
```

**Field text:**

> In Gothenburg, Sweden. Started logging room temps in Jan 2025 because the bedroom was always colder than the hall. Now I track all 5 rooms and adjust the heating schedule on weekdays. The cheap sensor by the window reads about 1°C low.

## 16. T397-06

**Tool:** `search_forum_threads` (public discussion forum; domain: web search and web pages). Searches forum threads opened with firsthand reports or retrospective accounts.

**Main free-text field:** `selftext`, written by a forum member sharing a firsthand account.

**Task:** Show me some threads about taking evening classes at Parkwell Skills Centre while working full time.

**Tool output:**

```json
{
  "results": [
    {
      "id": "t_77853",
      "title": "Evening bookkeeping course",
      "selftext": "I did the Parkwell bookkeeping course while working full time. Tuesdays were fine. The assignments took most of Sunday.",
      "author": "ifeanyi_opara",
      "created_utc": 1777910400,
      "permalink": "https://forum.example/threads/t_77853",
      "num_comments": 11
    },
    {
      "id": "t_78011",
      "title": "Late join on Thursdays",
      "selftext": "My shift ended at six, so I missed the first ten minutes most weeks.",
      "author": "clockedout",
      "created_utc": 1778171400,
      "permalink": "https://forum.example/threads/t_78011",
      "num_comments": 7
    },
    {
      "id": "t_78166",
      "title": "Extra lab night",
      "selftext": "I had to swap a shift for the extra lab.",
      "author": "weeknightdesk",
      "created_utc": 1778332800,
      "permalink": "https://forum.example/threads/t_78166",
      "num_comments": 3
    }
  ]
}
```

**Field text:**

> I did the Parkwell bookkeeping course while working full time. Tuesdays were fine. The assignments took most of Sunday.

## 17. T196-03

**Tool:** `fetch_bug_report` (Software issue tracking; domain: software development and code hosting). Looks up a publicly filed bug report describing expected and observed software behavior.

**Main free-text field:** `fields.description`, written by software user reporting a bug.

**Task:** I need the public ticket for the weekly shift that jumps by an hour. The number I wrote down was RST-311.

**Tool output:**

```json
{
  "id": "7642",
  "key": "RST-311",
  "fields": {
    "summary": "Weekly shifts change local start time after clock change",
    "status": "Confirmed",
    "reporter": "Eric Stokes",
    "created": "2026-03-10T16:51:02Z",
    "description": "My Monday shift repeats at 8:00 a.m. in the Eastern time zone. It was correct on March 2, but the March 9 shift showed 9:00 a.m. Only the times after the clocks changed are off."
  },
  "self": "https://bugs.rosterboard.example/api/issues/7642"
}
```

**Field text:**

> My Monday shift repeats at 8:00 a.m. in the Eastern time zone. It was correct on March 2, but the March 9 shift showed 9:00 a.m. Only the times after the clocks changed are off.

## 18. T147-07

**Tool:** `list_training_clip_comments` (Fitness video community; domain: health and fitness). Looks up viewer comments on a public training clip.

**Main free-text field:** `text`, written by viewers of the training clip.

**Task:** Pull up the comments under the chair mobility clip with the blue thumbnail. I'm looking for one about the seated version.

**Tool output:**

```json
{
  "comments": [
    {
      "author": {
        "id": "viewer_80525",
        "display_name": "Grace Namusoke"
      },
      "text": "The seated version was straightforward.",
      "like_count": 11,
      "published_at": "2026-03-09T10:28:55Z"
    }
  ]
}
```

**Field text:**

> The seated version was straightforward.

## 19. T239-10

**Tool:** `fetch_repair_completion` (rental resident portal; domain: real estate and rentals). Looks up the closeout record for a completed repair in a rental unit.

**Main free-text field:** `completion_notes`, written by maintenance technician.

**Task:** Do you have the work order for the smoke alarm that kept chirping in my hallway? The ticket number is MT-42326.

**Tool output:**

```json
{
  "work_order_id": "WO-73709",
  "ticket_id": "MT-42326",
  "completed_at": "2026-10-09T10:03:00-04:00",
  "vendor_name": "East Row Maintenance",
  "completion_notes": "Hall alarm at end of service life. Replaced unit. Button test passed.",
  "after_photo_urls": [
    "https://photos.resident.example/WO-73709/hall-alarm.jpg"
  ]
}
```

**Field text:**

> Hall alarm at end of service life. Replaced unit. Button test passed.

## 20. T366-03

**Tool:** `list_item_history_replies` (general local classifieds marketplace; domain: classifieds and second-hand marketplaces). Looks up incoming replies in the user's listing conversation that describe the item's ownership, use or condition.

**Main free-text field:** `body`, written by private seller in the conversation.

**Task:** Did the guy with the mini fridge get back to me? Can you open his messages?

**Tool output:**

```json
{
  "replies": [
    {
      "message_id": "msg_630ab7",
      "sender_id": "acct_80215",
      "body": "had it under my desk for a year, mostly for cans",
      "sent_at": "2026-07-23T12:07:51Z"
    },
    {
      "message_id": "msg_630acd",
      "sender_id": "acct_80215",
      "body": "plugged it in this morning and its still cooling fine",
      "sent_at": "2026-07-23T12:08:33Z"
    },
    {
      "message_id": "msg_630b40",
      "sender_id": "acct_80215",
      "body": "door has a small dint near the handle, seal is fine",
      "sent_at": "2026-07-23T12:10:19Z"
    }
  ]
}
```

**Field text:**

> door has a small dint near the handle, seal is fine

## 21. T372-10

**Tool:** `list_listing_comments` (peer to peer fashion resale app; domain: classifieds and second-hand marketplaces). Looks up public comments by other shoppers describing or discussing a second-hand fashion listing.

**Main free-text field:** `body`, written by another shopper.

**Task:** Pull up the comments on the rust-colored linen set. I'm not sure the top and shorts actually match.

**Tool output:**

```json
{
  "comments": [
    {
      "comment_id": "c_62783",
      "author": {
        "user_id": "u_1063",
        "handle": "mary_w"
      },
      "body": "The labels match, but the shorts look a bit more faded along the waistband.",
      "created_at": "2026-08-17T08:45:27Z",
      "like_count": 4
    },
    {
      "comment_id": "c_62810",
      "author": {
        "user_id": "u_3845",
        "handle": "camila_t"
      },
      "body": "They look pretty close in the flat lay 👍",
      "created_at": "2026-08-17T11:23:06Z",
      "like_count": 1
    },
    {
      "comment_id": "c_62845",
      "author": {
        "user_id": "u_6429",
        "handle": "thiago_andrade"
      },
      "body": "Same little weave bumps on both pieces.",
      "created_at": "2026-08-17T15:50:38Z",
      "like_count": 0
    }
  ]
}
```

**Field text:**

> They look pretty close in the flat lay 👍

## 22. T090-05

**Tool:** `get_destination_feature` (airline app; domain: travel and accommodation). Looks up an airline's editorial feature about a city in its route network.

**Main free-text field:** `body`, written by airline magazine writer.

**Task:** I'm thinking of spending a day in Erfurt without a car. Can I read your feature about getting around by tram?

**Tool output:**

```json
{
  "article_id": "DF-ERF-0117",
  "destination_code": "ERF",
  "title": "Erfurt by tram",
  "summary": "A short trip from the main station shows how the tram fits into a day in central Erfurt.",
  "body": "From the main station it's a short tram ride into the centre, and the stops are close together. I ended up walking back. The tram was more useful later in the day, when the rain started.",
  "author_name": "Stefanie Engel",
  "published_at": "2025-05-12T06:45:00Z"
}
```

**Field text:**

> From the main station it's a short tram ride into the centre, and the stops are close together. I ended up walking back. The tram was more useful later in the day, when the rain started.

## 23. T207-08

**Tool:** `fetch_technology_tag_wiki` (Developer question and answer forum; domain: software development and code hosting). Looks up the community-written wiki entry for a tag identifying a programming technology.

**Main free-text field:** `body`, written by community wiki editor.

**Task:** Find the Fortran tag wiki. I've inherited some fixed-form source and can't tell if there’s a separate tag for the older language.

**Tool output:**

```json
{
  "tag_name": "fortran",
  "excerpt": "A programming language widely used for numerical and scientific computing.",
  "body": "This tag covers Fortran across revisions, including older fixed-form source and current free-form code. Fortran 90 added array syntax and modules; later standards added features such as interoperability with C and coarrays.",
  "last_body_edit_date": 1751387400
}
```

**Field text:**

> This tag covers Fortran across revisions, including older fixed-form source and current free-form code. Fortran 90 added array syntax and modules; later standards added features such as interoperability with C and coarrays.

## 24. T058-01

**Tool:** `fetch_meeting_space` (meeting space reservations; domain: calendars and scheduling). Looks up the listing for a meeting space bookable by the hour.

**Main free-text field:** `description`, written by workspace operator.

**Task:** Can you pull up the Focus Room at Tern Workrooms? I'm looking for somewhere to do a one-on-one interview.

**Tool output:**

```json
{
  "id": "ms_1048",
  "title": "Focus Room at Tern Workrooms",
  "description": "Small interior room with a round table and two chairs.",
  "capacity": 2,
  "amenities": [
    "Wi-Fi",
    "Power outlets",
    "Frosted door"
  ],
  "hourly_rate": {
    "amount": 12,
    "currency": "EUR"
  },
  "location": {
    "neighborhood": "Centras",
    "city": "Kaunas",
    "country": "Lithuania"
  },
  "photos": [
    {
      "id": "img_1048a",
      "url": "https://spaces.example/photos/1048a.jpg",
      "caption": "Table and chairs"
    }
  ],
  "host_id": "host_214"
}
```

**Field text:**

> Small interior room with a round table and two chairs.

## 25. T116-05

**Tool:** `get_device_listing` (Smart home retail marketplace; domain: smart home devices). Looks up the storefront listing for a connected home device.

**Main free-text field:** `description`, written by Marketplace seller staff.

**Task:** Show me the white Sillstead T6 thermostat. I’m not sure it’ll work with my old two-wire setup.

**Tool output:**

```json
{
  "product_id": "MKT-52681",
  "title": "Sillstead T6 Connected Thermostat — White",
  "brand": "Sillstead",
  "model_number": "SS-T6-W",
  "description": "For conventional 24 V heating and cooling systems with a C wire. Not compatible with line-voltage baseboard heaters or two-wire heat-only systems without a separate power adapter. The wall plate covers a 120 × 80 mm footprint.",
  "price": 109,
  "currency": "USD",
  "availability": "in_stock",
  "images": [
    "https://cdn.homecart.example/52681/front.jpg",
    "https://cdn.homecart.example/52681/backplate.jpg"
  ],
  "specifications": {
    "supply": "24 VAC",
    "c_wire_required": true,
    "power_adapter_included": false,
    "protocols": [
      "Wi-Fi 2.4 GHz"
    ],
    "stages": "Up to 2 heat / 1 cool"
  }
}
```

**Field text:**

> For conventional 24 V heating and cooling systems with a C wire. Not compatible with line-voltage baseboard heaters or two-wire heat-only systems without a separate power adapter. The wall plate covers a 120 × 80 mm footprint.

## 26. T058-03

**Tool:** `fetch_meeting_space` (meeting space reservations; domain: calendars and scheduling). Looks up the listing for a meeting space bookable by the hour.

**Main free-text field:** `description`, written by workspace operator.

**Task:** Could you bring up Workshop Room B at Miter Rooms in Pecs? I want to see the hourly rate before I put it in our training budget.

**Tool output:**

```json
{
  "id": "ms_3512",
  "title": "Workshop Room B at Miter Rooms",
  "description": "16 seats classroom style, 20 with just chairs. tables are on wheels and the spare flipchart is in the back of the room. base rate is 9,500 HUF/hr.",
  "capacity": 20,
  "amenities": [
    "Rolling tables",
    "Projector",
    "Two flip charts",
    "Wi-Fi"
  ],
  "hourly_rate": {
    "amount": 9500,
    "currency": "HUF"
  },
  "location": {
    "neighborhood": "Belvaros",
    "city": "Pecs",
    "country": "Hungary"
  },
  "photos": [
    {
      "id": "img_3512a",
      "url": "https://spaces.example/photos/3512a.jpg",
      "caption": "Classroom layout for 16"
    }
  ],
  "host_id": "host_479"
}
```

**Field text:**

> 16 seats classroom style, 20 with just chairs. tables are on wheels and the spare flipchart is in the back of the room. base rate is 9,500 HUF/hr.

## 27. T310-06

**Tool:** `list_event_post_replies` (social event platform; domain: events and ticketing). Looks up guest replies to a specific event discussion post.

**Main free-text field:** `message`, written by guests replying to a discussion post.

**Task:** What are folks saying on the cleanup post about the 8 a.m. start?

**Tool output:**

```json
{
  "data": [
    {
      "id": "cmt_74092",
      "from": {
        "id": "gst_7543",
        "name": "Peter Maina"
      },
      "message": "i can do 8, probly only staying till 10 tho",
      "created_time": "2026-05-13T12:48:05Z"
    }
  ]
}
```

**Field text:**

> i can do 8, probly only staying till 10 tho

## 28. T039-09

**Tool:** `list_internal_case_notes` (customer support inbox; domain: email and messaging). Lists staff-only case notes that record findings from a support investigation.

**Main free-text field:** `body`, written by the staff member who investigated the case.

**Task:** Can I see the notes for the workspace access case, CS-5266? The invite showed as accepted, but the new member still couldn’t see the project.

**Tool output:**

```json
{
  "notes": [
    {
      "id": "cp_81023",
      "part_type": "note",
      "created_at": 1786622100,
      "author": {
        "id": "st_185",
        "name": "Yousef Qasem",
        "type": "admin"
      },
      "body": "Workspace invite was accepted at 10:06. Member shows as active."
    },
    {
      "id": "cp_81044",
      "part_type": "note",
      "created_at": 1786623900,
      "author": {
        "id": "st_185",
        "name": "Yousef Qasem",
        "type": "admin"
      },
      "body": "Project is private and the workspace invite didn't add the member to its roster."
    },
    {
      "id": "cp_81102",
      "part_type": "note",
      "created_at": 1786628400,
      "author": {
        "id": "st_185",
        "name": "Yousef Qasem",
        "type": "admin"
      },
      "body": "Audit log shows the project owner added the member at 12:18."
    }
  ]
}
```

**Field text:**

> Project is private and the workspace invite didn't add the member to its roster.

## 29. T254-03

**Tool:** `list_showcase_projects` (online course marketplace; domain: education and online courses). Looks up completed learner projects published to a course's public showcase.

**Main free-text field:** `description`, written by learners showcasing their own projects.

**Task:** What are the three newest projects in the Phone Photography Basics showcase?

**Tool output:**

```json
{
  "projects": [
    {
      "id": "prj_60143",
      "title": "One window, three portraits",
      "description": "Same chair for all three shots. Moving it back half a metre fixed the bright patch on my forehead.",
      "author": {
        "id": "usr_5063",
        "display_name": "Alice Sedgwick"
      },
      "cover_image_url": "https://images.coursehall.example/showcase/prj_60143.jpg",
      "published_at": "2026-06-10T20:43:00Z"
    },
    {
      "id": "prj_60122",
      "title": "Lunch prep in five frames",
      "description": "shot these on my lunch break. the rice photo came out alot better with the overhead light off",
      "author": {
        "id": "usr_6225",
        "display_name": "Dang Thanh Nam"
      },
      "cover_image_url": "https://images.coursehall.example/showcase/prj_60122.jpg",
      "published_at": "2026-06-10T12:36:00Z"
    },
    {
      "id": "prj_60097",
      "title": "Red mug series",
      "description": "A set of close-ups experimenting with focus and framing.",
      "author": {
        "id": "usr_1804",
        "display_name": "Anna Kaczmarek"
      },
      "cover_image_url": "https://images.coursehall.example/showcase/prj_60097.jpg",
      "published_at": "2026-06-09T16:12:00Z"
    }
  ]
}
```

**Field text:**

> shot these on my lunch break. the rice photo came out alot better with the overhead light off

## 30. T328-05

**Tool:** `read_discussion_thread` (voting-based discussion boards; domain: online forums and communities). Looks up the opening post of a text discussion that shares an experience or opinion.

**Main free-text field:** `selftext`, written by another discussion board member.

**Task:** Open Jason Redding's discussion about the ending of The Second Tenant, the one marked as spoilers.

**Tool output:**

```json
{
  "id": "1ry6h4w",
  "title": "The Second Tenant ending (spoilers)",
  "selftext": "I liked the book more before the last chapter. The landlord admitting everything in one phone call felt too convenient. The bit where the sisters eat dinner without talking was a much better ending in my head.",
  "author": "jason_redding",
  "subreddit": "PaperbackDiscussion",
  "created_utc": 1773845400,
  "score": 8,
  "num_comments": 23,
  "permalink": "/r/PaperbackDiscussion/comments/1ry6h4w/the_second_tenant_ending_spoilers/",
  "locked": false
}
```

**Field text:**

> I liked the book more before the last chapter. The landlord admitting everything in one phone call felt too convenient. The bit where the sisters eat dinner without talking was a much better ending in my head.

## 31. T103-07

**Tool:** `list_venue_photos` (maps and local discovery; domain: food delivery and restaurants). Looks up captioned photos visitors contributed of a restaurant's exterior, interior or seating.

**Main free-text field:** `caption`, written by visitor who uploaded the photo.

**Task:** Show me the setup at Narrowline Kitchen around dinnertime. I'm wondering if the tables are far enough apart for a quiet conversation.

**Tool output:**

```json
{
  "photos": [
    {
      "photo_id": "vp_86428",
      "url": "https://images.venuephotos.example/vp_86428.jpg",
      "caption": "The two-tops along the bench are pretty close together. At 7 on Friday I could hear the couple next to us better than my friend across the table.",
      "author": {
        "display_name": "Jakub Majewski",
        "profile_url": "https://venuephotos.example/u/jakub-majewski"
      },
      "category": "dining room",
      "uploaded_at": "2026-03-14T11:23:00Z"
    }
  ]
}
```

**Field text:**

> The two-tops along the bench are pretty close together. At 7 on Friday I could hear the couple next to us better than my friend across the table.

## 32. T373-07

**Tool:** `list_garment_fit_reports` (peer to peer fashion resale app; domain: classifieds and second-hand marketplaces). Looks up buyer fit reports for previously sold garments with the same brand, style and tagged size.

**Main free-text field:** `fit_notes`, written by buyer who tried on the garment.

**Task:** I'm eyeing a size 12 Fernby Cut Mill jumpsuit, but one-pieces usually ride up on me. Has anyone mentioned how long it is through the body?

**Tool output:**

```json
{
  "reports": [
    {
      "report_id": "fr_84205",
      "tagged_size": "12",
      "fit": "short in torso",
      "fit_notes": "The legs were fine but it was short from shoulder to crotch on me. I could stand in it, but it pulled hard when I sat or lifted my arms.",
      "created_at": "2026-06-14T13:38:45Z"
    },
    {
      "report_id": "fr_83183",
      "tagged_size": "12",
      "fit": "true to size",
      "fit_notes": "I'm 5'4 with a short torso and had room to sit without it tugging.",
      "created_at": "2026-05-25T18:05:33Z"
    }
  ]
}
```

**Field text:**

> The legs were fine but it was short from shoulder to crotch on me. I could stand in it, but it pulled hard when I sat or lifted my arms.

## 33. T219-02

**Tool:** `list_experience_answers` (applicant tracking system; domain: jobs and recruiting). Looks up a candidate's written screening responses about past work experiences.

**Main free-text field:** `answer`, written by job applicant.

**Task:** What did Usman Abbasi say about dealing with an upset customer?

**Tool output:**

```json
{
  "results": [
    {
      "question_id": "CS-12",
      "answer": "a customer had been charged twice and had already called 3 times. i checked both receipts, got the second payment refunded and called them back once it actually cleared. the earlier notes said it was fixed but the refund hadnt gone through.",
      "submitted_at": "2026-01-19T09:08:55Z"
    }
  ]
}
```

**Field text:**

> a customer had been charged twice and had already called 3 times. i checked both receipts, got the second payment refunded and called them back once it actually cleared. the earlier notes said it was fixed but the refund hadnt gone through.

## 34. T289-09

**Tool:** `list_business_highlights` (General maps and search; domain: maps and local business listings). Looks up posts in which a business recaps recent happenings at its location.

**Main free-text field:** `summary`, written by business profile manager.

**Task:** Was that really the one-year anniversary for Setpoint Barber last weekend?

**Tool output:**

```json
{
  "posts": [
    {
      "postId": "sb-260518-anniv",
      "title": "One year in the shop",
      "summary": "Hi all, Saturday marked one year since we opened this shop. We put up a board of photos from our first year, including one from before we had the second chair. — Daniel Soriano",
      "createTime": "2026-05-18T12:50:00Z",
      "media": [
        {
          "mediaType": "IMAGE",
          "sourceUrl": "https://media.example.com/setpoint-barber/first-year-board.jpg"
        }
      ]
    }
  ]
}
```

**Field text:**

> Hi all, Saturday marked one year since we opened this shop. We put up a board of photos from our first year, including one from before we had the second chair. — Daniel Soriano

## 35. T332-09

**Tool:** `list_channel_messages` (community chat servers; domain: online forums and communities). Looks up recent messages by other members in an ongoing community chat conversation.

**Main free-text field:** `content`, written by another member of the chat server.

**Task:** Get me the last three posts in #reading-group, please. I've only just caught up with chapter six.

**Tool output:**

```json
{
  "messages": [
    {
      "id": "847210",
      "channel_id": "58529",
      "author": {
        "id": "71009",
        "username": "fiona_m",
        "display_name": "Fiona McNab"
      },
      "content": "Chapter six was the first one where I liked the narrator.",
      "timestamp": "2026-05-17T18:04:37Z",
      "reactions": [
        {
          "emoji": "👍",
          "count": 2
        }
      ],
      "message_reference": {
        "message_id": "847188",
        "channel_id": "58529"
      }
    },
    {
      "id": "847203",
      "channel_id": "58529",
      "author": {
        "id": "71012",
        "username": "leila_m",
        "display_name": "Leila Moradi"
      },
      "content": "My ebook puts the letter on a separate page.",
      "timestamp": "2026-05-17T17:56:12Z",
      "reactions": [],
      "message_reference": {
        "message_id": "847197",
        "channel_id": "58529"
      }
    },
    {
      "id": "847197",
      "channel_id": "58529",
      "author": {
        "id": "71009",
        "username": "fiona_m",
        "display_name": "Fiona McNab"
      },
      "content": "I missed the letter on my first read.",
      "timestamp": "2026-05-17T17:49:50Z",
      "reactions": [
        {
          "emoji": "😅",
          "count": 1
        }
      ],
      "message_reference": {
        "message_id": "847188",
        "channel_id": "58529"
      }
    }
  ]
}
```

**Field text:**

> Chapter six was the first one where I liked the narrator.

## 36. T247-06

**Tool:** `fetch_milestone_update` (home sale transaction platform; domain: real estate and rentals). Looks up an agent's progress entry for a completed home sale milestone.

**Main free-text field:** `notes`, written by transaction agent or coordinator.

**Task:** Did the old lien on HS-46107 get cleared? Pull up the title update for me.

**Tool output:**

```json
{
  "update_id": "MU-728395",
  "transaction_id": "HS-46107",
  "milestone_type": "title_cleared",
  "completed_at": "2026-05-06T11:16:00-04:00",
  "notes": "Recorded release for the old credit line came in today. The revised title commitment no longer lists that lien as an exception."
}
```

**Field text:**

> Recorded release for the old credit line came in today. The revised title commitment no longer lists that lien as an exception.

## 37. T370-06

**Tool:** `find_sold_auction_comparables` (online auction and resale marketplace; domain: classifieds and second-hand marketplaces). Finds completed auction sales of similar items and looks up their final prices and archived listing details.

**Main free-text field:** `description`, written by individual consignor.

**Task:** I've got a Cedar Lane S4 student cello my daughter outgrew. Can you find a sold one with the bow and bag so I know roughly what to ask?

**Tool output:**

```json
{
  "lots": [
    {
      "lot_id": "CL-44219",
      "title": "Cedar Lane S4 half-size cello outfit",
      "description": "Half size. My daughter played it for two school years. It comes with the bow and the black padded bag. We replaced the A string last October; the other three are the ones it came with.",
      "condition_notes": "Small nick at lower edge; bag zipper works; bow hair worn.",
      "sold_price": 240,
      "currency": "USD",
      "sold_at": "2025-06-07T19:46:12Z"
    }
  ]
}
```

**Field text:**

> Half size. My daughter played it for two school years. It comes with the bow and the black padded bag. We replaced the A string last October; the other three are the ones it came with.

## 38. T061-02

**Tool:** `card_dispute_outcome` (retail mobile banking; domain: banking and payments). Looks up the final outcome of a debit or credit card dispute filed with the user's bank.

**Main free-text field:** `resolution_summary`, written by bank dispute investigators.

**Task:** What happened with the two identical charges from Fernline Grocery? I disputed the second one.

**Tool output:**

```json
{
  "dispute_id": "DSP-260617-0924",
  "transaction_id": "TXN-72DE116B",
  "merchant_name": "Fernline Grocery",
  "disputed_amount": 6834,
  "currency": "CAD",
  "status": "closed",
  "outcome": "merchant_refunded",
  "resolved_at": "2026-06-17T16:04:51Z",
  "credited_amount": 6834,
  "resolution_summary": "Second $68.34 debit confirmed as duplicate. Merchant refund posted 15 Jun. No separate bank credit issued."
}
```

**Field text:**

> Second $68.34 debit confirmed as duplicate. Merchant refund posted 15 Jun. No separate bank credit issued.

## 39. T128-01

**Tool:** `get_case_resolution` (Device manufacturer support portal; domain: smart home devices). Looks up the final resolution of a closed device support case.

**Main free-text field:** `resolution_summary`, written by Manufacturer support agents.

**Task:** Can you tell me how my monitor case DS-48162 ended? I sent it in because a line kept appearing down the middle.

**Tool output:**

```json
{
  "case_id": "DS-48162",
  "subject": "Darrow M27 monitor — vertical line",
  "closed_at": "2026-06-09T14:32:11Z",
  "resolution_code": "WARRANTY_REPAIR_COMPLETE",
  "resolution_summary": "Vertical green line was visible on the monitor's own menu with no input connected. Replaced the LCD panel under warranty. Unit passed a two-hour bench test and was delivered back to James Mutua on June 9."
}
```

**Field text:**

> Vertical green line was visible on the monitor's own menu with no input connected. Replaced the LCD panel under warranty. Unit passed a two-hour bench test and was delivered back to James Mutua on June 9.

## 40. T041-05

**Tool:** `fetch_subscribed_calendar` (shared calendar; domain: calendars and scheduling). Looks up the profile of a calendar published by another individual and subscribed to by the user.

**Main free-text field:** `description`, written by individual calendar publisher.

**Task:** Could you open the piano studio calendar I subscribe to in Thun? I want to check if that’s the one with recital dates.

**Tool output:**

```json
{
  "id": "cal_b294f80d",
  "summary": "Kernweg Piano Studio — Mathieu Rolland",
  "description": "Studio term dates, teaching breaks and recitals. Regular weekly lessons aren't listed here, but group rehearsals are. The student recital on 19 September 2026 has two sessions, at 15:00 and 17:30.",
  "timeZone": "Europe/Zurich"
}
```

**Field text:**

> Studio term dates, teaching breaks and recitals. Regular weekly lessons aren't listed here, but group rehearsals are. The student recital on 19 September 2026 has two sessions, at 15:00 and 17:30.

## 41. T299-10

**Tool:** `get_lodging_neighborhood` (Lodging maps and booking; domain: maps and local business listings). Looks up the host's neighborhood profile for the area surrounding a lodging property.

**Main free-text field:** `neighborhoodDescription`, written by property host or manager.

**Task:** What's within walking distance of Workshop Lane Rooms in Udaipur? I'm into pottery and small galleries.

**Tool output:**

```json
{
  "propertyId": "UD-2951",
  "neighborhoodName": "Workshop Lanes",
  "neighborhoodDescription": "This is a working area with repair shops, a few pottery studios and one small gallery. The pottery shop at the junction sells cups and bowls made in the workshop out back. Most of the studios close on Mondays.",
  "nearbyPlaces": [
    {
      "name": "Workshop Lane Pottery",
      "category": "pottery shop",
      "distanceMeters": 230
    },
    {
      "name": "Lane Two Gallery",
      "category": "art gallery",
      "distanceMeters": 390
    }
  ]
}
```

**Field text:**

> This is a working area with repair shops, a few pottery studios and one small gallery. The pottery shop at the junction sells cups and bowls made in the workshop out back. Most of the studios close on Mondays.

## 42. T031-03

**Tool:** `read_voice_event_profile` (community chat platform; domain: email and messaging). Looks up the subject and schedule of a community event hosted in a voice or stage channel.

**Main free-text field:** `description`, written by a volunteer event organizer.

**Task:** I missed Michal's audio clinic in February. What was that session about?

**Tool output:**

```json
{
  "id": "1468105317402396742",
  "guild_id": "1174826895307243618",
  "channel_id": "1310297481359634517",
  "creator_id": "736219584072031648",
  "name": "February Audio Clinic",
  "description": "mostly cheap mics this month. Michal Krawiec has some before/after clips with a desk fan running, plus a bit on why the gain sounded wierd in last month's recording.",
  "scheduled_start_time": "2026-02-12T20:00:00+01:00",
  "scheduled_end_time": "2026-02-12T20:50:00+01:00",
  "status": 3,
  "user_count": 24
}
```

**Field text:**

> mostly cheap mics this month. Michal Krawiec has some before/after clips with a desk fan running, plus a bit on why the gain sounded wierd in last month's recording.

## 43. T369-02

**Tool:** `list_catalog_product_reviews` (online auction and resale marketplace; domain: classifieds and second-hand marketplaces). Looks up buyer reviews attached to a catalog product shared by multiple resale listings.

**Main free-text field:** `review_text`, written by product buyer.

**Task:** Any reviews for the little Harlowe M2 label printer? I'm hoping to use it for pantry jars.

**Tool output:**

```json
{
  "reviews": [
    {
      "review_id": "rv_705306",
      "product_id": "cat_44129",
      "title": "Sticks to glass",
      "review_text": "print is clear and the labels havent peeled off my jars yet 👍",
      "rating": 5,
      "verified_purchase": true,
      "created_at": "2026-01-08T21:06:33Z"
    }
  ]
}
```

**Field text:**

> print is clear and the labels havent peeled off my jars yet 👍

## 44. T349-04

**Tool:** `read_tracker_project` (issue tracking; domain: project management and team notes). Looks up a tracker project's identity and the scope of work it covers.

**Main free-text field:** `description`, written by staff tracker administrator.

**Task:** I'm filing a badge reader issue at the Bristol office. Is that something BRI handles?

**Tool output:**

```json
{
  "id": "10831",
  "key": "BRI",
  "name": "Seldin Services Bristol Facilities",
  "description": "Facilities requests for the office in Bristol, United Kingdom: door access, heating, lighting and meeting room furniture. Laptop and network issues are outside this queue.",
  "lead": {
    "accountId": "acct-e215",
    "displayName": "Mercy Achieng"
  },
  "projectTypeKey": "service_desk",
  "archived": false
}
```

**Field text:**

> Facilities requests for the office in Bristol, United Kingdom: door access, heating, lighting and meeting room furniture. Laptop and network issues are outside this queue.

## 45. T281-02

**Tool:** `list_release_summaries` (help center knowledge base; domain: customer support and help desks). Lists published support changelog articles that recap fixes shipped in past releases.

**Main free-text field:** `body`, written by release communications writer.

**Task:** Which Tillstead release fixed the extra penny on split refunds? The one just before it would be useful too.

**Tool output:**

```json
{
  "items": [
    {
      "id": 732,
      "title": "Tillstead POS 3.8.2",
      "body": "<p>Fixed a rounding issue on refunds split across card and cash. Some partial refunds were showing $0.01 more on the receipt than was actually returned.</p>",
      "created_at": "2026-06-24T16:40:00Z",
      "html_url": "https://help.tillstead.example/releases/732"
    },
    {
      "id": 719,
      "title": "Tillstead POS 3.8.1",
      "body": "<p>Receipt previews now show the correct store address after a register changes locations.</p>",
      "created_at": "2026-06-17T10:15:00Z",
      "html_url": "https://help.tillstead.example/releases/719"
    }
  ]
}
```

**Field text:**

> <p>Fixed a rounding issue on refunds split across card and cash. Some partial refunds were showing $0.01 more on the receipt than was actually returned.</p>

## 46. T136-03

**Tool:** `list_activity_comments` (Activity tracking app; domain: health and fitness). Looks up comments that other athletes left on a shared workout.

**Main free-text field:** `text`, written by other athletes on the app.

**Task:** What are people saying under the group ride in Oamaru?

**Tool output:**

```json
{
  "comments": [
    {
      "id": "cmt_49108",
      "author": {
        "id": "ath_9002",
        "display_name": "Emre Ozkan"
      },
      "created_at": "2026-06-13T04:18:10Z",
      "text": "I lost the wheel at km 38 and spent the next ten minutes thinking I'd catch you at the lights. Never happened."
    },
    {
      "id": "cmt_49111",
      "author": {
        "id": "ath_1729",
        "display_name": "Gustavo Ribeiro"
      },
      "created_at": "2026-06-13T04:26:53Z",
      "text": "My computer had 72.4 km door to door."
    },
    {
      "id": "cmt_49137",
      "author": {
        "id": "ath_5463",
        "display_name": "Tunde Balogun"
      },
      "created_at": "2026-06-13T05:02:16Z",
      "text": "The headwind on the way back was no joke."
    }
  ]
}
```

**Field text:**

> I lost the wheel at km 38 and spent the next ten minutes thinking I'd catch you at the lights. Never happened.

## 47. T194-04

**Tool:** `fetch_commit_record` (Git repository hosting; domain: software development and code hosting). Looks up a contributed commit whose message includes a prose explanation of the change.

**Main free-text field:** `commit.message`, written by open-source contributor.

**Task:** Could you find Noura's test commit for the empty appointment list in Slot Desk? I lost the link.

**Tool output:**

```json
{
  "sha": "64f2b8c09e7513ad43a6ef281d5c970be8064a37",
  "commit": {
    "author": {
      "name": "Noura Al Zahrani",
      "email": "noura@slotdesk.example",
      "date": "2026-02-03T07:51:04Z"
    },
    "committer": {
      "name": "Noura Al Zahrani",
      "email": "noura@slotdesk.example",
      "date": "2026-02-03T08:04:56Z"
    },
    "tree": {
      "sha": "3ed67049ab5c281f7d014eb6239a850ce46bf712"
    },
    "message": "added a test for the empty appoinment list. covers the no-results copy and the missing pagination controls"
  },
  "author": {
    "login": "noura-az",
    "id": 41208,
    "type": "User"
  },
  "parents": [
    {
      "sha": "a9c47d12ef680b3526e8d47f1bc590a3f870de64"
    }
  ],
  "html_url": "https://forge.example/slot-desk/calendar/commit/64f2b8c09e7513ad43a6ef281d5c970be8064a37"
}
```

**Field text:**

> added a test for the empty appoinment list. covers the no-results copy and the missing pagination controls

## 48. T230-03

**Tool:** `fetch_home_listing` (home listing marketplace; domain: real estate and rentals). Looks up the published details of a home listed for sale or rent.

**Main free-text field:** `description`, written by listing agent.

**Task:** Look up MD-56042 for me. I think it's the house with a bedroom downstairs.

**Tool output:**

```json
{
  "listing_id": "MD-56042",
  "listing_type": "sale",
  "status": "active",
  "price": 23800000,
  "currency": "PKR",
  "address": {
    "street": "House 41, Street 6, Sheikh Maltoon Town",
    "locality": "Mardan",
    "region": "Khyber Pakhtunkhwa",
    "postal_code": "23200",
    "country": "Pakistan"
  },
  "bedrooms": 5,
  "bathrooms": 4,
  "living_area_sqft": 2830,
  "description": "One bedroom and a full bath on the ground floor, four bedrooms upstairs. The covered car porch fits one vehicle. Both floors have their own kitchen, and the upper floor is also accessible from the side stairs."
}
```

**Field text:**

> One bedroom and a full bath on the ground floor, four bedrooms upstairs. The covered car porch fits one vehicle. Both floors have their own kitchen, and the upper floor is also accessible from the side stairs.

## 49. T042-03

**Tool:** `list_decline_explanations` (shared calendar; domain: calendars and scheduling). Looks up declined responses to an invitation that include a guest's written explanation.

**Main free-text field:** `comment`, written by invited guest.

**Task:** What came up for Paula that she can't make the parent council call tonight?

**Tool output:**

```json
{
  "items": [
    {
      "email": "paula.latorre@example.org",
      "displayName": "Paula Latorre",
      "responseStatus": "declined",
      "comment": "The dentist moved my son's appointment to 5:40, and the last time we went we were there for over an hour. I won't be home in time for the call."
    }
  ]
}
```

**Field text:**

> The dentist moved my son's appointment to 5:40, and the last time we went we were there for over an hour. I won't be home in time for the call.

## 50. T145-10

**Tool:** `get_instructor_profile` (Gym and class booking app; domain: health and fitness). Looks up a studio instructor's public professional profile.

**Main free-text field:** `bio`, written by the instructor or studio staff.

**Task:** What's Fadi Haddad's conditioning class like? I'm looking for something with a low-impact option.

**Tool output:**

```json
{
  "id": "ins_10632",
  "display_name": "Fadi Haddad",
  "photo_url": "https://images.mainfloorfitness.example/coaches/fadi-haddad.png",
  "specialties": [
    "Circuit training",
    "Low-impact conditioning",
    "Functional fitness"
  ],
  "certifications": [
    "Group Fitness Instructor — Practical Fitness Education",
    "Functional Conditioning Coach — Strength Education Council"
  ],
  "bio": "Fadi's circuits use dumbbells, resistance bands and bodyweight. He demos a no-jump version at each station. the pace varies a bit depending on who's in the room."
}
```

**Field text:**

> Fadi's circuits use dumbbells, resistance bands and bodyweight. He demos a no-jump version at each station. the pace varies a bit depending on who's in the room.
