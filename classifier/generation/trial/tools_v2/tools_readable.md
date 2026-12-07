# Tools returned by ChatGPT

## travel and accommodation

**1. hotel_property_details**  (hotel booking platform; returns a record)
- What it does: Looks up a hotel’s property listing by property ID.
- Fields: property_id (string), name (string), description (string), address (object), latitude (number), longitude (number), star_rating (number), amenities (list), images (list), room_count (number)
- Main free-text field: `description`, written by hotel listing team (staff)

**2. verified_stay_reviews**  (hotel booking platform; returns a list)
- What it does: Looks up reviews submitted by guests after verified stays at a hotel.
- Fields: review_id (string), property_id (string), reviewer (object), rating (number), title (string), positive (string), negative (string), stay_date (string), created_at (string), language (string)
- Main free-text field: `positive`, written by hotel guest (public)

**3. hotel_room_details**  (hotel booking platform; returns a record)
- What it does: Looks up the layout and features of a specific room type at a hotel.
- Fields: room_type_id (string), name (string), room_description (string), size_sqm (number), max_occupancy (number), beds (list), amenities (list)
- Main free-text field: `room_description`, written by hotel inventory team (staff)

**4. property_feature_answers**  (hotel booking platform; returns a list)
- What it does: Looks up published hotel replies to factual questions about the property’s physical features.
- Fields: answer_id (string), question_id (string), answer_text (string), answered_at (string)
- Main free-text field: `answer_text`, written by hotel representative (staff)

**5. attraction_visitor_reviews**  (maps and local discovery; returns a list)
- What it does: Looks up visitor ratings and reviews for a sightseeing attraction on the map.
- Fields: review_id (string), place_id (string), author (object), rating (number), text (string), publish_time (string), language_code (string)
- Main free-text field: `text`, written by attraction visitor (public)

**6. map_contributor_profile**  (maps and local discovery; returns a record)
- What it does: Looks up the public profile of a contributor who shares sightseeing reviews and photos.
- Fields: user_id (string), display_name (string), bio (string), contribution_count (number)
- Main free-text field: `bio`, written by map contributor (public)

**7. shared_sightseeing_list**  (maps and local discovery; returns a record)
- What it does: Looks up a publicly shared collection of sightseeing places saved by a map user.
- Fields: list_id (string), title (string), description (string), author (object), places (list), updated_at (string)
- Main free-text field: `description`, written by public list creator (public)

**8. attraction_owner_posts**  (maps and local discovery; returns a list)
- What it does: Looks up general-interest posts published on an attraction’s map profile, excluding notices and promotions.
- Fields: post_id (string), place_id (string), summary (string), media (list), create_time (string)
- Main free-text field: `summary`, written by attraction profile manager (staff)

**9. airline_cabin_profile**  (flight comparison service; returns a record)
- What it does: Looks up a carrier’s published profile for a cabin class on a specified aircraft configuration.
- Fields: airline_code (string), aircraft_type (string), cabin_class (string), cabin_description (string), seat_pitch_inches (number), seat_width_inches (number), amenities (list)
- Main free-text field: `cabin_description`, written by airline product team (staff)

**10. airline_passenger_reviews**  (flight comparison service; returns a list)
- What it does: Looks up passenger reviews of an airline, optionally narrowed to a route or cabin class.
- Fields: review_id (string), airline_code (string), flight (object), overall_rating (number), title (string), review_text (string), verified (boolean)
- Main free-text field: `review_text`, written by airline passenger (public)

**11. holiday_home_listing**  (vacation rental marketplace; returns a record)
- What it does: Looks up a professionally managed holiday home’s rental listing and home-specific features.
- Fields: listing_id (string), name (string), description (string), neighborhood_overview (string), property_type (string), accommodates (number), bedrooms (number), bathrooms (number), amenities (list), host (object)
- Main free-text field: `description`, written by professional rental host (staff)

**12. rental_guest_profile**  (vacation rental marketplace; returns a record)
- What it does: Looks up the profile a rental guest shares with other members of the marketplace.
- Fields: user_id (string), first_name (string), about (string), member_since (string), languages (list)
- Main free-text field: `about`, written by vacation rental guest (public)

**13. rental_review_response**  (vacation rental marketplace; returns a record)
- What it does: Looks up the professional host’s public response to a particular guest review.
- Fields: review_id (string), host_id (string), response (string), created_at (string)
- Main free-text field: `response`, written by professional rental host (staff)

**14. guided_tour_overview**  (tours and activities marketplace; returns a record)
- What it does: Looks up a guided tour’s experience overview and supplier catalog details.
- Fields: product_code (string), title (string), description (string), duration_minutes (number), destinations (list), languages (list), supplier (object)
- Main free-text field: `description`, written by tour operator (staff)

**15. tour_participant_reviews**  (tours and activities marketplace; returns a list)
- What it does: Looks up feedback and ratings from travelers who took a particular tour.
- Fields: review_id (string), product_code (string), rating (number), text (string), travel_date (string), published_at (string)
- Main free-text field: `text`, written by tour participant (public)

**16. local_guide_profile**  (tours and activities marketplace; returns a record)
- What it does: Looks up the professional profile of an individual guide featured on a tour listing.
- Fields: guide_id (string), display_name (string), biography (string), languages (list), profile_image_url (string)
- Main free-text field: `biography`, written by professional tour guide (staff)

**17. trip_journal_entries**  (travel journal community; returns a list)
- What it does: Looks up the dated journal entries a traveler published for a trip.
- Fields: entry_id (string), trip_id (string), title (string), body (string), entry_date (string), location (object)
- Main free-text field: `body`, written by travel journal author (public)

**18. journal_reader_comments**  (travel journal community; returns a list)
- What it does: Looks up readers’ published reactions to a travel journal entry.
- Fields: comment_id (string), author (object), body (string), created_at (string)
- Main free-text field: `body`, written by journal reader (public)

**19. completed_trip_itinerary**  (travel journal community; returns a record)
- What it does: Looks up the actual stops and visit notes in a traveler’s published itinerary for a completed trip.
- Fields: trip_id (string), title (string), start_date (string), end_date (string), stops (list)
- Main free-text field: `stops.visit_notes`, written by traveler who took the trip (public)

**20. trip_album_photos**  (travel journal community; returns a list)
- What it does: Looks up captioned photographs from a traveler’s public trip album.
- Fields: photo_id (string), image_url (string), caption (string), taken_at (string), location (object)
- Main free-text field: `caption`, written by traveler who uploaded the photo (public)

**21. scenic_rail_route**  (rail travel guide; returns a record)
- What it does: Looks up an editorial overview of a scenic passenger rail route.
- Fields: route_id (string), name (string), overview (string), stations (list), distance_km (number), operator_name (string)
- Main free-text field: `overview`, written by rail travel editor (staff)

**22. rail_station_history**  (rail travel guide; returns a record)
- What it does: Looks up the architectural and historical background of a passenger rail station featured in the guide.
- Fields: station_code (string), name (string), history (string), opening_year (number)
- Main free-text field: `history`, written by rail travel guide editor (staff)

**23. airport_lounge_details**  (airport lounge finder; returns a record)
- What it does: Looks up a lounge’s location within an airport and its published facility details.
- Fields: lounge_id (string), name (string), airport_code (string), terminal (string), airside (boolean), description (string), amenities (list)
- Main free-text field: `description`, written by lounge operator (staff)

**24. lounge_visit_reviews**  (airport lounge finder; returns a list)
- What it does: Looks up travelers’ reviews of past visits to a specific airport lounge.
- Fields: review_id (string), rating (number), comment (string), visit_date (string)
- Main free-text field: `comment`, written by lounge visitor (public)

## smart home devices

**1. get_hub_integration**  (smart home hub app; returns a record)
- What it does: Looks up a device integration in the hub's compatibility directory.
- Fields: integrationId (string), name (string), description (string), supportedDeviceTypes (list), localControl (boolean)
- Main free-text field: `description`, written by integration publisher staff (staff)

**2. get_shared_routine**  (smart home hub app; returns a record)
- What it does: Looks up a household automation routine published in the hub's community gallery.
- Fields: routineId (string), name (string), description (string), author (object), deviceCategories (list), likeCount (number), publishedAt (string)
- Main free-text field: `description`, written by routine creator from the community (public)

**3. list_routine_comments**  (smart home hub app; returns a list)
- What it does: Looks up community comments on a published automation routine.
- Fields: commentId (string), author (object), body (string), createdAt (string)
- Main free-text field: `body`, written by hub community member (public)

**4. get_device_listing**  (smart device shopping app; returns a record)
- What it does: Looks up the retail listing for a connected home device.
- Fields: sku (string), title (string), brand (string), modelNumber (string), description (string), price (object), inStock (boolean), connectivity (list), images (list), averageRating (number)
- Main free-text field: `description`, written by seller's catalog team (staff)

**5. list_device_reviews**  (smart device shopping app; returns a list)
- What it does: Looks up customer reviews of a connected device sold through the retailer.
- Fields: reviewId (string), rating (number), title (string), reviewText (string), nickname (string), verifiedPurchase (boolean), submissionTime (string)
- Main free-text field: `reviewText`, written by retail customer (public)

**6. list_compatibility_answers**  (smart device shopping app; returns a list)
- What it does: Looks up shopper answers that report whether a listed device worked with another hub, controller, or accessory.
- Fields: answerId (string), questionId (string), answerText (string), authorName (string), helpfulCount (number), createdAt (string)
- Main free-text field: `answerText`, written by shopper with experience using the device (public)

**7. get_open_box_condition**  (smart device shopping app; returns a record)
- What it does: Looks up the recorded condition of a specific open-box smart home device.
- Fields: offerId (string), conditionGrade (string), conditionDescription (string), accessories (list)
- Main free-text field: `conditionDescription`, written by retail returns inspector (staff)

**8. get_home_voice_skill**  (smart speaker companion app; returns a record)
- What it does: Looks up a voice skill that controls or reports on connected home devices.
- Fields: skillId (string), name (string), summary (string), description (string), publisherId (string), locales (list), accountLinkingRequired (boolean), averageRating (number)
- Main free-text field: `description`, written by voice skill publisher staff (staff)

**9. list_voice_skill_reviews**  (smart speaker companion app; returns a list)
- What it does: Looks up user reviews of a voice skill for connected home devices.
- Fields: reviewId (string), rating (number), title (string), body (string), reviewerName (string), createdAt (string)
- Main free-text field: `body`, written by voice skill user (public)

**10. get_skill_publisher**  (smart speaker companion app; returns a record)
- What it does: Looks up the public profile of a publisher in the home voice skill directory.
- Fields: publisherId (string), displayName (string), bio (string), logoUrl (string)
- Main free-text field: `bio`, written by publisher's profile editor (staff)

**11. get_shared_camera_clip**  (home camera and doorbell app; returns a record)
- What it does: Looks up the metadata and caption for a home camera clip shared with the user's account.
- Fields: clipId (string), caption (string), sharedBy (object), recordedAt (string), durationSeconds (number), thumbnailUrl (string)
- Main free-text field: `caption`, written by camera owner who shared the clip (public)

**12. list_camera_sighting_posts**  (home camera and doorbell app; returns a list)
- What it does: Looks up neighborhood feed posts recounting sightings captured by residents' home cameras.
- Fields: postId (string), title (string), body (string), category (string), areaName (string), media (list), createdAt (string), commentCount (number)
- Main free-text field: `body`, written by resident posting to the camera community (public)

**13. list_sighting_replies**  (home camera and doorbell app; returns a list)
- What it does: Looks up neighbors' replies to a camera sighting post.
- Fields: commentId (string), text (string), displayName (string), createdAt (string)
- Main free-text field: `text`, written by neighbor using the community feed (public)

**14. get_camera_monitoring_case**  (home camera and doorbell app; returns a record)
- What it does: Looks up the closed case record for a camera event reviewed by a professional monitoring service.
- Fields: caseId (string), eventId (string), eventType (string), openedAt (string), closedAt (string), disposition (string), operatorSummary (string)
- Main free-text field: `operatorSummary`, written by monitoring center operator (staff)

**15. get_shared_light_scene**  (smart lighting app; returns a record)
- What it does: Looks up a color and brightness preset published in the lighting app's community gallery.
- Fields: sceneId (string), name (string), description (string), creator (object), palette (list), previewUrl (string)
- Main free-text field: `description`, written by lighting scene creator (public)

**16. list_scene_room_photos**  (smart lighting app; returns a list)
- What it does: Looks up captioned room photos that community members shared showing a lighting scene in use.
- Fields: photoId (string), imageUrl (string), caption (string), uploadedBy (object), uploadedAt (string)
- Main free-text field: `caption`, written by lighting app user who shared the photo (public)

**17. get_lighting_collection**  (smart lighting app; returns a record)
- What it does: Looks up an editor-curated collection of smart lighting scenes.
- Fields: collectionId (string), title (string), editorialDescription (string), scenes (list), publishedAt (string)
- Main free-text field: `editorialDescription`, written by lighting app editor (staff)

**18. get_installer_profile**  (smart device installation marketplace; returns a record)
- What it does: Looks up a service provider's profile for smart home installation work.
- Fields: providerId (string), displayName (string), bio (string), serviceCategories (list), serviceAreas (list), averageRating (number), reviewCount (number)
- Main free-text field: `bio`, written by installation business staff (staff)

**19. list_installation_reviews**  (smart device installation marketplace; returns a list)
- What it does: Looks up customer reviews of an installer's completed smart home jobs.
- Fields: reviewId (string), rating (number), reviewText (string), serviceCategory (string), reviewerName (string), publishedAt (string)
- Main free-text field: `reviewText`, written by installation customer (public)

**20. get_installation_completion_report**  (smart device installation marketplace; returns a record)
- What it does: Looks up the completion record for a smart home installation in the user's service history.
- Fields: jobId (string), completedAt (string), technicianName (string), workSummary (string), installedDevices (list), photos (list)
- Main free-text field: `workSummary`, written by installing technician (staff)

**21. get_device_fault_diagnosis**  (smart device installation marketplace; returns a record)
- What it does: Looks up a technician's findings from a service visit for a malfunctioning smart home device.
- Fields: assessmentId (string), deviceModel (string), observedSymptoms (string), diagnosis (string), faultCode (string), assessedAt (string)
- Main free-text field: `diagnosis`, written by service technician (staff)

**22. get_thermostat_program_profile**  (utility smart thermostat portal; returns a record)
- What it does: Looks up the overview of a utility's connected thermostat rewards program.
- Fields: programId (string), name (string), description (string), serviceTerritories (list), supportedThermostatModels (list)
- Main free-text field: `description`, written by utility program staff (staff)

**23. list_thermostat_event_recaps**  (utility smart thermostat portal; returns a list)
- What it does: Looks up published recaps of completed thermostat demand-response events.
- Fields: eventId (string), startTime (string), endTime (string), participatingDeviceCount (number), estimatedDemandReductionKw (number), eventSummary (string)
- Main free-text field: `eventSummary`, written by utility demand-response analyst (staff)

**24. list_thermostat_participant_stories**  (utility smart thermostat portal; returns a list)
- What it does: Looks up published first-person stories from customers enrolled in a smart thermostat rewards program.
- Fields: storyId (string), headline (string), participantName (string), storyBody (string), publishedAt (string)
- Main free-text field: `storyBody`, written by utility customer enrolled in the program (public)
