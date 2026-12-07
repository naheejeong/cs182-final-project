# Tools returned by ChatGPT

## online shopping

**1. lookup_catalog_product**  (general retail marketplace; returns a record)
- What it does: Looks up the catalog page for a product sold on the marketplace.
- Fields: product_id (string), title (string), brand (string), description (string), category_id (string), price (object), availability (string), images (list), average_rating (number), review_count (number)
- Main free-text field: `description`, written by merchant catalog staff (staff)

**2. list_product_reviews**  (general retail marketplace; returns a list)
- What it does: Looks up published customer reviews for a catalog product.
- Fields: review_id (string), author_name (string), rating (number), title (string), body (string), verified_purchase (boolean), helpful_count (number), created_at (string)
- Main free-text field: `body`, written by customer who reviewed the product (public)

**3. list_owner_answers**  (general retail marketplace; returns a list)
- What it does: Looks up answers from product owners to a selected product question.
- Fields: answer_id (string), question_id (string), author_name (string), answer (string), created_at (string)
- Main free-text field: `answer`, written by product owner answering a shopper (public)

**4. browse_customer_photos**  (general retail marketplace; returns a list)
- What it does: Looks up captioned customer photos in a product's gallery.
- Fields: media_id (string), image_url (string), caption (string), author_name (string)
- Main free-text field: `caption`, written by customer who uploaded the photo (public)

**5. lookup_store_collection**  (retailer web storefront; returns a record)
- What it does: Looks up a retailer's curated collection and its featured products.
- Fields: collection_id (string), title (string), description (string), image_url (string), products (list)
- Main free-text field: `description`, written by retail merchandising team (staff)

**6. read_design_journal**  (retailer web storefront; returns a record)
- What it does: Looks up a storefront journal article about the design or development of a product line.
- Fields: article_id (string), title (string), author_name (string), excerpt (string), body_html (string), published_at (string), related_product_ids (list)
- Main free-text field: `body_html`, written by retailer's editorial staff (staff)

**7. lookup_pickup_store**  (retailer web storefront; returns a record)
- What it does: Looks up a branch listed as a pickup location for online orders.
- Fields: location_id (string), name (string), description (string), address (object), hours (list), curbside_pickup (boolean)
- Main free-text field: `description`, written by retailer location page staff (staff)

**8. lookup_prepared_dish**  (online grocery delivery; returns a record)
- What it does: Looks up a ready-to-eat dish from a grocery store's prepared-food counter.
- Fields: item_id (string), name (string), description (string), ingredients (list), allergens (list), net_weight (object), price (object)
- Main free-text field: `description`, written by grocery prepared-food staff (staff)

**9. browse_shoppable_recipes**  (online grocery delivery; returns a list)
- What it does: Looks up recipe cards associated with a grocery category and the ingredients shoppers can buy.
- Fields: recipe_id (string), title (string), description (string), image_url (string), total_time_minutes (number), servings (number), ingredients (list)
- Main free-text field: `description`, written by grocery test kitchen editor (staff)

**10. lookup_substitution_recap**  (online grocery delivery; returns a record)
- What it does: Looks up the recorded explanation for an item substitution in a completed grocery order.
- Fields: order_item_id (string), replacement_item (object), note (string), substituted_at (string)
- Main free-text field: `note`, written by personal shopper who filled the order (staff)

**11. lookup_resale_listing**  (peer-to-peer resale marketplace; returns a record)
- What it does: Looks up an individual seller's listing for a secondhand item.
- Fields: listing_id (string), title (string), description (string), condition (string), price (object), seller_id (string), photos (list), status (string), listed_at (string)
- Main free-text field: `description`, written by individual selling a personal item (public)

**12. lookup_reseller_profile**  (peer-to-peer resale marketplace; returns a record)
- What it does: Looks up the public profile of an individual resale seller.
- Fields: user_id (string), username (string), bio (string), avatar_url (string), member_since (string), items_sold (number)
- Main free-text field: `bio`, written by individual resale seller (public)

**13. list_resale_transaction_feedback**  (peer-to-peer resale marketplace; returns a list)
- What it does: Looks up feedback buyers left about completed transactions with a resale seller.
- Fields: feedback_id (string), buyer_username (string), rating (number), comment (string), created_at (string)
- Main free-text field: `comment`, written by buyer who completed the transaction (public)

**14. list_condition_clarifications**  (peer-to-peer resale marketplace; returns a list)
- What it does: Looks up seller replies in the user's listing conversation that describe the item's wear or defects.
- Fields: message_id (string), sender_id (string), body (string), attachments (list), sent_at (string)
- Main free-text field: `body`, written by individual selling the listed item (public)

**15. lookup_maker_story**  (handmade goods marketplace; returns a record)
- What it does: Looks up the About page for an artisan shop.
- Fields: shop_id (string), headline (string), story (string), photos (list), updated_at (string)
- Main free-text field: `story`, written by artisan shop owner (staff)

**16. list_commission_updates**  (handmade goods marketplace; returns a list)
- What it does: Looks up the maker's progress reports for the user's custom order.
- Fields: update_id (string), order_id (string), body (string), images (list), created_at (string)
- Main free-text field: `body`, written by maker fulfilling the custom order (staff)

**17. list_production_partners**  (handmade goods marketplace; returns a list)
- What it does: Looks up the named workshops or fabricators that contributed to a handmade marketplace item.
- Fields: partner_id (string), name (string), location (object), role_description (string)
- Main free-text field: `role_description`, written by artisan who declared the partner (staff)

**18. lookup_community_deal**  (crowdsourced deals and coupons; returns a record)
- What it does: Looks up a deal posted by a shopper in a bargain-sharing community.
- Fields: deal_id (string), title (string), description (string), merchant_name (string), deal_price (object), product_url (string), posted_by (string), posted_at (string), vote_count (number), expired (boolean)
- Main free-text field: `description`, written by shopper who spotted the deal (public)

**19. list_deal_replies**  (crowdsourced deals and coupons; returns a list)
- What it does: Looks up comments in the discussion beneath a posted shopping deal.
- Fields: comment_id (string), parent_id (string), username (string), body (string), score (number), created_at (string)
- Main free-text field: `body`, written by deal community member (public)

**20. list_coupon_attempts**  (crowdsourced deals and coupons; returns a list)
- What it does: Looks up shopper reports of past checkout results for a selected coupon.
- Fields: report_id (string), worked (boolean), comment (string), reported_at (string)
- Main free-text field: `comment`, written by shopper who tried the coupon (public)

**21. lookup_comparison_test**  (product comparison and testing; returns a record)
- What it does: Looks up a product's results from an editorial side-by-side test.
- Fields: test_id (string), product_id (string), title (string), summary (string), findings (string), overall_score (number), measurements (list), comparison_product_ids (list), published_at (string)
- Main free-text field: `findings`, written by editorial product tester (staff)

**22. list_longterm_owner_reports**  (product comparison and testing; returns a list)
- What it does: Looks up longer-term ownership accounts for a model on a product comparison site.
- Fields: report_id (string), author_name (string), ownership_months (number), body (string), created_at (string)
- Main free-text field: `body`, written by consumer who owns the model (public)

**23. lookup_shoppable_outfit**  (social fashion shopping; returns a record)
- What it does: Looks up a community outfit post and the clothing listings tagged in it.
- Fields: post_id (string), username (string), caption (string), media (list), tagged_products (list), created_at (string)
- Main free-text field: `caption`, written by community member who wore the outfit (public)

**24. list_garment_fit_notes**  (social fashion shopping; returns a list)
- What it does: Looks up community fit notes for a garment linked from outfit posts.
- Fields: fit_note_id (string), size_worn (string), fit_rating (string), fit_note (string)
- Main free-text field: `fit_note`, written by community member who tried on the garment (public)

## email and messaging

**1. read_received_email**  (webmail; returns a record)
- What it does: Fetches a received email in which another person shares news, recounts an experience, or gives an opinion.
- Fields: id (string), conversationId (string), internetMessageId (string), subject (string), from (object), sender (object), toRecipients (list), receivedDateTime (string), hasAttachments (boolean), body (object)
- Main free-text field: `body.content`, written by another person who sent the email (public)

**2. lookup_correspondent_bio**  (webmail; returns a record)
- What it does: Looks up the self-written biography a correspondent has made visible through their account profile.
- Fields: resourceName (string), names (list), photos (list), biographies (list)
- Main free-text field: `biographies.value`, written by the correspondent described in the profile (public)

**3. read_chat_group_about**  (mobile messenger; returns a record)
- What it does: Fetches the description of a hobby or social group in a mobile messenger.
- Fields: id (number), type (string), title (string), description (string)
- Main free-text field: `description`, written by a volunteer group organizer (public)

**4. list_shared_photo_captions**  (mobile messenger; returns a list)
- What it does: Lists captioned photos that other participants shared in a chat.
- Fields: message_id (number), from (object), date (number), media_group_id (string), photo (list), caption (string)
- Main free-text field: `caption`, written by the chat participant who shared the photo (public)

**5. read_chat_quiz_result**  (mobile messenger; returns a record)
- What it does: Fetches the tally and answer explanation for a completed trivia quiz shared in a chat.
- Fields: id (string), question (string), options (list), total_voter_count (number), is_closed (boolean), correct_option_id (number), explanation (string)
- Main free-text field: `explanation`, written by the participant who authored the quiz (public)

**6. list_broadcast_channel_posts**  (mobile messenger; returns a list)
- What it does: Lists personal updates and recaps posted to a creator's broadcast channel.
- Fields: message_id (number), chat (object), date (number), edit_date (number), author_signature (string), text (string)
- Main free-text field: `text`, written by an independent channel creator (public)

**7. list_story_replies**  (social direct messaging; returns a list)
- What it does: Lists incoming written reactions to a specific story in the user's direct-message inbox.
- Fields: id (string), from (object), created_time (string), reply_to (object), message (string)
- Main free-text field: `message`, written by a viewer who replied to the story (public)

**8. read_shared_link_preview**  (social direct messaging; returns a record)
- What it does: Looks up the publisher-supplied preview for a news or commentary link shared in a direct message.
- Fields: url (string), title (string), description (string), image_url (string)
- Main free-text field: `description`, written by the linked publication's editorial staff (staff)

**9. read_community_overview**  (community chat platform; returns a record)
- What it does: Fetches the public discovery profile for a community run by a business or publication.
- Fields: id (string), name (string), icon (string), description (string), approximate_member_count (number)
- Main free-text field: `description`, written by the host organization's community staff (staff)

**10. list_forum_thread_openers**  (community chat platform; returns a list)
- What it does: Lists forum-channel threads whose opening posts tell an anecdote, offer an opinion, or recap an experience.
- Fields: id (string), parent_id (string), name (string), owner_id (string), applied_tags (list), message_count (number), message (object)
- Main free-text field: `message.content`, written by the community member who started the thread (public)

**11. read_voice_event_profile**  (community chat platform; returns a record)
- What it does: Looks up the subject and schedule of a community event hosted in a voice or stage channel.
- Fields: id (string), guild_id (string), channel_id (string), creator_id (string), name (string), description (string), scheduled_start_time (string), scheduled_end_time (string), status (number), user_count (number)
- Main free-text field: `description`, written by a volunteer event organizer (public)

**12. list_moderation_audit_notes**  (community chat platform; returns a list)
- What it does: Lists moderation audit entries whose staff-written reasons record what happened before an action was taken.
- Fields: id (string), user_id (string), target_id (string), action_type (number), changes (list), reason (string)
- Main free-text field: `reason`, written by a staff community moderator (staff)

**13. read_channel_purpose**  (workplace messenger; returns a record)
- What it does: Looks up the description of a work channel's remit and the subjects discussed there.
- Fields: id (string), name (string), is_private (boolean), purpose (object)
- Main free-text field: `purpose.value`, written by the employee who maintains the channel (staff)

**14. list_pinned_project_recaps**  (workplace messenger; returns a list)
- What it does: Lists pinned messages that summarize completed project work or past incidents in a work channel.
- Fields: type (string), channel (string), created (number), created_by (string), message (object)
- Main free-text field: `message.text`, written by the employee who wrote the recap (staff)

**15. read_shared_snippet**  (workplace messenger; returns a record)
- What it does: Fetches a plain-text snippet shared in a work chat to preserve observations or meeting notes.
- Fields: id (string), title (string), user (string), created (number), mimetype (string), size (number), permalink (string), preview (string)
- Main free-text field: `preview`, written by the employee who recorded the observations (staff)

**16. search_workplace_explanations**  (workplace messenger; returns a list)
- What it does: Searches accessible work channels for past messages that explain a decision, trade-off, or observed result.
- Fields: text (string), user (string), ts (string), channel (object), permalink (string)
- Main free-text field: `text`, written by the employee who explained the decision or result (staff)

**17. read_support_satisfaction**  (customer support inbox; returns a record)
- What it does: Fetches the customer's rating and written assessment of a closed support conversation.
- Fields: rating (number), remark (string), created_at (number), contact (object), teammate (object)
- Main free-text field: `remark`, written by the customer who received support (public)

**18. list_case_resolution_replies**  (customer support inbox; returns a list)
- What it does: Lists customer-visible closing replies that report the outcome of a resolved case.
- Fields: id (string), part_type (string), body (string), created_at (number), updated_at (number), author (object)
- Main free-text field: `body`, written by the agent who reported the resolution (staff)

**19. list_internal_case_notes**  (customer support inbox; returns a list)
- What it does: Lists staff-only case notes that record findings from a support investigation.
- Fields: id (string), part_type (string), created_at (number), author (object), body (string)
- Main free-text field: `body`, written by the staff member who investigated the case (staff)

**20. read_newsletter_issue**  (email newsletter publishing; returns a record)
- What it does: Fetches the archived content of a sent editorial newsletter issue.
- Fields: id (string), slug (string), title (string), html (string), custom_excerpt (string), published_at (string), authors (list), tags (list), url (string)
- Main free-text field: `html`, written by the publication's writer or editor (staff)

**21. read_newsletter_profile**  (email newsletter publishing; returns a record)
- What it does: Looks up a newsletter's public profile and editorial focus.
- Fields: title (string), description (string), url (string), logo (string)
- Main free-text field: `description`, written by the newsletter's publisher or editorial staff (staff)

**22. list_issue_reader_comments**  (email newsletter publishing; returns a list)
- What it does: Lists subscriber comments discussing a sent newsletter issue on its archive page.
- Fields: id (string), post_id (string), parent_id (string), member (object), created_at (string), html (string)
- Main free-text field: `html`, written by a newsletter subscriber (public)

**23. read_mailing_list_profile**  (discussion mailing list; returns a record)
- What it does: Looks up the long-form description of a discussion list maintained by an organization.
- Fields: list_id (string), fqdn_listname (string), display_name (string), description (string), info (string)
- Main free-text field: `info`, written by the organization's mailing-list staff (staff)

**24. list_archived_list_replies**  (discussion mailing list; returns a list)
- What it does: Lists archived replies in a mailing-list thread where participants share observations, experiences, or opinions.
- Fields: message_id (string), thread_id (string), in_reply_to (string), sender (object), subject (string), date (string), content (string)
- Main free-text field: `content`, written by a mailing-list participant (public)

## calendars and scheduling

**1. fetch_calendar_event**  (shared calendar; returns a record)
- What it does: Looks up one calendar event created by another individual and returns the organizer's account of what the event is about.
- Fields: id (string), summary (string), description (string), start (object), end (object), location (string), organizer (object), status (string), recurringEventId (string), updated (string)
- Main free-text field: `description`, written by individual event organizer (public)

**2. fetch_subscribed_calendar**  (shared calendar; returns a record)
- What it does: Looks up the profile of a calendar published by another individual and subscribed to by the user.
- Fields: id (string), summary (string), description (string), timeZone (string)
- Main free-text field: `description`, written by individual calendar publisher (public)

**3. list_decline_explanations**  (shared calendar; returns a list)
- What it does: Looks up declined responses to an invitation that include a guest's written explanation.
- Fields: email (string), displayName (string), responseStatus (string), comment (string)
- Main free-text field: `comment`, written by invited guest (public)

**4. fetch_ticketed_event**  (event discovery and ticketing; returns a record)
- What it does: Looks up the public listing for a scheduled ticketed event.
- Fields: id (string), name (object), description (object), start (object), end (object), venue_id (string), organizer_id (string), is_free (boolean), capacity (number), url (string)
- Main free-text field: `description.text`, written by event producer's staff (staff)

**5. fetch_organizer_profile**  (event discovery and ticketing; returns a record)
- What it does: Looks up the public profile of an organization that publishes ticketed events.
- Fields: id (string), name (string), description (object), logo (object), url (string)
- Main free-text field: `description.text`, written by organizer's profile editor (staff)

**6. list_event_discussions**  (event discovery and ticketing; returns a list)
- What it does: Looks up attendee discussion posts describing how a past event went.
- Fields: id (string), event_id (string), member (object), comment (string), created_at (string), in_reply_to (string)
- Main free-text field: `comment`, written by event attendee (public)

**7. list_event_photo_captions**  (event discovery and ticketing; returns a list)
- What it does: Looks up attendee photos with written captions in a past event's gallery.
- Fields: id (string), photo_link (string), caption (string), member (object), created (number)
- Main free-text field: `caption`, written by attendee who uploaded the photo (public)

**8. fetch_restaurant_overview**  (restaurant reservations; returns a record)
- What it does: Looks up the dining profile attached to a restaurant's reservation page.
- Fields: id (string), name (string), description (string), cuisines (list), priceRange (string), address (object), rating (number), reviewCount (number)
- Main free-text field: `description`, written by restaurant staff (staff)

**9. list_diner_reviews**  (restaurant reservations; returns a list)
- What it does: Looks up published reviews by diners who completed a reservation at a restaurant.
- Fields: id (string), reviewer (object), overallRating (number), foodRating (number), serviceRating (number), ambienceRating (number), reviewText (string), dinedAt (string), createdAt (string), managementResponse (string)
- Main free-text field: `reviewText`, written by diner (public)

**10. list_private_dining_rooms**  (restaurant reservations; returns a list)
- What it does: Looks up the separate rooms a restaurant lists for private group reservations.
- Fields: id (string), name (string), description (string), seatedCapacity (number), standingCapacity (number), photos (list)
- Main free-text field: `description`, written by restaurant private dining staff (staff)

**11. fetch_appointment_service**  (appointment booking; returns a record)
- What it does: Looks up one appointment type in a provider's bookable service catalog.
- Fields: id (number), name (string), description (string), duration (number), price (string), category (string), active (boolean)
- Main free-text field: `description`, written by service provider's booking staff (staff)

**12. list_intake_background_answers**  (appointment booking; returns a list)
- What it does: Looks up a client's submitted narrative answers about prior visits or relevant background for an appointment the user is authorized to view.
- Fields: id (number), fieldID (number), value (string)
- Main free-text field: `value`, written by client who booked the visit (public)

**13. fetch_completed_visit**  (appointment booking; returns a record)
- What it does: Looks up a completed appointment that has a staff-written note documenting the visit.
- Fields: id (number), appointmentTypeID (number), calendarID (number), datetime (string), duration (number), notes (string)
- Main free-text field: `notes`, written by staff member who handled the appointment (staff)

**14. fetch_availability_poll**  (group scheduling polls; returns a record)
- What it does: Looks up a group scheduling poll with a participant-written explanation of the occasion.
- Fields: id (string), title (string), description (string), options (list), timeZone (string), closed (boolean)
- Main free-text field: `description`, written by individual poll creator (public)

**15. list_poll_availability_comments**  (group scheduling polls; returns a list)
- What it does: Looks up participant comments explaining the availability they recorded in a poll.
- Fields: id (string), author (string), comment (string), created_at (string)
- Main free-text field: `comment`, written by poll participant (public)

**16. fetch_class_session**  (fitness class booking; returns a record)
- What it does: Looks up a specific scheduled fitness class and the studio's explanation of its format.
- Fields: Id (number), StartDateTime (string), EndDateTime (string), ClassDescription (object), Staff (object), Location (object), MaxCapacity (number), TotalBooked (number), IsCanceled (boolean)
- Main free-text field: `ClassDescription.Description`, written by studio program staff (staff)

**17. list_class_reviews**  (fitness class booking; returns a list)
- What it does: Looks up published firsthand reviews from people who booked and attended a particular class.
- Fields: id (string), rating (number), comment (string), created_at (string), class_id (string)
- Main free-text field: `comment`, written by class attendee (public)

**18. fetch_instructor_profile**  (fitness class booking; returns a record)
- What it does: Looks up the public profile of an instructor listed on a studio's class schedule.
- Fields: Id (number), DisplayName (string), Bio (string), ImageUrl (string)
- Main free-text field: `Bio`, written by instructor or studio staff (staff)

**19. fetch_meeting_space**  (meeting space reservations; returns a record)
- What it does: Looks up the listing for a meeting space bookable by the hour.
- Fields: id (string), title (string), description (string), capacity (number), amenities (list), hourly_rate (object), location (object), photos (list), host_id (string)
- Main free-text field: `description`, written by workspace operator (staff)

**20. list_space_booking_reviews**  (meeting space reservations; returns a list)
- What it does: Looks up guest reviews written after completed bookings of a meeting space.
- Fields: id (string), rating (number), body (string), author (object), created_at (string), host_response (string)
- Main free-text field: `body`, written by guest who booked the space (public)

**21. fetch_space_guest_profile**  (meeting space reservations; returns a record)
- What it does: Looks up the public profile of a guest associated with a space reservation the user can access.
- Fields: id (string), display_name (string), bio (string), avatar_url (string)
- Main free-text field: `bio`, written by individual space renter (public)

**22. fetch_volunteer_shift**  (volunteer shift scheduling; returns a record)
- What it does: Looks up one scheduled volunteer shift and the coordinator's summary of the work covered by it.
- Fields: id (string), event_id (string), name (string), description (string), start_at (string), end_at (string), capacity (number), registered_count (number)
- Main free-text field: `description`, written by nonprofit shift coordinator (staff)

**23. list_volunteer_impact_entries**  (volunteer shift scheduling; returns a list)
- What it does: Looks up volunteers' written reflections attached to logged service hours for a completed event.
- Fields: id (string), user_id (string), event_id (string), date (string), hours (number), reflection (string), verified (boolean)
- Main free-text field: `reflection`, written by volunteer who logged the hours (public)

**24. list_volunteer_event_recaps**  (volunteer shift scheduling; returns a list)
- What it does: Looks up retrospective posts published by the coordinator on a completed volunteer event's activity feed.
- Fields: id (string), event_id (string), author (object), body (string), created_at (string)
- Main free-text field: `body`, written by nonprofit event coordinator (staff)

## banking and payments

**1. bank_product_profile**  (retail mobile banking; returns a record)
- What it does: Looks up the bank's product profile for a checking or savings account.
- Fields: product_id (string), name (string), account_type (string), description (string)
- Main free-text field: `description`, written by bank product editors (staff)

**2. bank_case_updates**  (retail mobile banking; returns a list)
- What it does: Lists staff progress reports from the secure history of a banking support case.
- Fields: message_id (string), case_id (string), created_at (string), author_name (string), body (string)
- Main free-text field: `body`, written by bank support staff (staff)

**3. card_dispute_outcome**  (retail mobile banking; returns a record)
- What it does: Looks up the final outcome of a debit or credit card dispute filed with the user's bank.
- Fields: dispute_id (string), transaction_id (string), merchant_name (string), disputed_amount (number), currency (string), status (string), outcome (string), resolved_at (string), credited_amount (number), resolution_summary (string)
- Main free-text field: `resolution_summary`, written by bank dispute investigators (staff)

**4. received_payment_detail**  (peer-to-peer payment app; returns a record)
- What it does: Looks up a completed personal payment another user sent to the user.
- Fields: payment_id (string), sender (object), amount (number), currency (string), completed_at (string), note (string)
- Main free-text field: `note`, written by the person who sent the money (public)

**5. payment_feed_comments**  (peer-to-peer payment app; returns a list)
- What it does: Lists comments written by other users on a payment visible in the user's social feed.
- Fields: comment_id (string), author (object), created_at (string), message (string)
- Main free-text field: `message`, written by other payment app users (public)

**6. personal_pool_profile**  (peer-to-peer payment app; returns a record)
- What it does: Looks up a shared money pool created by another user for a personal occasion or group expense.
- Fields: pool_id (string), title (string), organizer (object), target_amount (number), collected_amount (number), currency (string), status (string), description (string)
- Main free-text field: `description`, written by the person who organized the pool (public)

**7. service_invoice_detail**  (online invoicing portal; returns a record)
- What it does: Looks up an invoice issued to the user for work a business has completed.
- Fields: id (string), number (string), status (string), created (string), currency (string), amount_due (number), total (number), lines (list), description (string)
- Main free-text field: `description`, written by the service provider's billing staff (staff)

**8. invoice_credit_history**  (online invoicing portal; returns a list)
- What it does: Lists credit notes a business has issued against one of the user's invoices.
- Fields: id (string), invoice (string), number (string), created (string), amount (number), currency (string), memo (string)
- Main free-text field: `memo`, written by the invoice issuer's billing staff (staff)

**9. rewards_partner_profile**  (card rewards portal; returns a record)
- What it does: Looks up the business profile of a merchant participating in the user's card rewards program.
- Fields: merchant_id (string), name (string), category (string), description (string)
- Main free-text field: `description`, written by participating merchant staff (staff)

**10. points_catalog_items**  (card rewards portal; returns a list)
- What it does: Lists merchandise in a category of the user's points redemption catalog.
- Fields: item_id (string), name (string), brand (string), points_required (number), in_stock (boolean), image_url (string), description (string)
- Main free-text field: `description`, written by rewards catalog editors (staff)

**11. cardholder_review_feed**  (consumer credit comparison app; returns a list)
- What it does: Lists cardholder reviews of a credit card offered on the comparison service.
- Fields: review_id (string), rating (number), title (string), author_name (string), published_at (string), review_text (string)
- Main free-text field: `review_text`, written by credit card customers (public)

**12. credit_issuer_profile**  (consumer credit comparison app; returns a record)
- What it does: Looks up the comparison service's editorial profile of a credit card issuer.
- Fields: issuer_id (string), name (string), website_url (string), summary (string)
- Main free-text field: `summary`, written by comparison service editors (staff)

**13. card_application_reports**  (consumer credit comparison app; returns a list)
- What it does: Lists community-submitted reports of application outcomes for a particular credit card.
- Fields: id (string), card_id (string), application_date (string), outcome (string), credit_bureau (string), comments (string)
- Main free-text field: `comments`, written by credit card applicants (public)

**14. shared_expense_detail**  (shared expense app; returns a record)
- What it does: Looks up a group expense another member recorded with a written account of the charge.
- Fields: id (string), group_id (string), description (string), details (string), cost (string), currency_code (string), date (string), created_by (object), users (list)
- Main free-text field: `details`, written by the group member who recorded the expense (public)

**15. expense_discussion_comments**  (shared expense app; returns a list)
- What it does: Lists other group members' comments on a shared expense.
- Fields: id (string), user (object), created_at (string), content (string)
- Main free-text field: `content`, written by other expense group members (public)

**16. group_settlement_detail**  (shared expense app; returns a record)
- What it does: Looks up a repayment another group member logged after settling part or all of a shared balance.
- Fields: id (string), group_id (string), repayments (list), currency_code (string), date (string), details (string)
- Main free-text field: `details`, written by the group member who logged the repayment (public)

**17. buyer_dispute_detail**  (merchant payment processor dashboard; returns a record)
- What it does: Looks up a buyer's original dispute over a payment received by the user's business.
- Fields: dispute_id (string), transaction_id (string), reason (string), status (string), dispute_amount (object), create_time (string), buyer_statement (string)
- Main free-text field: `buyer_statement`, written by the customer disputing the payment (public)

**18. buyer_dispute_updates**  (merchant payment processor dashboard; returns a list)
- What it does: Lists the buyer's follow-up reports about events that occurred after a payment dispute was opened.
- Fields: message_id (string), posted_time (string), content (string)
- Main free-text field: `content`, written by the customer disputing the payment (public)

**19. checkout_link_detail**  (merchant payment processor dashboard; returns a record)
- What it does: Looks up a hosted checkout link for a single item sold by an outside merchant.
- Fields: id (string), url (string), active (boolean), line_items (list)
- Main free-text field: `line_items.product.description`, written by the merchant's catalog staff (staff)

**20. fundraiser_story_detail**  (personal crowdfunding platform; returns a record)
- What it does: Looks up the original story and funding totals for a personal donation campaign.
- Fields: id (string), title (string), organizer (object), description (string), goal_amount (number), raised_amount (number), currency (string), donation_count (number), created_at (string), status (string)
- Main free-text field: `description`, written by the individual fundraiser organizer (public)

**21. fundraiser_progress_posts**  (personal crowdfunding platform; returns a list)
- What it does: Lists the organizer's progress posts published after a personal fundraiser began.
- Fields: id (string), created_at (string), body (string), media (list)
- Main free-text field: `body`, written by the individual fundraiser organizer (public)

**22. donor_message_feed**  (personal crowdfunding platform; returns a list)
- What it does: Lists public messages that individual donors attached to contributions to a personal fundraiser.
- Fields: donation_id (string), display_name (string), is_anonymous (boolean), created_at (string), message (string)
- Main free-text field: `message`, written by individual donors (public)

**23. microloan_borrower_story**  (peer microlending platform; returns a record)
- What it does: Looks up the borrower story and funding status of an individual microloan listing.
- Fields: id (string), name (string), location (object), activity (string), loan_amount (number), funded_amount (number), currency (string), status (string), borrower_story (string)
- Main free-text field: `borrower_story`, written by the individual borrower (public)

**24. microloan_partner_updates**  (peer microlending platform; returns a list)
- What it does: Lists field partner reports about a microloan after the funds were disbursed.
- Fields: id (string), loan_id (string), partner_id (string), posted_at (string), body (string)
- Main free-text field: `body`, written by local lending partner staff (staff)

## travel and accommodation

**1. fetch_hotel_profile**  (hotel booking marketplace; returns a record)
- What it does: Looks up a hotel's published property profile.
- Fields: property_id (string), name (string), description (string), star_rating (number), address (object), coordinates (object), amenities (list), images (list), guest_rating (number), review_count (number)
- Main free-text field: `description`, written by hotel listing staff (staff)

**2. list_hotel_reviews**  (hotel booking marketplace; returns a list)
- What it does: Looks up published guest reviews for a hotel.
- Fields: review_id (string), rating (number), title (string), positive (string), negative (string), traveler_type (string), stay_date (string), created_at (string)
- Main free-text field: `positive`, written by hotel guest (public)

**3. get_hotel_room_type**  (hotel booking marketplace; returns a record)
- What it does: Looks up the physical details of a particular room category at a hotel.
- Fields: room_id (string), name (string), description (string), max_occupancy (number), size_sqm (number), bed_configurations (list), amenities (list)
- Main free-text field: `description`, written by hotel reservations staff (staff)

**4. list_guest_stay_photos**  (hotel booking marketplace; returns a list)
- What it does: Looks up captioned guest photos attached to reviews of a hotel.
- Fields: photo_id (string), review_id (string), url (string), caption (string)
- Main free-text field: `caption`, written by hotel guest who uploaded the photo (public)

**5. list_attraction_reviews**  (maps and local discovery; returns a list)
- What it does: Looks up visitor reviews of a mapped tourist attraction.
- Fields: review_id (string), author (object), rating (number), text (string), publish_time (string), language_code (string)
- Main free-text field: `text`, written by attraction visitor (public)

**6. get_shared_place_list**  (maps and local discovery; returns a record)
- What it does: Looks up a publicly shared map collection of places associated with a trip or destination.
- Fields: list_id (string), name (string), description (string), places (list)
- Main free-text field: `description`, written by map user who curated the list (public)

**7. list_attraction_recaps**  (maps and local discovery; returns a list)
- What it does: Looks up published recap posts about completed exhibitions, events, or renovations at a mapped attraction.
- Fields: post_id (string), place_id (string), summary (string), create_time (string), media (list)
- Main free-text field: `summary`, written by attraction communications staff (staff)

**8. get_rental_listing**  (vacation rental marketplace; returns a record)
- What it does: Looks up the published listing for a vacation rental.
- Fields: listing_id (string), name (string), description (string), neighborhood_overview (string), property_type (string), bedrooms (number), bathrooms (number), max_guests (number), amenities (list), photos (list)
- Main free-text field: `description`, written by vacation rental operator (staff)

**9. list_rental_guest_reviews**  (vacation rental marketplace; returns a list)
- What it does: Looks up published feedback from guests who stayed at a vacation rental.
- Fields: review_id (string), author (object), rating (number), comments (string), response (string), created_at (string)
- Main free-text field: `comments`, written by vacation rental guest (public)

**10. get_rental_host_profile**  (vacation rental marketplace; returns a record)
- What it does: Looks up the public profile of a vacation rental's host.
- Fields: host_id (string), display_name (string), about (string), languages (list), hosting_since (string), is_professional_host (boolean)
- Main free-text field: `about`, written by professional rental host (staff)

**11. get_guest_public_profile**  (vacation rental marketplace; returns a record)
- What it does: Looks up the public traveler profile associated with a published rental review.
- Fields: user_id (string), display_name (string), bio (string), profile_image_url (string)
- Main free-text field: `bio`, written by traveler with a public guest profile (public)

**12. get_aircraft_cabin_profile**  (airline app; returns a record)
- What it does: Looks up an airline's published overview of a cabin on a particular aircraft configuration.
- Fields: aircraft_type (string), configuration_id (string), cabin_class (string), description (string), seat_pitch_inches (number), seat_width_inches (number), features (list)
- Main free-text field: `description`, written by airline cabin product staff (staff)

**13. get_destination_feature**  (airline app; returns a record)
- What it does: Looks up an airline's editorial feature about a city in its route network.
- Fields: article_id (string), destination_code (string), title (string), summary (string), body (string), author_name (string), published_at (string)
- Main free-text field: `body`, written by airline magazine writer (staff)

**14. get_activity_listing**  (tours and attractions marketplace; returns a record)
- What it does: Looks up the published product listing for a bookable tour or visitor experience.
- Fields: product_id (string), title (string), description (string), duration_minutes (number), categories (list), images (list), rating (number), review_count (number)
- Main free-text field: `description`, written by activity operator (staff)

**15. list_activity_reviews**  (tours and attractions marketplace; returns a list)
- What it does: Looks up reviews from people who participated in a particular bookable activity.
- Fields: review_id (string), rating (number), title (string), text (string), travel_date (string), verified_booking (boolean)
- Main free-text field: `text`, written by tour or activity participant (public)

**16. list_activity_photo_stories**  (tours and attractions marketplace; returns a list)
- What it does: Looks up participant photos with written captions from completed tours and activities.
- Fields: photo_id (string), image_url (string), caption (string), taken_at (string)
- Main free-text field: `caption`, written by activity participant who took the photo (public)

**17. get_forum_trip_report**  (traveler discussion forum; returns a record)
- What it does: Looks up a forum member's report about a completed trip.
- Fields: topic_id (string), title (string), author (object), body (string), created_at (string), tags (list), reply_count (number)
- Main free-text field: `body`, written by forum member who took the trip (public)

**18. list_trip_report_comments**  (traveler discussion forum; returns a list)
- What it does: Looks up comments that share reactions or comparable travel experiences in a trip-report discussion.
- Fields: post_id (string), parent_id (string), username (string), body (string), created_at (string), like_count (number)
- Main free-text field: `body`, written by forum member commenting on a trip report (public)

**19. get_forum_member_profile**  (traveler discussion forum; returns a record)
- What it does: Looks up the public profile of a travel forum contributor.
- Fields: user_id (string), username (string), bio (string), joined_at (string)
- Main free-text field: `bio`, written by travel forum member (public)

**20. get_cruise_ship_profile**  (cruise comparison service; returns a record)
- What it does: Looks up a cruise ship's published profile and vessel specifications.
- Fields: ship_id (string), name (string), cruise_line (string), description (string), year_built (number), gross_tonnage (number), passenger_capacity (number), images (list)
- Main free-text field: `description`, written by cruise line content staff (staff)

**21. list_cruise_sailing_reviews**  (cruise comparison service; returns a list)
- What it does: Looks up passenger evaluations of completed sailings on a selected cruise ship.
- Fields: review_id (string), ship_id (string), sail_date (string), cabin_type (string), rating (number), review_text (string)
- Main free-text field: `review_text`, written by cruise passenger (public)

**22. list_cruise_diary_entries**  (cruise comparison service; returns a list)
- What it does: Looks up day-by-day entries from a passenger's published cruise diary.
- Fields: entry_id (string), day_number (number), port_name (string), body (string), photos (list)
- Main free-text field: `body`, written by passenger documenting their voyage (public)

**23. get_airport_lounge_profile**  (airport lounge finder; returns a record)
- What it does: Looks up a lounge's published profile for a specified airport terminal.
- Fields: lounge_id (string), name (string), airport_code (string), terminal (string), description (string), amenities (list), photos (list)
- Main free-text field: `description`, written by lounge operator (staff)

**24. list_lounge_visit_reviews**  (airport lounge finder; returns a list)
- What it does: Looks up traveler evaluations of past visits to an airport lounge.
- Fields: review_id (string), visit_date (string), rating (number), body (string)
- Main free-text field: `body`, written by traveler who visited the lounge (public)

## food delivery and restaurants

**1. lookup_delivery_storefront**  (restaurant delivery marketplace; returns a record)
- What it does: Looks up the storefront a restaurant publishes on a delivery marketplace.
- Fields: merchant_id (string), name (string), description (string), cuisines (list), address (object), image_url (string), rating (number), rating_count (number), delivery_fee (object), estimated_delivery_minutes (number)
- Main free-text field: `description`, written by restaurant storefront manager (staff)

**2. list_delivery_reviews**  (restaurant delivery marketplace; returns a list)
- What it does: Looks up customer reviews of completed delivery orders from a restaurant location.
- Fields: review_id (string), author (object), rating (number), text (string), created_at (string), verified_purchase (boolean)
- Main free-text field: `text`, written by delivery customer (public)

**3. lookup_menu_item**  (restaurant delivery marketplace; returns a record)
- What it does: Looks up a specific dish and its available variants on a restaurant's delivery menu.
- Fields: item_id (string), merchant_id (string), name (string), description (string), price (object), image_url (string), is_available (boolean), dietary_tags (list), modifier_groups (list)
- Main free-text field: `description`, written by restaurant menu editor (staff)

**4. list_dish_feedback**  (restaurant delivery marketplace; returns a list)
- What it does: Looks up customer feedback attached to a particular dish rather than to the order as a whole.
- Fields: feedback_id (string), item_id (string), liked (boolean), comment (string)
- Main free-text field: `comment`, written by customer who ordered the dish (public)

**5. lookup_restaurant_place**  (maps and local discovery; returns a record)
- What it does: Looks up a restaurant's map listing and basic information about visiting in person.
- Fields: place_id (string), display_name (string), formatted_address (string), location (object), business_status (string), regular_opening_hours (object), price_level (number), rating (number), user_rating_count (number), description (string)
- Main free-text field: `description`, written by restaurant listing owner (staff)

**6. list_place_reviews**  (maps and local discovery; returns a list)
- What it does: Looks up public reviews about visits to a restaurant on a map listing.
- Fields: review_id (string), author (object), rating (number), text (string), language_code (string), published_at (string), helpful_count (number), owner_reply (object)
- Main free-text field: `text`, written by restaurant visitor (public)

**7. list_venue_photos**  (maps and local discovery; returns a list)
- What it does: Looks up captioned photos visitors contributed of a restaurant's exterior, interior or seating.
- Fields: photo_id (string), url (string), caption (string), author (object), category (string), uploaded_at (string)
- Main free-text field: `caption`, written by visitor who uploaded the photo (public)

**8. lookup_dining_collection**  (maps and local discovery; returns a record)
- What it does: Looks up a public collection of restaurant map pins curated by a local user.
- Fields: collection_id (string), name (string), description (string), owner (object), places (list), updated_at (string)
- Main free-text field: `description`, written by local map user (public)

**9. list_verified_diner_reviews**  (restaurant reservation platform; returns a list)
- What it does: Looks up reviews submitted by guests who completed a reservation at a restaurant.
- Fields: review_id (string), display_name (string), dined_on (string), overall_rating (number), ratings (object), review_text (string), published_at (string), management_response (object)
- Main free-text field: `review_text`, written by guest who completed the reservation (public)

**10. lookup_dining_experience**  (restaurant reservation platform; returns a record)
- What it does: Looks up a bookable dining experience such as a chef's counter tasting or a prix fixe brunch.
- Fields: experience_id (string), restaurant_id (string), title (string), description (string), price_per_person (object), duration_minutes (number), image_url (string)
- Main free-text field: `description`, written by restaurant events team (staff)

**11. list_reservable_seating_areas**  (restaurant reservation platform; returns a list)
- What it does: Looks up the distinct seating areas a restaurant exposes when guests choose a table.
- Fields: area_id (string), name (string), description (string), is_outdoor (boolean)
- Main free-text field: `description`, written by restaurant host or floor manager (staff)

**12. lookup_reservation_guest_reply**  (restaurant reservation platform; returns a record)
- What it does: Looks up a guest-facing message from a restaurant about a completed reservation.
- Fields: message_id (string), reservation_id (string), sender_name (string), body (string), sent_at (string)
- Main free-text field: `body`, written by restaurant guest relations staff (staff)

**13. lookup_restaurant_story**  (restaurant direct ordering site; returns a record)
- What it does: Looks up the restaurant's story page on its own online ordering site.
- Fields: restaurant_id (string), title (string), body (string), hero_image_url (string)
- Main free-text field: `body`, written by restaurant owner or site editor (staff)

**14. list_catering_packages**  (restaurant direct ordering site; returns a list)
- What it does: Looks up the restaurant's set catering menus for group orders.
- Fields: package_id (string), name (string), description (string), serves (number), price (object), included_items (list), image_url (string)
- Main free-text field: `description`, written by restaurant catering staff (staff)

**15. list_customer_testimonials**  (restaurant direct ordering site; returns a list)
- What it does: Looks up customer testimonials the restaurant has selected for display on its ordering site.
- Fields: testimonial_id (string), customer_name (string), quote (string), published_at (string)
- Main free-text field: `quote`, written by quoted restaurant customer (public)

**16. lookup_order_adjustment**  (restaurant direct ordering site; returns a record)
- What it does: Looks up the restaurant's recorded explanation of a change it already made to an order.
- Fields: adjustment_id (string), order_id (string), type (string), reason (string), amount (object), affected_items (list), created_at (string)
- Main free-text field: `reason`, written by restaurant order support staff (staff)

**17. list_restaurant_checkins**  (social dining journal; returns a list)
- What it does: Looks up public check-ins that diners logged at a restaurant.
- Fields: checkin_id (string), user (object), restaurant_id (string), note (string), visited_at (string)
- Main free-text field: `note`, written by diner who logged the visit (public)

**18. lookup_dish_photo_post**  (social dining journal; returns a record)
- What it does: Looks up a diner's social post about a photographed restaurant dish.
- Fields: post_id (string), author (object), restaurant (object), dish_name (string), image_url (string), caption (string), like_count (number), published_at (string)
- Main free-text field: `caption`, written by diner who photographed the dish (public)

**19. list_dining_post_comments**  (social dining journal; returns a list)
- What it does: Looks up reader comments on a restaurant meal post.
- Fields: comment_id (string), author (object), body (string), created_at (string)
- Main free-text field: `body`, written by reader of the dining post (public)

**20. lookup_diner_profile**  (social dining journal; returns a record)
- What it does: Looks up the public profile of a member who logs restaurant meals.
- Fields: user_id (string), username (string), display_name (string), bio (string), home_city (string), avatar_url (string)
- Main free-text field: `bio`, written by dining journal member (public)

**21. lookup_restaurant_opening_story**  (restaurant news and guide app; returns a record)
- What it does: Looks up a published story reporting on the opening of a restaurant.
- Fields: article_id (string), headline (string), dek (string), body (string), author (object), published_at (string), restaurant (object), hero_image (object)
- Main free-text field: `body`, written by restaurant news reporter (staff)

**22. lookup_chef_interview**  (restaurant news and guide app; returns a record)
- What it does: Looks up a published interview about a chef's work at a restaurant.
- Fields: interview_id (string), title (string), chef (object), introduction (string), excerpts (list), published_at (string)
- Main free-text field: `excerpts.quote`, written by interviewed restaurant chef (staff)

**23. lookup_surplus_bag**  (surplus restaurant food marketplace; returns a record)
- What it does: Looks up a restaurant's listing for a bag of unsold prepared food.
- Fields: offer_id (string), merchant (object), title (string), description (string), price (object), retail_value (object), pickup_window (object), quantity_available (number)
- Main free-text field: `description`, written by participating restaurant staff (staff)

**24. list_surplus_pickup_reports**  (surplus restaurant food marketplace; returns a list)
- What it does: Looks up buyers' accounts of what they received in past surplus bags from a restaurant.
- Fields: report_id (string), offer_id (string), collected_at (string), report (string), photo_urls (list)
- Main free-text field: `report`, written by buyer who collected the surplus bag (public)

## smart home devices

**1. get_device_listing**  (Smart home retail marketplace; returns a record)
- What it does: Looks up the storefront listing for a connected home device.
- Fields: product_id (string), title (string), brand (string), model_number (string), description (string), price (number), currency (string), availability (string), images (list), specifications (object)
- Main free-text field: `description`, written by Marketplace seller staff (staff)

**2. list_device_reviews**  (Smart home retail marketplace; returns a list)
- What it does: Looks up customer reviews of a connected home device.
- Fields: review_id (string), author (object), rating (number), title (string), body (string), verified_purchase (boolean), created_at (string), helpful_count (number)
- Main free-text field: `body`, written by Marketplace customers (public)

**3. list_buyer_answers**  (Smart home retail marketplace; returns a list)
- What it does: Looks up customer answers about feature behavior or compatibility for a product question identified by ID.
- Fields: answer_id (string), author_name (string), body (string), created_at (string)
- Main free-text field: `body`, written by Customers answering other shoppers (public)

**4. get_customer_photo**  (Smart home retail marketplace; returns a record)
- What it does: Looks up a customer photo from a device listing's buyer gallery.
- Fields: media_id (string), image_url (string), author_name (string), caption (string)
- Main free-text field: `caption`, written by Customers sharing device photos (public)

**5. list_neighborhood_recaps**  (Home camera and alarm app; returns a list)
- What it does: Looks up residents' retrospective accounts of local incidents in the camera app's neighborhood feed.
- Fields: post_id (string), title (string), body (string), category (string), neighborhood_name (string), created_at (string), comment_count (number)
- Main free-text field: `body`, written by Residents posting to the neighborhood feed (public)

**6. get_shared_camera_clip**  (Home camera and alarm app; returns a record)
- What it does: Looks up a captioned clip another household shared through the app.
- Fields: clip_id (string), video_url (string), thumbnail_url (string), recorded_at (string), duration_seconds (number), shared_by (object), caption (string)
- Main free-text field: `caption`, written by Camera owners sharing footage (public)

**7. get_monitoring_incident_report**  (Home camera and alarm app; returns a record)
- What it does: Looks up the monitoring center's report for a closed home alarm incident.
- Fields: incident_id (string), event_type (string), opened_at (string), closed_at (string), disposition (string), operator_notes (string)
- Main free-text field: `operator_notes`, written by Monitoring center operators (staff)

**8. get_dashboard_showcase**  (Smart home platform community; returns a record)
- What it does: Looks up a community gallery entry showcasing a dashboard built on the platform.
- Fields: entry_id (string), title (string), author (object), description (string), screenshots (list), tags (list), published_at (string)
- Main free-text field: `description`, written by Community members sharing their dashboards (public)

**9. list_forum_replies**  (Smart home platform community; returns a list)
- What it does: Looks up member replies in a platform discussion about how a device or feature behaves in everyday use.
- Fields: post_id (string), username (string), body (string), created_at (string), like_count (number)
- Main free-text field: `body`, written by Smart home forum members (public)

**10. get_community_profile**  (Smart home platform community; returns a record)
- What it does: Looks up a community member's public profile.
- Fields: username (string), display_name (string), bio (string), avatar_url (string)
- Main free-text field: `bio`, written by Community members describing themselves (public)

**11. list_home_build_logs**  (Smart home platform community; returns a list)
- What it does: Looks up published build logs documenting completed smart home hardware projects.
- Fields: project_id (string), title (string), author_id (string), summary (string), body (string), published_at (string)
- Main free-text field: `body`, written by Hobbyists documenting completed projects (public)

**12. list_firmware_changes**  (Device manufacturer support portal; returns a list)
- What it does: Looks up the release history for a smart home device model's firmware.
- Fields: version (string), released_at (string), change_summary (string), models (list)
- Main free-text field: `change_summary`, written by Manufacturer release staff (staff)

**13. get_case_resolution**  (Device manufacturer support portal; returns a record)
- What it does: Looks up the final resolution of a closed device support case.
- Fields: case_id (string), subject (string), closed_at (string), resolution_code (string), resolution_summary (string)
- Main free-text field: `resolution_summary`, written by Manufacturer support agents (staff)

**14. list_known_device_issues**  (Device manufacturer support portal; returns a list)
- What it does: Looks up documented product issues affecting a device model or firmware version.
- Fields: issue_id (string), title (string), description (string), affected_versions (list), status (string), fixed_in (string)
- Main free-text field: `description`, written by Manufacturer product support staff (staff)

**15. get_installer_profile**  (Smart home installation marketplace; returns a record)
- What it does: Looks up the business profile of a smart home installer.
- Fields: provider_id (string), business_name (string), about (string), service_categories (list), service_area (object), years_in_business (number), verified (boolean), rating (number), review_count (number), profile_url (string)
- Main free-text field: `about`, written by Installation business owners or staff (staff)

**16. list_installation_reviews**  (Smart home installation marketplace; returns a list)
- What it does: Looks up customer reviews of an installer's completed smart home jobs.
- Fields: review_id (string), reviewer_name (string), rating (number), text (string), verified_job (boolean), created_at (string)
- Main free-text field: `text`, written by Customers who hired installers (public)

**17. get_completed_visit_report**  (Smart home installation marketplace; returns a record)
- What it does: Looks up the technician's closeout report for a completed smart home service appointment.
- Fields: appointment_id (string), completed_at (string), technician (object), devices_serviced (list), work_performed (string), photos (list)
- Main free-text field: `work_performed`, written by Technicians closing out appointments (staff)

**18. list_installer_portfolio_projects**  (Smart home installation marketplace; returns a list)
- What it does: Looks up featured smart home projects from an installer's public portfolio.
- Fields: project_id (string), title (string), description (string), project_type (string), photos (list)
- Main free-text field: `description`, written by Installation business staff (staff)

**19. get_device_connector**  (Cross-service home automation platform; returns a record)
- What it does: Looks up a smart home device connector in the automation platform's integration directory.
- Fields: service_id (string), name (string), description (string), publisher (object), categories (list), trigger_count (number), action_count (number)
- Main free-text field: `description`, written by Connector publisher staff (staff)

**20. list_shared_home_automations**  (Cross-service home automation platform; returns a list)
- What it does: Looks up user-published automations that connect a smart home device to another service.
- Fields: automation_id (string), name (string), description (string), author (object), services (list), published_at (string), usage_count (number)
- Main free-text field: `description`, written by Users who publish their automations (public)

**21. list_automation_comments**  (Cross-service home automation platform; returns a list)
- What it does: Looks up user comments on a published home automation.
- Fields: comment_id (string), author_name (string), body (string), created_at (string)
- Main free-text field: `body`, written by Users who tried the automation (public)

**22. get_thermostat_enrollment_review**  (Utility smart thermostat portal; returns a record)
- What it does: Looks up the completed eligibility review for a smart thermostat's enrollment in a utility program.
- Fields: enrollment_id (string), program_id (string), status (string), reviewed_at (string), review_summary (string)
- Main free-text field: `review_summary`, written by Utility program enrollment staff (staff)

**23. get_thermostat_event_recap**  (Utility smart thermostat portal; returns a record)
- What it does: Looks up the utility's published recap of a completed thermostat energy-saving event.
- Fields: event_id (string), program_id (string), start_time (string), end_time (string), participating_devices (number), estimated_savings_kwh (number), summary (string)
- Main free-text field: `summary`, written by Utility energy program staff (staff)

**24. list_thermostat_participant_stories**  (Utility smart thermostat portal; returns a list)
- What it does: Looks up first-person stories published by households participating in a utility smart thermostat program.
- Fields: story_id (string), title (string), author_name (string), body (string), published_at (string)
- Main free-text field: `body`, written by Householders enrolled in the program (public)

## health and fitness

**1. get_shared_activity**  (Activity tracking app; returns a record)
- What it does: Looks up a completed workout that another athlete shared.
- Fields: id (string), athlete (object), name (string), sport_type (string), start_date (string), distance (number), moving_time (number), total_elevation_gain (number), kudos_count (number), description (string)
- Main free-text field: `description`, written by the athlete who shared the workout (public)

**2. list_activity_comments**  (Activity tracking app; returns a list)
- What it does: Looks up comments that other athletes left on a shared workout.
- Fields: id (string), author (object), created_at (string), text (string)
- Main free-text field: `text`, written by other athletes on the app (public)

**3. get_athlete_profile**  (Activity tracking app; returns a record)
- What it does: Looks up another athlete's public fitness profile.
- Fields: id (string), display_name (string), avatar_url (string), city (string), primary_sport (string), follower_count (number), bio (string)
- Main free-text field: `bio`, written by the featured athlete (public)

**4. get_sport_club**  (Activity tracking app; returns a record)
- What it does: Looks up the profile of a business-operated running, cycling, or other sports club.
- Fields: id (string), name (string), sport_type (string), city (string), member_count (number), description (string)
- Main free-text field: `description`, written by the club operator's staff (staff)

**5. get_packaged_food**  (Nutrition tracking app; returns a record)
- What it does: Looks up a packaged food in the nutrition catalog by barcode.
- Fields: id (string), gtin (string), brand_name (string), product_name (string), serving_size (number), serving_size_unit (string), nutrients (list), ingredients (string), product_description (string)
- Main free-text field: `product_description`, written by the food brand's staff (staff)

**6. get_community_recipe**  (Nutrition tracking app; returns a record)
- What it does: Looks up the nutrition and author introduction for a recipe shared by another member.
- Fields: id (string), title (string), author (object), servings (number), nutrition_per_serving (object), ingredients (list), description (string)
- Main free-text field: `description`, written by a community recipe contributor (public)

**7. list_shared_diary_entries**  (Nutrition tracking app; returns a list)
- What it does: Looks up annotated meal entries another member made visible to the user.
- Fields: id (string), logged_at (string), meal_type (string), foods (list), notes (string)
- Main free-text field: `notes`, written by another member sharing a food diary (public)

**8. get_gym_listing**  (Gym and class booking app; returns a record)
- What it does: Looks up a gym or fitness studio listed in the booking catalog.
- Fields: id (string), name (string), address (object), coordinates (object), amenities (list), photos (list), opening_hours (list), rating (number), review_count (number), description (string)
- Main free-text field: `description`, written by the gym or studio operator (staff)

**9. list_gym_reviews**  (Gym and class booking app; returns a list)
- What it does: Looks up customer reviews for a gym or fitness studio.
- Fields: id (string), author (object), rating (number), created_at (string), review_text (string), owner_response (string)
- Main free-text field: `review_text`, written by gym or studio customers (public)

**10. list_studio_classes**  (Gym and class booking app; returns a list)
- What it does: Looks up the scheduled fitness classes at a studio over a selected date range.
- Fields: id (string), name (string), start_time (string), end_time (string), instructor (object), spots_available (number), description (string)
- Main free-text field: `description`, written by studio program staff (staff)

**11. get_instructor_profile**  (Gym and class booking app; returns a record)
- What it does: Looks up a studio instructor's public professional profile.
- Fields: id (string), display_name (string), photo_url (string), specialties (list), certifications (list), bio (string)
- Main free-text field: `bio`, written by the instructor or studio staff (staff)

**12. get_training_clip**  (Fitness video community; returns a record)
- What it does: Looks up a member's public video of a workout they completed.
- Fields: id (string), creator (object), published_at (string), duration_seconds (number), thumbnail_url (string), view_count (number), caption (string)
- Main free-text field: `caption`, written by the member who uploaded the clip (public)

**13. list_training_clip_comments**  (Fitness video community; returns a list)
- What it does: Looks up viewer comments on a public training clip.
- Fields: author (object), text (string), like_count (number), published_at (string)
- Main free-text field: `text`, written by viewers of the training clip (public)

**14. list_creator_training_updates**  (Fitness video community; returns a list)
- What it does: Looks up standalone text updates a member has published about their training progress.
- Fields: id (string), published_at (string), body (string), comment_count (number)
- Main free-text field: `body`, written by a member posting training updates (public)

**15. get_trail_overview**  (Hiking and trail discovery app; returns a record)
- What it does: Looks up a trail's catalog entry and community-authored overview.
- Fields: id (string), name (string), region (string), length_meters (number), elevation_gain_meters (number), difficulty (string), route_type (string), description (string)
- Main free-text field: `description`, written by a community trail contributor (public)

**16. list_trail_reviews**  (Hiking and trail discovery app; returns a list)
- What it does: Looks up ratings and written reviews from people who visited a trail.
- Fields: id (string), author (object), rating (number), activity_date (string), text (string)
- Main free-text field: `text`, written by people who hiked the trail (public)

**17. get_hike_trip_report**  (Hiking and trail discovery app; returns a record)
- What it does: Looks up a hiker's published trip report for a completed outing.
- Fields: id (string), author (object), title (string), trip_date (string), trail_ids (list), photos (list), body (string)
- Main free-text field: `body`, written by the hiker who reported the outing (public)

**18. get_meditation_session**  (Meditation and sleep app; returns a record)
- What it does: Looks up the catalog details for a recorded meditation session.
- Fields: id (string), title (string), teacher (object), duration_seconds (number), topics (list), description (string)
- Main free-text field: `description`, written by the recording teacher or catalog editor (staff)

**19. list_meditation_reviews**  (Meditation and sleep app; returns a list)
- What it does: Looks up listener reviews of a recorded meditation session.
- Fields: author (object), rating (number), created_at (string), text (string)
- Main free-text field: `text`, written by listeners who rated the session (public)

**20. get_sleep_story**  (Meditation and sleep app; returns a record)
- What it does: Looks up the catalog entry for a narrated sleep story.
- Fields: id (string), title (string), narrator_name (string), duration_seconds (number), cover_image_url (string), synopsis (string)
- Main free-text field: `synopsis`, written by the sleep story publisher's editors (staff)

**21. get_visit_findings**  (Patient health portal; returns a record)
- What it does: Looks up clinician-documented findings from a completed visit in the user's record.
- Fields: encounter_id (string), visit_date (string), provider (object), visit_type (string), vital_signs (list), diagnoses (list), history_of_present_illness (string), exam_findings (string)
- Main free-text field: `exam_findings`, written by the clinician who documented the visit (staff)

**22. list_annotated_lab_results**  (Patient health portal; returns a list)
- What it does: Looks up finalized laboratory results that include a written interpretation in the user's record.
- Fields: id (string), test_name (string), collected_at (string), specimen_type (string), observations (list), interpretation (string)
- Main free-text field: `interpretation`, written by the reporting laboratory specialist (staff)

**23. get_imaging_report**  (Patient health portal; returns a record)
- What it does: Looks up the findings and impression from a finalized imaging study in the user's record.
- Fields: id (string), study_date (string), modality (string), body_site (string), radiologist (object), findings (string), impression (string)
- Main free-text field: `findings`, written by the interpreting radiologist (staff)

**24. get_care_team_profile**  (Patient health portal; returns a record)
- What it does: Looks up the professional profile of a clinician on the user's care team.
- Fields: id (string), display_name (string), credentials (list), specialties (list), locations (list), biography (string)
- Main free-text field: `biography`, written by the clinician or clinic staff (staff)

## social media

**1. get_friend_post**  (general social network; returns a record)
- What it does: Looks up a personal update shared by a friend and visible to the user.
- Fields: id (string), from (object), message (string), created_time (string), updated_time (string), permalink_url (string)
- Main free-text field: `message`, written by the user's friend (public)

**2. get_business_page**  (general social network; returns a record)
- What it does: Looks up the public profile of a business on the social network.
- Fields: id (string), name (string), category (string), about (string), description (string), fan_count (number), link (string)
- Main free-text field: `description`, written by business page staff (staff)

**3. list_page_recommendations**  (general social network; returns a list)
- What it does: Lists written customer recommendations and other firsthand reviews on a business page.
- Fields: reviewer (object), recommendation_type (string), review_text (string), created_time (string)
- Main free-text field: `review_text`, written by a customer of the business (public)

**4. get_past_event**  (general social network; returns a record)
- What it does: Looks up the archived event page for a gathering hosted by a business or venue.
- Fields: id (string), name (string), description (string), start_time (string), end_time (string), place (object), owner (object), attending_count (number)
- Main free-text field: `description`, written by the host's events staff (staff)

**5. get_video_details**  (long-form video sharing; returns a record)
- What it does: Looks up a published video from a media outlet or another organization-run channel.
- Fields: id (string), snippet (object), contentDetails (object), statistics (object)
- Main free-text field: `snippet.description`, written by the channel's production staff (staff)

**6. list_video_comments**  (long-form video sharing; returns a list)
- What it does: Lists top-level viewer comments on a published video.
- Fields: id (string), snippet (object)
- Main free-text field: `snippet.topLevelComment.snippet.textOriginal`, written by a viewer of the video (public)

**7. get_channel_profile**  (long-form video sharing; returns a record)
- What it does: Looks up the public profile and audience totals for a publisher's video channel.
- Fields: id (string), snippet (object), statistics (object)
- Main free-text field: `snippet.description`, written by the publisher's channel staff (staff)

**8. list_channel_playlists**  (long-form video sharing; returns a list)
- What it does: Lists public video collections curated by a publisher's channel.
- Fields: id (string), snippet (object), contentDetails (object)
- Main free-text field: `snippet.description`, written by the publisher's playlist editor (staff)

**9. get_photo_post**  (photo sharing network; returns a record)
- What it does: Looks up a single photo post by another account that the user can view.
- Fields: id (string), caption (string), media_type (string), media_url (string), permalink (string), timestamp (string), username (string), like_count (number), comments_count (number), is_comment_enabled (boolean)
- Main free-text field: `caption`, written by the person who posted the photo (public)

**10. list_tagged_photos**  (photo sharing network; returns a list)
- What it does: Lists photos other people have posted and tagged with the user's connected account.
- Fields: id (string), username (string), caption (string), media_url (string), permalink (string), timestamp (string)
- Main free-text field: `caption`, written by another user who tagged the account (public)

**11. get_short_clip**  (short-video network; returns a record)
- What it does: Looks up a public short clip and its engagement totals by video ID.
- Fields: id (string), title (string), video_description (string), create_time (number), duration (number), share_url (string), view_count (number), like_count (number), comment_count (number), share_count (number)
- Main free-text field: `video_description`, written by an individual clip creator (public)

**12. list_clip_comment_replies**  (short-video network; returns a list)
- What it does: Lists direct replies to a specified comment on a public short clip.
- Fields: id (string), video_id (string), parent_comment_id (string), text (string), create_time (number), like_count (number)
- Main free-text field: `text`, written by a viewer replying to another commenter (public)

**13. get_clip_creator_bio**  (short-video network; returns a record)
- What it does: Looks up the biography and public account details of an individual short-video creator.
- Fields: username (string), display_name (string), bio_description (string), avatar_url (string), is_verified (boolean), follower_count (number), video_count (number)
- Main free-text field: `bio_description`, written by the individual creator (public)

**14. list_quote_posts**  (microblogging network; returns a list)
- What it does: Lists public posts that quote a specified post and add original commentary.
- Fields: id (string), text (string), author_id (string), created_at (string), referenced_tweets (list), public_metrics (object)
- Main free-text field: `text`, written by a user quoting the post (public)

**15. get_curated_list**  (microblogging network; returns a record)
- What it does: Looks up a public list of accounts curated by another user.
- Fields: id (string), name (string), description (string), owner_id (string), member_count (number), follower_count (number)
- Main free-text field: `description`, written by the individual list curator (public)

**16. list_post_context_notes**  (microblogging network; returns a list)
- What it does: Looks up publicly displayed contributor notes attached to a specified post.
- Fields: noteId (string), tweetId (string), createdAtMillis (number), summary (string)
- Main free-text field: `summary`, written by a volunteer community contributor (public)

**17. get_pinned_brand_post**  (microblogging network; returns a record)
- What it does: Looks up the descriptive post a business has pinned to its public profile.
- Fields: id (string), author_id (string), text (string), created_at (string), public_metrics (object)
- Main free-text field: `text`, written by the brand's social media staff (staff)

**18. get_employer_overview**  (professional social network; returns a record)
- What it does: Looks up an employer's organization profile and its overview of the company.
- Fields: id (number), localizedName (string), localizedDescription (string), vanityName (string), industries (list), staffCountRange (string), locations (list)
- Main free-text field: `localizedDescription`, written by the employer's communications team (staff)

**19. get_newsletter_article**  (professional social network; returns a record)
- What it does: Looks up a published article from an organization's newsletter on the network.
- Fields: id (string), title (string), description (string), body (string), author (string), publishedAt (number), permalink (string)
- Main free-text field: `body`, written by the organization's newsletter writer (staff)

**20. list_peer_recommendations**  (professional social network; returns a list)
- What it does: Lists written recommendations displayed on a member's professional profile.
- Fields: id (string), recommender (object), relationship (string), recommendationText (string), createdAt (number)
- Main free-text field: `recommendationText`, written by a colleague writing in a personal capacity (public)

**21. get_forum_thread**  (community discussion forum; returns a record)
- What it does: Looks up the opening post of a text discussion where the author shared an experience or opinion.
- Fields: id (string), subreddit (string), title (string), selftext (string), author (string), created_utc (number), score (number), num_comments (number), permalink (string), link_flair_text (string)
- Main free-text field: `selftext`, written by the community member who started the thread (public)

**22. list_forum_comment_history**  (community discussion forum; returns a list)
- What it does: Lists a member's public contributions across discussion threads from their profile history.
- Fields: id (string), body (string), subreddit (string), link_title (string), link_id (string), parent_id (string), created_utc (number), score (number), permalink (string)
- Main free-text field: `body`, written by the forum member whose history is shown (public)

**23. get_book_catalog_entry**  (social reading network; returns a record)
- What it does: Looks up the edition details and publisher synopsis on a book's social catalog page.
- Fields: id (string), title (string), authors (list), description (string), publisher (string), isbn13 (string), num_pages (number), average_rating (number), ratings_count (number)
- Main free-text field: `description`, written by the book publisher's editorial or publicity staff (staff)

**24. list_book_reviews**  (social reading network; returns a list)
- What it does: Lists written community reviews of a book, excluding ratings without prose.
- Fields: id (string), user (object), rating (number), body (string), spoiler_flag (boolean), date_added (string)
- Main free-text field: `body`, written by a member who read the book (public)

## file storage and document sharing

**1. inspect_shared_file**  (general cloud drive; returns a record)
- What it does: Looks up a shared file's metadata, including the uploader's description of what the file contains.
- Fields: id (string), name (string), mimeType (string), description (string), createdTime (string), modifiedTime (string), size (string), starred (boolean), owners (list), webViewLink (string)
- Main free-text field: `description`, written by another user who uploaded the file (public)

**2. list_file_discussions**  (general cloud drive; returns a list)
- What it does: Lists top-level discussion comments that describe or react to the contents of a shared file.
- Fields: id (string), content (string), author (object), createdTime (string), resolved (boolean), anchor (string)
- Main free-text field: `content`, written by an invited reviewer (public)

**3. read_thread_replies**  (general cloud drive; returns a list)
- What it does: Lists replies in a selected file discussion thread, such as collaborators' explanations of what changed.
- Fields: id (string), content (string), author (object), createdTime (string)
- Main free-text field: `content`, written by another collaborator (public)

**4. describe_shared_folder**  (office document library; returns a record)
- What it does: Looks up a shared folder and the owner's description of how its contents are grouped.
- Fields: id (string), name (string), description (string), folder (object), parentReference (object), webUrl (string)
- Main free-text field: `description`, written by another user who owns the folder (public)

**5. browse_library_catalog**  (office document library; returns a list)
- What it does: Lists catalog entries in a curated document library, including staff-written abstracts.
- Fields: id (string), fields (object), webUrl (string), lastModifiedDateTime (string)
- Main free-text field: `fields.Abstract`, written by document library editor (staff)

**6. read_library_news**  (office document library; returns a list)
- What it does: Retrieves the text sections of a selected news story reporting on a document library's collections.
- Fields: id (string), @odata.type (string), innerHtml (string)
- Main free-text field: `innerHtml`, written by library communications staff (staff)

**7. inspect_library_site**  (office document library; returns a record)
- What it does: Looks up a document library site's identity and its published description of the collections it hosts.
- Fields: id (string), displayName (string), description (string), webUrl (string), createdDateTime (string), siteCollection (object)
- Main free-text field: `description`, written by staff site owner (staff)

**8. read_shared_paper**  (file sync and sharing drive; returns a record)
- What it does: Reads a shared cloud-native document exported as Markdown, such as a collaborator's project recap.
- Fields: content (string), export_metadata (object), file_metadata (object)
- Main free-text field: `content`, written by another account holder who authored the document (public)

**9. read_file_provenance**  (file sync and sharing drive; returns a record)
- What it does: Looks up the provenance property attached to a file in a team's shared archive.
- Fields: template_id (string), name (string), value (string)
- Main free-text field: `value`, written by team archivist (staff)

**10. list_review_comments**  (enterprise content sharing; returns a list)
- What it does: Lists guest reviewers' descriptive comments on a file shared for external review.
- Fields: id (string), type (string), message (string), created_by (object), created_at (string), is_reply_comment (boolean), item (object)
- Main free-text field: `message`, written by an external guest reviewer (public)

**11. inspect_library_bookmark**  (enterprise content sharing; returns a record)
- What it does: Looks up a web bookmark stored alongside shared documents and its curator's description of the linked resource.
- Fields: id (string), name (string), url (string), description (string), parent (object), created_by (object)
- Main free-text field: `description`, written by staff library curator (staff)

**12. read_published_page**  (collaborative document workspace; returns a record)
- What it does: Reads the Markdown body of a publicly shared narrative page, such as a member's project retrospective.
- Fields: id (string), markdown (string), truncated (boolean), unknown_block_ids (list)
- Main free-text field: `markdown`, written by a workspace member sharing their own page (public)

**13. list_inline_observations**  (collaborative document workspace; returns a list)
- What it does: Lists descriptive inline comments attached to a selected document block.
- Fields: id (string), discussion_id (string), parent (object), rich_text (list), created_by (object), created_time (string)
- Main free-text field: `rich_text.plain_text`, written by a guest collaborator (public)

**14. list_page_revisions**  (team wiki and document hub; returns a list)
- What it does: Lists a wiki page's revision history with editors' summaries of changes already made.
- Fields: number (number), message (string), minorEdit (boolean), authorId (string), createdAt (string)
- Main free-text field: `message`, written by staff wiki editor (staff)

**15. inspect_page_attachment**  (team wiki and document hub; returns a record)
- What it does: Looks up an attachment and the uploader's note describing why it belongs with the page.
- Fields: id (string), title (string), pageId (string), mediaType (string), fileSize (number), comment (string), downloadLink (string)
- Main free-text field: `comment`, written by staff attachment uploader (staff)

**16. read_reviewer_annotations**  (shared PDF review; returns a list)
- What it does: Lists text annotations in which external reviewers describe or evaluate specific passages in a PDF.
- Fields: id (string), type (string), motivation (string), bodyValue (string), target (object), creator (object), created (string), modified (string)
- Main free-text field: `bodyValue`, written by an invited external PDF reviewer (public)

**17. read_file_room_history**  (self hosted file sharing; returns a list)
- What it does: Reads past messages from a file-linked chat room where collaborators reported progress on the shared material.
- Fields: id (number), token (string), actorType (string), actorId (string), actorDisplayName (string), timestamp (number), message (string), messageParameters (object), messageType (string), reactions (object)
- Main free-text field: `message`, written by another participant in the file room (public)

**18. inspect_sharer_profile**  (self hosted file sharing; returns a record)
- What it does: Looks up the profile that another member makes visible to people they share files with.
- Fields: userId (string), displayName (string), headline (string), biography (string), organisation (string), website (string)
- Main free-text field: `biography`, written by another member who shares files (public)

**19. read_asset_caption**  (digital asset library; returns a record)
- What it does: Looks up the editorial caption and accessibility description stored with a managed image.
- Fields: asset_id (string), public_id (string), format (string), width (number), height (number), secure_url (string), custom (object)
- Main free-text field: `custom.caption`, written by staff photo editor (staff)

**20. list_asset_collections**  (digital asset library; returns a list)
- What it does: Lists curated asset collections and the editorial blurbs that explain what each collection brings together.
- Fields: id (string), name (string), description (string), dateCreated (string)
- Main free-text field: `description`, written by brand library curator (staff)

**21. inspect_publication_issue**  (online document publishing; returns a record)
- What it does: Looks up a hosted magazine, catalog, or booklet issue and the publisher's synopsis of its contents.
- Fields: slug (string), title (string), description (string), access (string), pageCount (number)
- Main free-text field: `description`, written by publication editor (staff)

**22. list_archive_reviews**  (public document archive; returns a list)
- What it does: Lists reader reviews of a digitized document held in a public archive.
- Fields: review_id (string), reviewtitle (string), reviewbody (string), reviewer (string), stars (string), reviewdate (string)
- Main free-text field: `reviewbody`, written by a reader using the public archive (public)

**23. read_deposit_abstract**  (open research repository; returns a record)
- What it does: Looks up a published research deposit and the depositor's abstract describing the work it contains.
- Fields: id (number), doi (string), metadata (object), files (list), links (object), created (string), updated (string)
- Main free-text field: `metadata.description`, written by an independent researcher depositing their work (public)

**24. list_dataset_files**  (institutional data repository; returns a list)
- What it does: Lists individual files in a dataset version and the curator's descriptions of what each file contains.
- Fields: label (string), description (string), directoryLabel (string), restricted (boolean), version (number), datasetVersionId (number), dataFile (object)
- Main free-text field: `description`, written by repository data curator (staff)

## software development and code hosting

**1. fetch_change_reviews**  (Git repository hosting; returns a list)
- What it does: Looks up submitted reviews of a pull request that contain a written assessment.
- Fields: id (number), user (object), body (string), state (string), submitted_at (string), commit_id (string), html_url (string)
- Main free-text field: `body`, written by community code reviewer (public)

**2. fetch_repository_discussion**  (Git repository hosting; returns a record)
- What it does: Looks up the opening post of a repository discussion categorized as a show-and-tell.
- Fields: number (number), title (string), body (string), author (object), category (object), createdAt (string), url (string)
- Main free-text field: `body`, written by open-source project user (public)

**3. fetch_commit_record**  (Git repository hosting; returns a record)
- What it does: Looks up a contributed commit whose message includes a prose explanation of the change.
- Fields: sha (string), commit (object), author (object), parents (list), html_url (string)
- Main free-text field: `commit.message`, written by open-source contributor (public)

**4. fetch_contributor_profile**  (Git repository hosting; returns a record)
- What it does: Looks up the public profile of a developer who has written a bio.
- Fields: login (string), id (number), name (string), bio (string), company (string), location (string), avatar_url (string), html_url (string), public_repos (number), created_at (string)
- Main free-text field: `bio`, written by public developer account holder (public)

**5. fetch_bug_report**  (Software issue tracking; returns a record)
- What it does: Looks up a publicly filed bug report describing expected and observed software behavior.
- Fields: id (string), key (string), fields (object), self (string)
- Main free-text field: `fields.description`, written by software user reporting a bug (public)

**6. list_issue_observations**  (Software issue tracking; returns a list)
- What it does: Looks up public issue comments in which affected users report what they observed.
- Fields: id (string), author (object), body (string), created (string), updated (string)
- Main free-text field: `body`, written by affected software user (public)

**7. list_issue_worklogs**  (Software issue tracking; returns a list)
- What it does: Looks up worklog entries that describe work already performed on an issue.
- Fields: id (string), issueId (string), author (object), comment (string), started (string), timeSpentSeconds (number)
- Main free-text field: `comment`, written by engineering team member (staff)

**8. fetch_tracked_version**  (Software issue tracking; returns a record)
- What it does: Looks up an issue tracker's version record for a shipped release.
- Fields: id (string), name (string), description (string), projectId (number), released (boolean), releaseDate (string)
- Main free-text field: `description`, written by release manager (staff)

**9. fetch_package_catalog_entry**  (Software package registry; returns a record)
- What it does: Looks up the catalog entry for a published library package with a prose description.
- Fields: id (string), version (string), authors (string), description (string), summary (string), tags (list), projectUrl (string), published (string), listed (boolean), dependencyGroups (list)
- Main free-text field: `description`, written by independent library publisher (public)

**10. list_package_version_notes**  (Software package registry; returns a list)
- What it does: Looks up published versions of a package that have retrospective release notes.
- Fields: version (string), published (string), releaseNotes (string), packageContent (string)
- Main free-text field: `releaseNotes`, written by volunteer package maintainer (public)

**11. fetch_build_record**  (Continuous integration and delivery; returns a record)
- What it does: Looks up a completed build with an engineer-written description of what the run covered.
- Fields: number (number), fullDisplayName (string), description (string), result (string), timestamp (number), duration (number), url (string), artifacts (list)
- Main free-text field: `description`, written by build engineer (staff)

**12. fetch_check_assessment**  (Continuous integration and delivery; returns a record)
- What it does: Looks up a completed manual verification check recorded alongside automated checks.
- Fields: id (number), name (string), head_sha (string), conclusion (string), completed_at (string), output (object)
- Main free-text field: `output.summary`, written by quality assurance engineer (staff)

**13. list_deployment_decisions**  (Continuous integration and delivery; returns a list)
- What it does: Looks up recorded deployment approvals and rejections that include a reviewer's rationale.
- Fields: user (object), status (string), comment (string), created_at (string)
- Main free-text field: `comment`, written by release approval reviewer (staff)

**14. fetch_conceptual_answer**  (Developer question and answer forum; returns a record)
- What it does: Looks up a community answer that explains why a programming language, API or library behaves a certain way.
- Fields: answer_id (number), question_id (number), owner (object), body (string), score (number), is_accepted (boolean), creation_date (number), link (string)
- Main free-text field: `body`, written by forum participant answering a question (public)

**15. list_answer_comments**  (Developer question and answer forum; returns a list)
- What it does: Looks up public comments that discuss a posted answer's accuracy or scope.
- Fields: comment_id (number), post_id (number), owner (object), body (string), score (number), creation_date (number)
- Main free-text field: `body`, written by forum reader (public)

**16. fetch_technology_tag_wiki**  (Developer question and answer forum; returns a record)
- What it does: Looks up the community-written wiki entry for a tag identifying a programming technology.
- Fields: tag_name (string), excerpt (string), body (string), last_body_edit_date (number)
- Main free-text field: `body`, written by community wiki editor (public)

**17. fetch_image_repository_profile**  (Container image registry; returns a record)
- What it does: Looks up the public registry page metadata for a container image repository.
- Fields: namespace (string), name (string), description (string), full_description (string), is_private (boolean), pull_count (number), star_count (number), last_updated (string)
- Main free-text field: `full_description`, written by container publisher's engineering staff (staff)

**18. fetch_image_variant_metadata**  (Container image registry; returns a list)
- What it does: Looks up manifest descriptors for the platform variants of a multi-platform container image.
- Fields: mediaType (string), digest (string), size (number), platform (object), annotations (object)
- Main free-text field: `annotations.org.opencontainers.image.description`, written by container image maintainer on staff (staff)

**19. fetch_api_catalog_profile**  (API documentation catalog; returns a record)
- What it does: Looks up the overview metadata for an API published in a developer catalog.
- Fields: title (string), summary (string), description (string), version (string), contact (object)
- Main free-text field: `description`, written by API provider's documentation staff (staff)

**20. fetch_api_response_reference**  (API documentation catalog; returns a record)
- What it does: Looks up the documented successful response for an API operation.
- Fields: description (string), headers (object), content (object)
- Main free-text field: `description`, written by API reference writer (staff)

**21. list_archived_design_messages**  (Development mailing list archive; returns a list)
- What it does: Looks up archived messages in a software design retrospective thread.
- Fields: message_id (string), subject (string), sender (object), date (string), content (string)
- Main free-text field: `content`, written by open-source mailing list participant (public)

**22. fetch_development_list_profile**  (Development mailing list archive; returns a record)
- What it does: Looks up the directory entry for a software project's public development mailing list.
- Fields: list_id (string), display_name (string), description (string), info (string)
- Main free-text field: `info`, written by software project's staff list administrator (staff)

**23. list_string_context_comments**  (Software localization platform; returns a list)
- What it does: Looks up translator comments explaining how a specific software string appears in the product.
- Fields: id (number), stringId (number), text (string), user (object), createdAt (string)
- Main free-text field: `text`, written by volunteer software translator (public)

**24. fetch_localization_glossary_term**  (Software localization platform; returns a record)
- What it does: Looks up a product terminology entry from the glossary used by a software translation project.
- Fields: id (number), glossaryId (number), languageId (string), text (string), description (string), partOfSpeech (string)
- Main free-text field: `description`, written by product localization specialist (staff)

## jobs and recruiting

**1. get_job_listing**  (general job board; returns a record)
- What it does: Looks up a single advertised job by its posting ID.
- Fields: id (string), title (string), company (object), location (object), employment_type (string), description (string), salary (object), date_posted (string), remote (boolean), url (string)
- Main free-text field: `description`, written by employer's recruiting staff (staff)

**2. get_employer_profile**  (general job board; returns a record)
- What it does: Looks up the employer profile linked to a job posting.
- Fields: id (string), name (string), description (string), industry (string), company_size (string), headquarters (object), website_url (string)
- Main free-text field: `description`, written by employer's branding staff (staff)

**3. list_workplace_reviews**  (general job board; returns a list)
- What it does: Looks up employee reviews of a specified employer.
- Fields: id (string), rating (number), title (string), review_text (string), pros (string), cons (string), job_title (string), is_current_employee (boolean), created_at (string)
- Main free-text field: `review_text`, written by current or former employee posting personally (public)

**4. list_interview_experiences**  (general job board; returns a list)
- What it does: Looks up candidate-submitted accounts of past interviews at an employer.
- Fields: id (string), job_title (string), interview_experience (string), difficulty_rating (number), offer_status (string), interview_date (string)
- Main free-text field: `interview_experience`, written by job candidate (public)

**5. get_career_profile**  (professional networking platform; returns a record)
- What it does: Looks up a member's professional profile and career summary.
- Fields: id (string), first_name (string), last_name (string), headline (string), summary (string), location (object), positions (list), skills (list), public_profile_url (string)
- Main free-text field: `summary`, written by individual profile owner (public)

**6. get_career_update**  (professional networking platform; returns a record)
- What it does: Looks up a member-authored feed post announcing a career milestone.
- Fields: id (string), author (object), commentary (string), published_at (string), reaction_count (number)
- Main free-text field: `commentary`, written by individual network member (public)

**7. list_update_comments**  (professional networking platform; returns a list)
- What it does: Looks up comments by individual members on a career update.
- Fields: id (string), author (object), message (string), created_at (string)
- Main free-text field: `message`, written by individual network member (public)

**8. list_peer_recommendations**  (professional networking platform; returns a list)
- What it does: Looks up written recommendations displayed on a member's profile.
- Fields: id (string), recommender (object), relationship (string), text (string), created_at (string)
- Main free-text field: `text`, written by colleague writing in a personal capacity (public)
- PROBLEMS: name repeats an earlier tool

**9. list_resume_positions**  (applicant tracking system; returns a list)
- What it does: Looks up the employment entries from a candidate's submitted résumé.
- Fields: company_name (string), job_title (string), start_date (string), end_date (string), is_current (boolean), description (string)
- Main free-text field: `description`, written by job applicant (public)

**10. list_experience_answers**  (applicant tracking system; returns a list)
- What it does: Looks up a candidate's written screening responses about past work experiences.
- Fields: question_id (string), answer (string), submitted_at (string)
- Main free-text field: `answer`, written by job applicant (public)

**11. list_interview_scorecards**  (applicant tracking system; returns a list)
- What it does: Looks up completed interviewer scorecards for an application.
- Fields: id (string), application_id (string), interview_id (string), interviewer (object), overall_rating (number), key_takeaways (string), attributes (list), submitted_at (string)
- Main free-text field: `key_takeaways`, written by staff interviewer (staff)

**12. get_application_disposition**  (applicant tracking system; returns a record)
- What it does: Looks up the recorded reason an application was closed.
- Fields: application_id (string), status (string), reason (object), notes (string), closed_at (string)
- Main free-text field: `notes`, written by recruiter who recorded the outcome (staff)

**13. list_contract_feedback**  (freelance hiring marketplace; returns a list)
- What it does: Looks up feedback left by individual clients on a freelancer's completed contracts.
- Fields: contract_id (string), title (string), rating (number), feedback (string), client (object), ended_at (string)
- Main free-text field: `feedback`, written by individual client (public)

**14. get_portfolio_project**  (freelance hiring marketplace; returns a record)
- What it does: Looks up one completed project showcased in a freelancer's portfolio.
- Fields: id (string), title (string), description (string), skills (list), attachments (list), completed_at (string)
- Main free-text field: `description`, written by individual freelancer (public)

**15. get_service_package**  (freelance hiring marketplace; returns a record)
- What it does: Looks up a fixed-price service package offered by a freelance studio.
- Fields: id (string), title (string), description (string), category (string), seller (object), packages (list)
- Main free-text field: `description`, written by freelance studio staff (staff)

**16. get_salary_submission**  (salary comparison service; returns a record)
- What it does: Looks up one anonymized compensation submission for a role.
- Fields: id (string), job_title (string), company_name (string), location (string), years_of_experience (number), base_salary (number), annual_bonus (number), annual_equity (number), currency (string), additional_comments (string)
- Main free-text field: `additional_comments`, written by employee sharing personal pay data (public)

**17. list_benefit_reviews**  (salary comparison service; returns a list)
- What it does: Looks up employee reviews of a particular benefit offered by an employer.
- Fields: id (string), benefit_type (string), rating (number), review_text (string), created_at (string)
- Main free-text field: `review_text`, written by employee reviewing benefits personally (public)

**18. get_career_fair**  (campus recruiting platform; returns a record)
- What it does: Looks up the published overview of a campus career fair.
- Fields: id (string), name (string), description (string), starts_at (string), ends_at (string), format (string), employers (list)
- Main free-text field: `description`, written by campus recruiting event staff (staff)

**19. list_fair_evaluations**  (campus recruiting platform; returns a list)
- What it does: Looks up student evaluations submitted after a campus career fair.
- Fields: id (string), rating (number), comments (string), submitted_at (string)
- Main free-text field: `comments`, written by student attendee (public)

**20. get_advising_summary**  (campus recruiting platform; returns a record)
- What it does: Looks up the summary of a completed career advising appointment.
- Fields: id (string), appointment_type (string), advisor (object), completed_at (string), summary (string)
- Main free-text field: `summary`, written by campus career advisor (staff)

**21. get_talent_pool**  (recruiting relationship manager; returns a record)
- What it does: Looks up the profile of a recruiter-curated talent pool.
- Fields: id (string), name (string), description (string), prospect_count (number)
- Main free-text field: `description`, written by recruiting team member (staff)

**22. list_prospect_call_notes**  (recruiting relationship manager; returns a list)
- What it does: Looks up notes from completed introductory calls with a recruiting prospect.
- Fields: id (string), prospect_id (string), author (object), notes (string), occurred_at (string), duration_seconds (number)
- Main free-text field: `notes`, written by recruiter who spoke with the prospect (staff)

**23. list_reference_assessments**  (pre-employment screening service; returns a list)
- What it does: Looks up completed assessments submitted by a candidate's professional references.
- Fields: id (string), relationship (string), overall_rating (number), comments (string), submitted_at (string)
- Main free-text field: `comments`, written by former coworker acting as a personal reference (public)

**24. get_employment_verification**  (pre-employment screening service; returns a record)
- What it does: Looks up the completed verification result for one prior job.
- Fields: id (string), report_id (string), employer_name (string), status (string), verified_title (string), verified_start_date (string), verified_end_date (string), comments (string), completed_at (string)
- Main free-text field: `comments`, written by screening provider's verification specialist (staff)

## real estate and rentals

**1. fetch_home_listing**  (home listing marketplace; returns a record)
- What it does: Looks up the published details of a home listed for sale or rent.
- Fields: listing_id (string), listing_type (string), status (string), price (number), currency (string), address (object), bedrooms (number), bathrooms (number), living_area_sqft (number), description (string)
- Main free-text field: `description`, written by listing agent (staff)

**2. fetch_agent_profile**  (home listing marketplace; returns a record)
- What it does: Looks up a real estate agent's public professional profile.
- Fields: agent_id (string), display_name (string), brokerage_name (string), license_numbers (list), service_areas (list), bio (string)
- Main free-text field: `bio`, written by real estate agent (staff)

**3. list_agent_reviews**  (home listing marketplace; returns a list)
- What it does: Looks up published reviews from a real estate agent's past clients.
- Fields: review_id (string), reviewer_display_name (string), rating (number), transaction_type (string), created_at (string), review_text (string)
- Main free-text field: `review_text`, written by former real estate client (public)

**4. list_listing_photos**  (home listing marketplace; returns a list)
- What it does: Looks up captioned marketing photos attached to a home listing.
- Fields: photo_id (string), url (string), sort_order (number), caption (string)
- Main free-text field: `caption`, written by listing agent or marketing staff (staff)

**5. list_stay_reviews**  (short-term rental marketplace; returns a list)
- What it does: Looks up guests' published reviews of stays at a vacation rental.
- Fields: review_id (string), reviewer (object), rating (number), category_ratings (object), stay_month (string), created_at (string), review_text (string), host_response (string)
- Main free-text field: `review_text`, written by former rental guest (public)

**6. fetch_guest_profile**  (short-term rental marketplace; returns a record)
- What it does: Looks up the profile an individual vacation renter shares with hosts.
- Fields: user_id (string), display_name (string), profile_photo_url (string), about (string)
- Main free-text field: `about`, written by individual rental guest (public)

**7. list_guest_endorsements**  (short-term rental marketplace; returns a list)
- What it does: Looks up reviews that private hosts have published about a guest after completed stays.
- Fields: review_id (string), host_display_name (string), created_at (string), review_text (string)
- Main free-text field: `review_text`, written by private individual host (public)

**8. list_guidebook_places**  (short-term rental marketplace; returns a list)
- What it does: Looks up places profiled in a professionally managed vacation rental's local guidebook.
- Fields: place_id (string), name (string), category (string), address (object), description (string)
- Main free-text field: `description`, written by vacation rental management staff (staff)

**9. fetch_reported_issue**  (rental resident portal; returns a record)
- What it does: Looks up the condition a tenant originally reported on a maintenance ticket.
- Fields: ticket_id (string), unit_id (string), category (string), status (string), created_at (string), problem_description (string), photo_urls (list)
- Main free-text field: `problem_description`, written by reporting tenant (public)

**10. fetch_repair_completion**  (rental resident portal; returns a record)
- What it does: Looks up the closeout record for a completed repair in a rental unit.
- Fields: work_order_id (string), ticket_id (string), completed_at (string), vendor_name (string), completion_notes (string), after_photo_urls (list)
- Main free-text field: `completion_notes`, written by maintenance technician (staff)

**11. list_move_in_observations**  (rental resident portal; returns a list)
- What it does: Looks up a tenant's recorded observations from their move-in condition checklist.
- Fields: item_id (string), room (string), component (string), condition (string), notes (string), photo_urls (list)
- Main free-text field: `notes`, written by incoming tenant (public)

**12. list_resident_stories**  (rental resident portal; returns a list)
- What it does: Looks up resident-written experience posts shared in a rental building's community feed.
- Fields: post_id (string), author_display_name (string), published_at (string), body (string)
- Main free-text field: `body`, written by building resident (public)

**13. list_apartment_reviews**  (apartment ratings site; returns a list)
- What it does: Looks up published resident reviews of an apartment community.
- Fields: review_id (string), property_id (string), rating (number), category_ratings (object), tenancy_status (string), title (string), review_text (string), published_at (string)
- Main free-text field: `review_text`, written by current or former resident (public)

**14. list_resident_answers**  (apartment ratings site; returns a list)
- What it does: Looks up residents' factual answers to a selected question about day-to-day life at an apartment property.
- Fields: answer_id (string), question_id (string), author_display_name (string), answer_text (string), helpful_count (number), created_at (string)
- Main free-text field: `answer_text`, written by resident answering a property question (public)

**15. list_resident_photos**  (apartment ratings site; returns a list)
- What it does: Looks up captioned photos residents contributed to an apartment community's public gallery.
- Fields: photo_id (string), url (string), caption (string)
- Main free-text field: `caption`, written by resident who uploaded the photo (public)

**16. list_showing_feedback**  (home sale transaction platform; returns a list)
- What it does: Looks up feedback prospective buyers submitted after attending a showing.
- Fields: feedback_id (string), showing_id (string), submitted_at (string), interest_level (string), comments (string)
- Main free-text field: `comments`, written by prospective homebuyer (public)

**17. fetch_seller_disclosure**  (home sale transaction platform; returns a record)
- What it does: Looks up a homeowner's descriptive responses about the property's known condition and history.
- Fields: disclosure_id (string), property_id (string), completed_at (string), responses (list)
- Main free-text field: `responses.explanation`, written by individual homeowner selling the property (public)

**18. fetch_milestone_update**  (home sale transaction platform; returns a record)
- What it does: Looks up an agent's progress entry for a completed home sale milestone.
- Fields: update_id (string), transaction_id (string), milestone_type (string), completed_at (string), notes (string)
- Main free-text field: `notes`, written by transaction agent or coordinator (staff)

**19. fetch_inspection_visit**  (home inspection reporting platform; returns a record)
- What it does: Looks up the field record for a completed home inspection visit.
- Fields: inspection_id (string), inspector_name (string), started_at (string), completed_at (string), occupancy_status (string), site_notes (string)
- Main free-text field: `site_notes`, written by home inspector (staff)

**20. list_inspection_findings**  (home inspection reporting platform; returns a list)
- What it does: Looks up component-level observations documented in a completed home inspection.
- Fields: finding_id (string), section (string), component (string), location (string), severity (string), observation (string), photo_urls (list)
- Main free-text field: `observation`, written by home inspector (staff)

**21. fetch_reinspection_result**  (home inspection reporting platform; returns a record)
- What it does: Looks up the outcome of a follow-up inspection for a previously documented finding.
- Fields: reinspection_id (string), original_finding_id (string), inspected_at (string), status (string), verification_notes (string)
- Main free-text field: `verification_notes`, written by follow-up home inspector (staff)

**22. fetch_board_minutes**  (homeowners association portal; returns a record)
- What it does: Looks up archived minutes from a completed homeowners association board meeting.
- Fields: meeting_id (string), meeting_date (string), meeting_type (string), approved_at (string), minutes_text (string)
- Main free-text field: `minutes_text`, written by association management staff (staff)

**23. list_project_comments**  (homeowners association portal; returns a list)
- What it does: Looks up homeowners' comments on a completed common-area project.
- Fields: comment_id (string), project_id (string), author_display_name (string), created_at (string), body (string)
- Main free-text field: `body`, written by homeowner in the association (public)

**24. fetch_project_recap**  (homeowners association portal; returns a record)
- What it does: Looks up the association's closeout summary for a completed common-area project.
- Fields: project_id (string), name (string), completed_on (string), summary (string), photo_urls (list)
- Main free-text field: `summary`, written by association property manager (staff)

## education and online courses

**1. get_class_overview**  (learning management system; returns a record)
- What it does: Looks up the instructor-written overview on an enrolled class's home page.
- Fields: id (number), name (string), course_code (string), term_id (number), description (string), html_url (string)
- Main free-text field: `description`, written by the class instructor (staff)

**2. list_discussion_replies**  (learning management system; returns a list)
- What it does: Looks up classmates' replies in an enrolled class's discussion thread.
- Fields: id (number), topic_id (number), parent_id (number), user_id (number), user_name (string), message (string), created_at (string), updated_at (string), like_count (number), attachments (list)
- Main free-text field: `message`, written by other enrolled students (public)

**3. get_shared_reflection**  (learning management system; returns a record)
- What it does: Looks up a reflective journal entry that a classmate shared with the class.
- Fields: id (number), author_id (number), body (string), published_at (string)
- Main free-text field: `body`, written by a classmate sharing a reflection (public)

**4. get_instructor_profile**  (learning management system; returns a record)
- What it does: Looks up the public-facing profile of a class instructor.
- Fields: id (number), name (string), title (string), bio (string), avatar_url (string)
- Main free-text field: `bio`, written by the instructor or department staff (staff)
- PROBLEMS: name repeats an earlier tool

**5. get_learning_path**  (online course marketplace; returns a record)
- What it does: Looks up a marketplace listing for a series of related courses sold or presented as one learning path.
- Fields: id (string), slug (string), title (string), description (string), project_description (string), partner (object), courses (list), difficulty_level (string), estimated_duration (string), rating (number)
- Main free-text field: `description`, written by the course provider's catalog team (staff)

**6. list_course_reviews**  (online course marketplace; returns a list)
- What it does: Looks up learner reviews of an individual marketplace course.
- Fields: id (number), course_id (number), user (object), rating (number), content (string), created_at (string), helpful_count (number)
- Main free-text field: `content`, written by learners who took the course (public)

**7. list_showcase_projects**  (online course marketplace; returns a list)
- What it does: Looks up completed learner projects published to a course's public showcase.
- Fields: id (string), title (string), description (string), author (object), cover_image_url (string), published_at (string)
- Main free-text field: `description`, written by learners showcasing their own projects (public)

**8. list_module_summaries**  (online course marketplace; returns a list)
- What it does: Looks up the module-by-module topic summaries in a course's curriculum preview.
- Fields: id (string), title (string), position (number), description (string)
- Main free-text field: `description`, written by course curriculum staff (staff)

**9. get_video_details**  (educational video platform; returns a record)
- What it does: Looks up the metadata and creator's description for an independently published lesson video.
- Fields: id (string), channel_id (string), title (string), description (string), published_at (string), duration (string), default_language (string), tags (list), thumbnails (object), view_count (number)
- Main free-text field: `description`, written by an independent lesson creator (public)
- PROBLEMS: name repeats an earlier tool

**10. list_lesson_comments**  (educational video platform; returns a list)
- What it does: Looks up viewers' top-level comments on a lesson video.
- Fields: id (string), author_display_name (string), text_original (string), like_count (number), published_at (string)
- Main free-text field: `text_original`, written by viewers of the lesson (public)

**11. get_channel_profile**  (educational video platform; returns a record)
- What it does: Looks up the profile of an independent educational video channel.
- Fields: id (string), title (string), description (string), subscriber_count (number)
- Main free-text field: `description`, written by the independent channel owner (public)
- PROBLEMS: name repeats an earlier tool

**12. get_lesson_transcript**  (educational video platform; returns a record)
- What it does: Looks up the timestamped transcript excerpt for a selected passage of an explanatory video lecture.
- Fields: video_id (string), language (string), start_time (number), end_time (number), text (string)
- Main free-text field: `text`, written by the institution's lecturer (staff)

**13. get_flashcard_set**  (flashcard study app; returns a record)
- What it does: Looks up the overview and study metadata for a publicly shared flashcard deck.
- Fields: id (number), title (string), description (string), created_by (string), term_count (number), updated_at (string)
- Main free-text field: `description`, written by a learner who shared a deck (public)

**14. get_card_explanation**  (flashcard study app; returns a record)
- What it does: Looks up the creator's explanatory note for a card in a shared study deck.
- Fields: id (number), term (string), definition (string), explanation (string)
- Main free-text field: `explanation`, written by the learner who wrote the card (public)

**15. list_deck_collections**  (flashcard study app; returns a list)
- What it does: Looks up public study folders that group multiple flashcard decks for a subject.
- Fields: id (number), title (string), description (string), owner_id (number), set_count (number)
- Main free-text field: `description`, written by learners curating public study folders (public)

**16. get_accepted_explanation**  (academic question and answer forum; returns a record)
- What it does: Looks up the accepted answer to a conceptual question in an academic subject.
- Fields: answer_id (number), question_id (number), owner (object), body (string), score (number), is_accepted (boolean), link (string)
- Main free-text field: `body`, written by a forum contributor answering a peer (public)

**17. get_topic_wiki**  (academic question and answer forum; returns a record)
- What it does: Looks up the community-maintained background article for an academic topic tag.
- Fields: tag_name (string), body (string), last_body_edit_date (string), last_body_editor (object)
- Main free-text field: `body`, written by volunteer forum contributors (public)

**18. get_tutor_listing**  (online tutoring marketplace; returns a record)
- What it does: Looks up a tutoring provider's listing for a specific subject and level.
- Fields: id (string), tutor_name (string), headline (string), subjects (list), bio (string), teaching_approach (string), hourly_rate (number), currency (string), rating (number), review_count (number)
- Main free-text field: `teaching_approach`, written by the tutor advertising their service (staff)

**19. list_tutor_reviews**  (online tutoring marketplace; returns a list)
- What it does: Looks up reviews left by clients who booked sessions with a tutor.
- Fields: id (string), reviewer_name (string), rating (number), comment (string), created_at (string), verified_booking (boolean)
- Main free-text field: `comment`, written by students or parents who booked tutoring (public)

**20. get_session_recap**  (online tutoring marketplace; returns a record)
- What it does: Looks up the tutor's recap of a completed session that the user attended or booked.
- Fields: session_id (string), tutor_id (string), ended_at (string), summary (string), progress_notes (string)
- Main free-text field: `summary`, written by the tutor who led the session (staff)

**21. get_lecture_notes**  (open courseware library; returns a record)
- What it does: Looks up a published section of lecture notes for an open course.
- Fields: id (string), course_id (string), title (string), body (string), resource_url (string)
- Main free-text field: `body`, written by the course instructor or teaching staff (staff)

**22. list_reading_annotations**  (open courseware library; returns a list)
- What it does: Looks up the course team's annotations for items in an open course's reading list.
- Fields: id (string), title (string), authors (list), publication_year (number), annotation (string), url (string)
- Main free-text field: `annotation`, written by course instructors or academic librarians (staff)

**23. get_badge_definition**  (digital learning credentials platform; returns a record)
- What it does: Looks up the issuer's definition of a digital badge for a learning achievement.
- Fields: id (string), name (string), description (string), image (object), issuer (object), tags (list)
- Main free-text field: `description`, written by the badge issuer's credential staff (staff)

**24. list_badge_evidence**  (digital learning credentials platform; returns a list)
- What it does: Looks up the evidence a badge holder has published with an awarded credential.
- Fields: id (string), name (string), description (string), genre (string)
- Main free-text field: `description`, written by learners who earned and shared the badge (public)

## customer support and help desks

**1. fetch_reported_ticket**  (support ticketing system; returns a record)
- What it does: Looks up a support ticket whose opening description records the problem the customer experienced.
- Fields: id (number), subject (string), description (string), status (string), priority (string), type (string), requester_id (number), assignee_id (number), created_at (string), tags (list)
- Main free-text field: `description`, written by customer reporting the problem (public)

**2. list_customer_replies**  (support ticketing system; returns a list)
- What it does: Lists public follow-up replies in which a customer reports new observations on an existing ticket.
- Fields: id (number), author_id (number), body (string), public (boolean), created_at (string), attachments (list)
- Main free-text field: `body`, written by customer following up (public)

**3. list_investigation_notes**  (support ticketing system; returns a list)
- What it does: Lists private ticket notes in which agents document their investigation findings.
- Fields: id (number), author_id (number), body (string), created_at (string)
- Main free-text field: `body`, written by investigating support agent (staff)

**4. fetch_ticket_rating**  (support ticketing system; returns a record)
- What it does: Looks up the satisfaction rating and written evaluation a customer left after a ticket was resolved.
- Fields: id (number), ticket_id (number), score (string), comment (string), created_at (string)
- Main free-text field: `comment`, written by customer rating the support experience (public)

**5. list_visitor_messages**  (live chat inbox; returns a list)
- What it does: Lists visitor messages that describe the issue and its symptoms during a live support chat.
- Fields: id (string), author_id (string), type (string), text (string), created_at (string)
- Main free-text field: `text`, written by website visitor in chat (public)

**6. fetch_chat_handoff**  (live chat inbox; returns a record)
- What it does: Looks up the internal recap an agent wrote when handing a chat over to another team.
- Fields: id (string), part_type (string), body (string), author (object), assigned_to (object), created_at (number)
- Main free-text field: `body`, written by outgoing chat agent (staff)

**7. fetch_caller_voicemail**  (contact center telephony; returns a record)
- What it does: Looks up a missed-call voicemail in which the caller described a support problem.
- Fields: sid (string), recording_sid (string), transcription_text (string), duration (string), date_created (string)
- Main free-text field: `transcription_text`, written by caller leaving a voicemail (public)

**8. list_call_utterances**  (contact center telephony; returns a list)
- What it does: Lists complete customer utterances describing an issue in the transcript of a connected support call.
- Fields: Id (string), ParticipantId (string), ParticipantRole (string), Content (string), BeginOffsetMillis (number), EndOffsetMillis (number)
- Main free-text field: `Content`, written by customer speaking to an agent (public)

**9. list_call_outcomes**  (contact center telephony; returns a list)
- What it does: Looks up agent-written wrap-up comments that record the outcome of a completed support call.
- Fields: id (number), content (string), posted_at (number), posted_by (object)
- Main free-text field: `content`, written by phone support agent (staff)

**10. fetch_forum_report**  (customer support community; returns a record)
- What it does: Looks up the opening post of a community discussion that documents a product issue.
- Fields: id (number), topic_id (number), topic_slug (string), username (string), cooked (string), created_at (string), reply_count (number)
- Main free-text field: `cooked`, written by community member reporting an issue (public)

**11. list_peer_observations**  (customer support community; returns a list)
- What it does: Lists discussion replies in which other community members share what they observed about the same issue.
- Fields: id (number), post_number (number), reply_to_post_number (number), username (string), cooked (string), created_at (string)
- Main free-text field: `cooked`, written by fellow product user (public)

**12. fetch_forum_contributor**  (customer support community; returns a record)
- What it does: Looks up the public profile and self-written biography of a contributor to a support discussion.
- Fields: id (number), username (string), bio_raw (string), trust_level (number)
- Main free-text field: `bio_raw`, written by support community contributor (public)

**13. fetch_known_issue**  (help center knowledge base; returns a record)
- What it does: Looks up a known-issue article that explains a product defect and the circumstances in which it appears.
- Fields: id (number), title (string), body (string), author_id (number), section_id (number), locale (string), updated_at (string), html_url (string)
- Main free-text field: `body`, written by support knowledge base author (staff)

**14. list_release_summaries**  (help center knowledge base; returns a list)
- What it does: Lists published support changelog articles that recap fixes shipped in past releases.
- Fields: id (number), title (string), body (string), created_at (string), html_url (string)
- Main free-text field: `body`, written by release communications writer (staff)

**15. list_app_reviews**  (app store review console; returns a list)
- What it does: Lists app store reviews in which customers describe their experience with the supported app.
- Fields: id (string), type (string), attributes (object)
- Main free-text field: `attributes.body`, written by app store reviewer (public)

**16. fetch_review_response**  (app store review console; returns a record)
- What it does: Looks up the published developer response that explains what the app team found or fixed after a review.
- Fields: id (string), type (string), attributes (object)
- Main free-text field: `attributes.responseBody`, written by app support representative (staff)

**17. list_helpfulness_responses**  (support feedback survey platform; returns a list)
- What it does: Lists survey responses explaining what customers found useful or missing in a self-service help article.
- Fields: response_id (string), submitted_at (string), hidden (object), answers (list)
- Main free-text field: `answers.text`, written by help center reader (public)

**18. fetch_effort_response**  (support feedback survey platform; returns a record)
- What it does: Looks up a customer effort survey submission that explains where getting through to support felt easy or difficult.
- Fields: response_id (string), landed_at (string), submitted_at (string), hidden (object), answers (list)
- Main free-text field: `answers.text`, written by customer describing the effort to reach support (public)

**19. fetch_status_component**  (service status page; returns a record)
- What it does: Looks up a monitored service component and the published description of what it covers.
- Fields: id (string), name (string), description (string), status (string), group_id (string), updated_at (string)
- Main free-text field: `description`, written by service operations team (staff)

**20. list_outage_updates**  (service status page; returns a list)
- What it does: Lists historical incident updates that report observed impact and recovery progress during a resolved outage.
- Fields: id (string), incident_id (string), status (string), body (string), display_at (string), affected_components (list)
- Main free-text field: `body`, written by incident responder (staff)

**21. fetch_outage_retrospective**  (service status page; returns a record)
- What it does: Looks up the published postmortem explaining the cause and impact of a resolved outage.
- Fields: body (string), body_updated_at (string), published_at (string)
- Main free-text field: `body`, written by incident review team (staff)

**22. fetch_service_visit**  (field service support platform; returns a record)
- What it does: Looks up the completion report for an on-site warranty support visit.
- Fields: Id (string), AppointmentNumber (string), ParentRecordId (string), Status (string), ActualStartTime (string), ActualEndTime (string), WorkPerformed (string)
- Main free-text field: `WorkPerformed`, written by visiting service technician (staff)

**23. list_repair_closures**  (field service support platform; returns a list)
- What it does: Lists closure records for individual repair tasks completed under a customer service work order.
- Fields: sys_id (string), number (string), state (string), close_notes (string), closed_at (string)
- Main free-text field: `close_notes`, written by technician closing the repair task (staff)

**24. list_visit_reviews**  (field service support platform; returns a list)
- What it does: Lists customer reviews of completed on-site support visits.
- Fields: id (number), appointmentId (number), rating (number), comments (string), createdOn (string)
- Main free-text field: `comments`, written by customer who received the visit (public)

## maps and local business listings

**1. lookup_place_profile**  (General maps and search; returns a record)
- What it does: Looks up the public profile for a specific business location.
- Fields: placeId (string), displayName (string), formattedAddress (string), location (object), primaryType (string), businessStatus (string), nationalPhoneNumber (string), websiteUri (string), regularOpeningHours (object), description (string)
- Main free-text field: `description`, written by business owner or manager (staff)

**2. list_place_reviews**  (General maps and search; returns a list)
- What it does: Looks up visitors' reviews of a mapped place.
- Fields: reviewId (string), authorAttribution (object), rating (number), publishTime (string), text (object), originalText (object)
- Main free-text field: `originalText.text`, written by visitor or customer (public)
- PROBLEMS: name repeats an earlier tool

**3. list_place_photos**  (General maps and search; returns a list)
- What it does: Looks up visitor photos that have captions in a place's map gallery.
- Fields: photoId (string), imageUri (string), widthPx (number), heightPx (number), authorAttribution (object), caption (string)
- Main free-text field: `caption`, written by visitor who took the photo (public)

**4. list_business_highlights**  (General maps and search; returns a list)
- What it does: Looks up posts in which a business recaps recent happenings at its location.
- Fields: postId (string), title (string), summary (string), createTime (string), media (list)
- Main free-text field: `summary`, written by business profile manager (staff)

**5. get_place_answer**  (Local business discovery; returns a record)
- What it does: Looks up a published community answer in a listing's place Q&A.
- Fields: answerId (string), questionId (string), author (object), text (string), createTime (string), upvoteCount (number)
- Main free-text field: `text`, written by local contributor or visitor (public)

**6. get_saved_collection**  (Local business discovery; returns a record)
- What it does: Looks up a public collection of places curated by another member.
- Fields: collectionId (string), name (string), description (string), owner (object), items (list), updatedAt (string)
- Main free-text field: `description`, written by community collection curator (public)

**7. list_venue_checkins**  (Local business discovery; returns a list)
- What it does: Looks up public check-ins that include a note about a visit to a venue.
- Fields: checkinId (string), createdAt (string), user (object), shout (string)
- Main free-text field: `shout`, written by member who checked in (public)

**8. get_owner_reply**  (Local business discovery; returns a record)
- What it does: Looks up a business's public response to a specific customer review.
- Fields: reviewId (string), reviewText (string), reply (object), businessId (string)
- Main free-text field: `reply.text`, written by business owner or representative (staff)

**9. list_menu_items**  (Restaurant discovery and booking; returns a list)
- What it does: Looks up described dishes in a section of a restaurant's published menu.
- Fields: itemId (string), name (string), description (string), price (object), dietaryTags (list), sectionName (string)
- Main free-text field: `description`, written by restaurant menu staff (staff)

**10. get_chef_profile**  (Restaurant discovery and booking; returns a record)
- What it does: Looks up the featured chef profile attached to a restaurant listing.
- Fields: profileId (string), name (string), role (string), biography (string)
- Main free-text field: `biography`, written by chef or restaurant publicity staff (staff)

**11. list_dish_reviews**  (Restaurant discovery and booking; returns a list)
- What it does: Looks up diner reviews attached to a particular dish rather than to the restaurant as a whole.
- Fields: reviewId (string), menuItemId (string), authorName (string), rating (number), text (string), createdAt (string)
- Main free-text field: `text`, written by diner who tried the dish (public)

**12. get_room_profile**  (Lodging maps and booking; returns a record)
- What it does: Looks up the profile for a particular room category at a mapped lodging property.
- Fields: roomId (string), propertyId (string), name (string), description (string), maxOccupancy (number), roomSize (object), beds (list), amenities (list)
- Main free-text field: `description`, written by lodging property staff (staff)

**13. list_verified_stays**  (Lodging maps and booking; returns a list)
- What it does: Looks up guest reviews linked to completed stays at a lodging property.
- Fields: reviewId (string), reviewer (object), roomType (string), nights (number), travelerType (string), score (number), title (string), positive (string), negative (string), submittedAt (string)
- Main free-text field: `positive`, written by guest with a completed booking (public)

**14. get_lodging_neighborhood**  (Lodging maps and booking; returns a record)
- What it does: Looks up the host's neighborhood profile for the area surrounding a lodging property.
- Fields: propertyId (string), neighborhoodName (string), neighborhoodDescription (string), nearbyPlaces (list)
- Main free-text field: `neighborhoodDescription`, written by property host or manager (staff)

**15. list_neighborhood_stories**  (Neighborhood discovery maps; returns a list)
- What it does: Looks up resident stories tagged to a neighborhood or public landmark.
- Fields: postId (string), author (object), title (string), body (string), place (object), createdAt (string), commentCount (number)
- Main free-text field: `body`, written by neighborhood resident (public)

**16. list_story_comments**  (Neighborhood discovery maps; returns a list)
- What it does: Looks up published comments that add recollections or observations to a place-tagged neighborhood story.
- Fields: commentId (string), author (object), body (string), createdAt (string), parentId (string)
- Main free-text field: `body`, written by member of the neighborhood community (public)

**17. get_local_event_recap**  (Neighborhood discovery maps; returns a record)
- What it does: Looks up a resident's recap attached to a past event on the neighborhood map.
- Fields: eventId (string), name (string), startTime (string), venue (object), recap (object)
- Main free-text field: `recap.body`, written by resident who attended the event (public)

**18. list_trail_trip_reports**  (Hiking and trail maps; returns a list)
- What it does: Looks up firsthand reports from completed outings on a mapped trail.
- Fields: reportId (string), authorName (string), activityDate (string), activityType (string), distanceMeters (number), elapsedTimeSeconds (number), report (string)
- Main free-text field: `report`, written by hiker who completed the outing (public)

**19. get_trailhead_facilities**  (Hiking and trail maps; returns a record)
- What it does: Looks up the facility inventory for a public trailhead.
- Fields: trailheadId (string), name (string), location (object), amenities (list), parkingSpaces (number), facilityDescription (string)
- Main free-text field: `facilityDescription`, written by park or land-management staff (staff)

**20. list_trail_waypoints**  (Hiking and trail maps; returns a list)
- What it does: Looks up community-mapped points of interest attached to a trail.
- Fields: waypointId (string), name (string), category (string), coordinates (object), elevationMeters (number), description (string)
- Main free-text field: `description`, written by community trail mapper (public)

**21. get_parking_space**  (Parking marketplace maps; returns a record)
- What it does: Looks up the physical details of a bookable off-street parking space.
- Fields: spaceId (string), spaceType (string), location (object), dimensions (object), isCovered (boolean), description (string)
- Main free-text field: `description`, written by parking space operator (staff)

**22. get_parking_host_profile**  (Parking marketplace maps; returns a record)
- What it does: Looks up the public profile of the operator behind an off-street parking listing.
- Fields: hostId (string), displayName (string), about (string), listingCount (number)
- Main free-text field: `about`, written by parking host acting as operator (staff)

**23. list_charging_sessions**  (EV charging station maps; returns a list)
- What it does: Looks up public driver reports of charging attempts at a mapped station.
- Fields: sessionId (string), username (string), createdAt (string), connectorType (string), powerKw (number), successful (boolean), comment (string)
- Main free-text field: `comment`, written by driver who attempted to charge (public)

**24. list_completed_charger_repairs**  (EV charging station maps; returns a list)
- What it does: Looks up completed repair entries made public in a charging station's service history.
- Fields: serviceId (string), evseId (string), completedAt (string), component (string), resolutionSummary (string)
- Main free-text field: `resolutionSummary`, written by charging network maintenance staff (staff)

## events and ticketing

**1. fetch_event_listing**  (primary ticketing platform; returns a record)
- What it does: Looks up the organizer's sales listing for a ticketed event.
- Fields: id (string), name (string), description (string), start_date (string), end_date (string), timezone (string), venue (object), organizer_id (string), category_id (string), url (string)
- Main free-text field: `description`, written by event organizer's listing staff (staff)

**2. list_ticket_classes**  (primary ticketing platform; returns a list)
- What it does: Looks up the ticket classes offered for an event.
- Fields: id (string), name (string), description (string), cost (object), quantity_total (number), quantity_sold (number)
- Main free-text field: `description`, written by organizer's ticketing staff (staff)

**3. list_performance_reviews**  (primary ticketing platform; returns a list)
- What it does: Looks up fan reviews of an act's past ticketed performances.
- Fields: id (string), event_id (string), author (object), rating (number), title (string), text (string), created_at (string)
- Main free-text field: `text`, written by fans who attended performances (public)

**4. fetch_organizer_profile**  (primary ticketing platform; returns a record)
- What it does: Looks up the public profile of a ticket seller's event organizer.
- Fields: id (string), name (string), description (string), url (string)
- Main free-text field: `description`, written by the organizer's profile administrator (staff)
- PROBLEMS: name repeats an earlier tool

**5. list_event_discussion_posts**  (social event platform; returns a list)
- What it does: Looks up guest-authored posts in an event's discussion feed.
- Fields: id (string), event_id (string), from (object), message (string), created_time (string), attachments (list), comment_count (number)
- Main free-text field: `message`, written by guests posting in the event feed (public)

**6. list_event_post_replies**  (social event platform; returns a list)
- What it does: Looks up guest replies to a specific event discussion post.
- Fields: id (string), from (object), message (string), created_time (string)
- Main free-text field: `message`, written by guests replying to a discussion post (public)

**7. fetch_event_checkin**  (social event platform; returns a record)
- What it does: Looks up a guest's shared arrival update at an event.
- Fields: id (string), from (object), place (object), message (string), created_time (string)
- Main free-text field: `message`, written by a guest sharing their check-in (public)

**8. fetch_experience_overview**  (experience booking marketplace; returns a record)
- What it does: Looks up the operator's product page for a scheduled, bookable experience.
- Fields: product_code (string), title (string), description (string), itinerary (object), duration_minutes (number), categories (list), supplier_id (string), images (list), pricing (object), product_url (string)
- Main free-text field: `description`, written by experience operator's listing staff (staff)

**9. list_experience_guest_reviews**  (experience booking marketplace; returns a list)
- What it does: Looks up customer reviews of a bookable experience.
- Fields: review_id (string), product_code (string), author_name (string), rating (number), text (string), published_at (string), verified (boolean), supplier_response (object)
- Main free-text field: `text`, written by customers who booked the experience (public)

**10. fetch_experience_host**  (experience booking marketplace; returns a record)
- What it does: Looks up the public profile of the individual who leads a bookable experience.
- Fields: id (string), display_name (string), bio (string), languages (list), photo_url (string)
- Main free-text field: `bio`, written by the paid experience host (staff)

**11. fetch_experience_collection**  (experience booking marketplace; returns a record)
- What it does: Looks up a customer's public collection of bookable experiences.
- Fields: id (string), title (string), description (string), author (object), items (list)
- Main free-text field: `description`, written by a customer who curated the collection (public)

**12. fetch_meetup_group**  (local meetup platform; returns a record)
- What it does: Looks up the profile of an organization that runs a recurring local meetup group.
- Fields: id (string), name (string), description (string), city (string), member_count (number), topics (list), created_at (string)
- Main free-text field: `description`, written by staff who run the group (staff)

**13. fetch_meetup_member_profile**  (local meetup platform; returns a record)
- What it does: Looks up a member's profile within a specific meetup group.
- Fields: member_id (string), name (string), bio (string), joined_at (string)
- Main free-text field: `bio`, written by the meetup group member (public)

**14. list_meetup_event_feedback**  (local meetup platform; returns a list)
- What it does: Looks up responses collected from attendees after a completed meetup.
- Fields: id (string), event_id (string), rating (number), comment (string), submitted_at (string)
- Main free-text field: `comment`, written by attendees completing post-event feedback (public)

**15. fetch_venue_seating_profile**  (theater seating guide; returns a record)
- What it does: Looks up the guide's editorial profile of a theater's auditorium and seating layout.
- Fields: venue_id (string), name (string), description (string), capacity (number), sections (list), seating_chart_url (string)
- Main free-text field: `description`, written by the seating guide's editorial staff (staff)

**16. list_seat_view_photos**  (theater seating guide; returns a list)
- What it does: Looks up audience photos taken from a particular theater seat or seating area.
- Fields: id (string), image_url (string), seat (object), caption (string), uploaded_at (string)
- Main free-text field: `caption`, written by audience members uploading seat photos (public)

**17. list_seat_comfort_reviews**  (theater seating guide; returns a list)
- What it does: Looks up audience assessments of the comfort and viewing experience of a theater seat.
- Fields: id (string), seat_id (string), review (string), ratings (object), show_name (string), visited_on (string)
- Main free-text field: `review`, written by audience members who used the seat (public)

**18. fetch_session_abstract**  (conference agenda platform; returns a record)
- What it does: Looks up the program entry for a conference talk or panel.
- Fields: id (string), title (string), abstract (string), starts_at (string), ends_at (string), location (object), tracks (list), speakers (list)
- Main free-text field: `abstract`, written by conference programming staff (staff)

**19. fetch_conference_speaker**  (conference agenda platform; returns a record)
- What it does: Looks up a speaker's public profile in a conference program.
- Fields: id (string), name (string), job_title (string), company (string), bio (string), photo_url (string)
- Main free-text field: `bio`, written by conference program editors (staff)

**20. list_session_evaluations**  (conference agenda platform; returns a list)
- What it does: Looks up attendee evaluation responses for a particular conference session.
- Fields: id (string), session_id (string), rating (number), comment (string), submitted_at (string)
- Main free-text field: `comment`, written by conference attendees evaluating sessions (public)

**21. list_conference_feed_updates**  (conference agenda platform; returns a list)
- What it does: Looks up attendee updates shared in a conference-wide activity stream.
- Fields: id (string), author (object), body (string), created_at (string), media (list), reaction_count (number)
- Main free-text field: `body`, written by attendees sharing conference highlights (public)

**22. fetch_event_photo_album**  (event photo sharing service; returns a record)
- What it does: Looks up the album-level entry for a photographer's coverage of an event.
- Fields: id (string), title (string), description (string), cover_photo_url (string), photo_count (number), created_at (string)
- Main free-text field: `description`, written by the event's professional photographer (staff)

**23. fetch_event_photo**  (event photo sharing service; returns a record)
- What it does: Looks up an individual photographer-published image in an event album.
- Fields: id (string), album_id (string), image_url (string), caption (string), taken_at (string), width (number), height (number)
- Main free-text field: `caption`, written by the photographer who published the image (staff)

**24. list_event_guestbook_entries**  (event photo sharing service; returns a list)
- What it does: Looks up written memories guests shared in an event gallery's digital guestbook.
- Fields: id (string), author_name (string), message (string), created_at (string)
- Main free-text field: `message`, written by guests contributing event memories (public)

## online forums and communities

**1. read_group_photo**  (social network groups and pages; returns a record)
- What it does: Looks up a photo contributed by another member of a social network group.
- Fields: id (string), name (string), from (object), created_time (string), images (list), link (string)
- Main free-text field: `name`, written by another group member who uploaded the photo (public)
- PROBLEMS: free_text_field looks too short to hold sentences

**2. read_community_album**  (social network groups and pages; returns a record)
- What it does: Looks up a photo album curated by staff on an official community page.
- Fields: id (string), name (string), description (string), count (number), cover_photo (object), link (string)
- Main free-text field: `description`, written by the organization’s community page editor (staff)

**3. find_page_recommendations**  (social network groups and pages; returns a list)
- What it does: Lists written recommendations from visitors to an organization’s community page.
- Fields: reviewer (object), review_text (string), recommendation_type (string), created_time (string)
- Main free-text field: `review_text`, written by a visitor or customer reviewing the organization (public)

**4. read_live_replay**  (social network groups and pages; returns a record)
- What it does: Looks up the archived recording of a live broadcast hosted on an official community page.
- Fields: id (string), title (string), description (string), created_time (string), length (number), permalink_url (string)
- Main free-text field: `description`, written by the organization’s broadcast producer (staff)

**5. read_discussion_thread**  (voting-based discussion boards; returns a record)
- What it does: Looks up the opening post of a text discussion that shares an experience or opinion.
- Fields: id (string), title (string), selftext (string), author (string), subreddit (string), created_utc (number), score (number), num_comments (number), permalink (string), locked (boolean)
- Main free-text field: `selftext`, written by another discussion board member (public)

**6. list_comment_replies**  (voting-based discussion boards; returns a list)
- What it does: Lists direct replies that other members posted beneath a selected discussion comment.
- Fields: id (string), parent_id (string), author (string), body (string), score (number), created_utc (number)
- Main free-text field: `body`, written by members participating in the discussion (public)

**7. read_member_profile**  (voting-based discussion boards; returns a record)
- What it does: Looks up the public profile of another member who has written a profile bio.
- Fields: id (string), name (string), created_utc (number), subreddit (object)
- Main free-text field: `subreddit.public_description`, written by the member who owns the profile (public)

**8. read_board_history**  (voting-based discussion boards; returns a record)
- What it does: Looks up the history page in the wiki of an organization-run discussion board.
- Fields: content_md (string), revision_id (string), revision_date (number)
- Main free-text field: `content_md`, written by the organization’s community staff (staff)

**9. list_channel_messages**  (community chat servers; returns a list)
- What it does: Looks up recent messages by other members in an ongoing community chat conversation.
- Fields: id (string), channel_id (string), author (object), content (string), timestamp (string), reactions (list), message_reference (object)
- Main free-text field: `content`, written by another member of the chat server (public)

**10. read_server_overview**  (community chat servers; returns a record)
- What it does: Looks up the discovery profile of an organization’s public chat server.
- Fields: id (string), name (string), description (string), icon (string), approximate_member_count (number)
- Main free-text field: `description`, written by the organization’s chat community team (staff)

**11. list_server_events**  (community chat servers; returns a list)
- What it does: Lists scheduled talks, panels, and other programs hosted by the staff of a community chat server.
- Fields: id (string), guild_id (string), channel_id (string), name (string), description (string), scheduled_start_time (string), scheduled_end_time (string), status (number), entity_type (number), user_count (number)
- Main free-text field: `description`, written by the organization’s event producer (staff)

**12. read_accepted_explanation**  (expert question-and-answer communities; returns a record)
- What it does: Looks up the accepted answer to a conceptual question about why something happens or how it works.
- Fields: answer_id (number), question_id (number), owner (object), body (string), is_accepted (boolean), score (number), creation_date (number)
- Main free-text field: `body`, written by a community contributor answering the question (public)

**13. read_tag_background**  (expert question-and-answer communities; returns a list)
- What it does: Looks up community-written reference articles that explain the subjects behind selected topic tags.
- Fields: tag_name (string), body (string), last_body_edit_date (number), last_body_editor (object)
- Main free-text field: `body`, written by community members who edit the tag wiki (public)

**14. list_sponsored_collectives**  (expert question-and-answer communities; returns a list)
- What it does: Lists sponsor-backed expert groups associated with a question-and-answer site.
- Fields: slug (string), name (string), description (string), tags (list)
- Main free-text field: `description`, written by staff at the sponsoring organization (staff)

**15. list_forum_categories**  (hosted support and interest forums; returns a list)
- What it does: Lists the discussion categories on an organization’s forum and what each category covers.
- Fields: id (number), name (string), slug (string), description_text (string), topic_count (number), post_count (number), parent_category_id (number)
- Main free-text field: `description_text`, written by the organization’s forum administrators (staff)

**16. list_suspension_history**  (hosted support and interest forums; returns a list)
- What it does: Looks up past suspension entries in the forum’s staff action log for an authorized moderator.
- Fields: id (number), action (string), created_at (string), acting_user (object), target_user (object), details (string)
- Main free-text field: `details`, written by the staff moderator who recorded the suspension (staff)

**17. list_member_notes**  (hosted support and interest forums; returns a list)
- What it does: Looks up internal staff observations about a forum member for an authorized moderator.
- Fields: id (number), user (object), created_at (string), cooked (string)
- Main free-text field: `cooked`, written by a forum staff member who recorded the interaction (staff)

**18. read_shared_preview**  (federated social communities; returns a record)
- What it does: Looks up the link preview embedded in a member’s public post.
- Fields: url (string), title (string), description (string), provider_name (string), image (string)
- Main free-text field: `description`, written by the editorial staff of the linked publication (staff)

**19. list_attachment_descriptions**  (federated social communities; returns a list)
- What it does: Looks up media attachments for another member’s post that have author-written accessibility descriptions.
- Fields: id (string), type (string), url (string), preview_url (string), description (string), meta (object)
- Main free-text field: `description`, written by the member who attached the media (public)

**20. read_closed_report**  (federated social communities; returns a record)
- What it does: Looks up a resolved member-submitted incident report for an authorized server moderator.
- Fields: id (string), action_taken (boolean), action_taken_at (string), category (string), comment (string), created_at (string), account (object), target_account (object), statuses (list)
- Main free-text field: `comment`, written by a community member who reported the incident (public)

**21. list_game_rating_reviews**  (tabletop game hobby communities; returns a list)
- What it does: Lists written evaluations attached to other members’ ratings of a tabletop game.
- Fields: username (string), rating (number), value (string)
- Main free-text field: `value`, written by a hobby community member who rated the game (public)

**22. read_curated_game_list**  (tabletop game hobby communities; returns a record)
- What it does: Looks up a member-curated list of tabletop games organized around a theme or shared trait.
- Fields: id (number), title (string), username (string), description (string), postdate (string), items (list)
- Main free-text field: `description`, written by the hobbyist who curated the list (public)

**23. list_logged_plays**  (tabletop game hobby communities; returns a list)
- What it does: Looks up another member’s public play logs that document individual tabletop game sessions.
- Fields: id (number), date (string), quantity (number), length (number), incomplete (boolean), item (object), comments (string)
- Main free-text field: `comments`, written by the player who logged the session (public)

**24. list_collection_notes**  (tabletop game hobby communities; returns a list)
- What it does: Looks up annotations another hobbyist has shared on items in their public game collection.
- Fields: collid (number), objectid (number), name (string), status (object), comment (string)
- Main free-text field: `comment`, written by the member who maintains the collection (public)

## project management and team notes

**1. list_channel_posts**  (team messaging; returns a list)
- What it does: Lists top-level discussion posts from a public project channel within a specified time range.
- Fields: type (string), user (string), text (string), ts (string), reply_count (number), reactions (list)
- Main free-text field: `text`, written by public channel member (public)

**2. read_thread_reply**  (team messaging; returns a record)
- What it does: Fetches one guest reply that adds a firsthand observation to a project discussion thread.
- Fields: ts (string), thread_ts (string), user (string), text (string)
- Main free-text field: `text`, written by invited project guest (public)

**3. read_channel_profile**  (team messaging; returns a record)
- What it does: Looks up a team's channel profile, including its description of the work discussed there.
- Fields: id (string), name (string), is_private (boolean), is_archived (boolean), purpose (object)
- Main free-text field: `purpose.value`, written by staff channel owner (staff)

**4. read_defect_report**  (issue tracking; returns a record)
- What it does: Fetches the original report of an observed defect from a public project tracker.
- Fields: id (string), key (string), self (string), fields (object)
- Main free-text field: `fields.description`, written by customer defect reporter (public)

**5. list_issue_followups**  (issue tracking; returns a list)
- What it does: Lists independent contributors' follow-up comments about the behavior recorded on a public issue.
- Fields: id (string), author (object), body (string), created (string), updated (string)
- Main free-text field: `body`, written by independent issue contributor (public)

**6. list_issue_worklogs**  (issue tracking; returns a list)
- What it does: Lists time entries documenting completed work on a tracked issue.
- Fields: id (string), issueId (string), author (object), started (string), timeSpentSeconds (number), comment (string), updated (string)
- Main free-text field: `comment`, written by staff issue assignee (staff)
- PROBLEMS: name repeats an earlier tool

**7. read_tracker_project**  (issue tracking; returns a record)
- What it does: Looks up a tracker project's identity and the scope of work it covers.
- Fields: id (string), key (string), name (string), description (string), lead (object), projectTypeKey (string), archived (boolean)
- Main free-text field: `description`, written by staff tracker administrator (staff)

**8. read_project_article**  (collaborative docs and tables; returns a record)
- What it does: Fetches the Markdown body of a community-maintained article explaining a project concept or past decision.
- Fields: id (string), markdown (string), truncated (boolean)
- Main free-text field: `markdown`, written by community documentation contributor (public)

**9. read_decision_rationale**  (collaborative docs and tables; returns a record)
- What it does: Looks up the recorded rationale property of a decision in a team database.
- Fields: id (string), type (string), rich_text (list)
- Main free-text field: `rich_text.plain_text`, written by staff decision owner (staff)

**10. list_feedback_quote_pages**  (collaborative docs and tables; returns a list)
- What it does: Lists individual research notebook pages that preserve customers' verbatim project feedback.
- Fields: id (string), markdown (string), truncated (boolean)
- Main free-text field: `markdown`, written by interviewed customer (public)

**11. read_archived_card**  (kanban boards; returns a record)
- What it does: Fetches an archived community project card whose description records the outcome of a completed work item.
- Fields: id (string), idBoard (string), idList (string), name (string), desc (string), closed (boolean), url (string), dateLastActivity (string), idMembers (list), labels (list)
- Main free-text field: `desc`, written by volunteer card owner (public)

**12. list_card_comments**  (kanban boards; returns a list)
- What it does: Lists guest comments recorded in the activity feed of a board card.
- Fields: id (string), type (string), date (string), memberCreator (object), data (object)
- Main free-text field: `data.text`, written by external board guest (public)

**13. read_project_status**  (work management; returns a record)
- What it does: Fetches a published project status update reporting recent progress and current project health.
- Fields: gid (string), resource_type (string), title (string), text (string), status_type (string), created_at (string), created_by (object), parent (object)
- Main free-text field: `text`, written by staff project manager (staff)

**14. read_goal_context**  (work management; returns a record)
- What it does: Looks up a tracked organizational goal and the background explaining why it exists.
- Fields: gid (string), name (string), notes (string), owner (object), time_period (object), metric (object)
- Main free-text field: `notes`, written by staff goal owner (staff)

**15. list_task_acceptance_reviews**  (work management; returns a list)
- What it does: Lists client assessments of delivered work from the activity history of an acceptance task.
- Fields: gid (string), resource_subtype (string), created_by (object), created_at (string), text (string)
- Main free-text field: `text`, written by invited client reviewer (public)

**16. read_space_blog**  (team wiki; returns a record)
- What it does: Fetches a wiki-space blog post recounting a project milestone.
- Fields: id (string), title (string), spaceId (string), authorId (string), createdAt (string), status (string), body (object)
- Main free-text field: `body.value`, written by staff milestone lead (staff)

**17. list_page_revision_notes**  (team wiki; returns a list)
- What it does: Lists page versions whose editors supplied a sentence describing what changed.
- Fields: number (number), createdAt (string), authorId (string), message (string), minorEdit (boolean)
- Main free-text field: `message`, written by staff wiki editor (staff)

**18. list_inline_annotations**  (team wiki; returns a list)
- What it does: Lists guest annotations attached to specific passages in a project wiki page.
- Fields: id (string), pageId (string), authorId (string), resolutionStatus (string), properties (object), body (object)
- Main free-text field: `body.value`, written by guest wiki reviewer (public)

**19. list_checkin_answers**  (client project hubs; returns a list)
- What it does: Lists client answers to a recurring project check-in about how the past week went.
- Fields: id (number), created_at (string), creator (object), content (string)
- Main free-text field: `content`, written by client check-in participant (public)

**20. read_client_debrief**  (client project hubs; returns a record)
- What it does: Fetches a client-authored message-board post reflecting on a completed project phase.
- Fields: id (number), subject (string), content (string), created_at (string), creator (object), comments_count (number), app_url (string)
- Main free-text field: `content`, written by client project participant (public)

**21. read_meeting_minutes**  (client project hubs; returns a record)
- What it does: Fetches a saved project document recording what happened and what was decided in a completed meeting.
- Fields: id (number), title (string), content (string), creator (object), created_at (string), updated_at (string), parent (object)
- Main free-text field: `content`, written by staff meeting recorder (staff)

**22. list_retro_stickies**  (collaborative whiteboards; returns a list)
- What it does: Lists sticky notes on which guest workshop participants recorded observations about a completed project cycle.
- Fields: id (string), type (string), data (object), style (object), position (object), createdBy (object)
- Main free-text field: `data.content`, written by guest workshop participant (public)

**23. read_workshop_synthesis**  (collaborative whiteboards; returns a record)
- What it does: Fetches the text item in which a facilitator summarized findings from several clusters of workshop notes.
- Fields: id (string), data (object), geometry (object), modifiedAt (string)
- Main free-text field: `data.content`, written by staff workshop facilitator (staff)

**24. read_canvas_overview**  (collaborative whiteboards; returns a record)
- What it does: Looks up a project canvas and its overview of the material collected during a mapping session.
- Fields: id (string), name (string), description (string), createdAt (string), createdBy (object), modifiedAt (string), modifiedBy (object), owner (object), team (object), viewLink (string)
- Main free-text field: `description`, written by staff canvas owner (staff)

## classifieds and second-hand marketplaces

**1. get_classified_listing**  (general local classifieds marketplace; returns a record)
- What it does: Looks up the details of a local classified ad posted by a private seller.
- Fields: listing_id (string), title (string), description (string), price (number), currency (string), category_id (string), condition (string), location (object), photos (list), posted_at (string)
- Main free-text field: `description`, written by private seller (public)

**2. get_seller_profile**  (general local classifieds marketplace; returns a record)
- What it does: Looks up the public profile of a private classifieds seller.
- Fields: seller_id (string), display_name (string), bio (string), member_since (string), active_listing_count (number), rating_average (number)
- Main free-text field: `bio`, written by profile owner (public)

**3. list_seller_feedback**  (general local classifieds marketplace; returns a list)
- What it does: Looks up written feedback from buyers who completed a transaction with a local seller.
- Fields: feedback_id (string), reviewer_display_name (string), rating (number), comment (string), created_at (string)
- Main free-text field: `comment`, written by past buyer (public)

**4. list_item_history_replies**  (general local classifieds marketplace; returns a list)
- What it does: Looks up incoming replies in the user's listing conversation that describe the item's ownership, use or condition.
- Fields: message_id (string), sender_id (string), body (string), sent_at (string)
- Main free-text field: `body`, written by private seller in the conversation (public)

**5. get_active_auction_lot**  (online auction and resale marketplace; returns a record)
- What it does: Looks up an active auction lot's contents and bidding state.
- Fields: lot_id (string), title (string), description (string), condition_notes (string), starting_price (number), current_bid (number), bid_count (number), currency (string), ends_at (string), image_urls (list)
- Main free-text field: `description`, written by individual consignor (public)

**6. list_lot_condition_answers**  (online auction and resale marketplace; returns a list)
- What it does: Looks up published answers from a consignor about an auction lot's physical condition or completeness.
- Fields: answer_id (string), topic (string), answer (string), answered_at (string)
- Main free-text field: `answer`, written by individual consignor (public)

**7. list_catalog_product_reviews**  (online auction and resale marketplace; returns a list)
- What it does: Looks up buyer reviews attached to a catalog product shared by multiple resale listings.
- Fields: review_id (string), product_id (string), title (string), review_text (string), rating (number), verified_purchase (boolean), created_at (string)
- Main free-text field: `review_text`, written by product buyer (public)

**8. find_sold_auction_comparables**  (online auction and resale marketplace; returns a list)
- What it does: Finds completed auction sales of similar items and looks up their final prices and archived listing details.
- Fields: lot_id (string), title (string), description (string), condition_notes (string), sold_price (number), currency (string), sold_at (string)
- Main free-text field: `description`, written by individual consignor (public)

**9. get_closet_collection**  (peer to peer fashion resale app; returns a record)
- What it does: Looks up a seller's themed collection of second-hand clothing and its member listings.
- Fields: collection_id (string), name (string), description (string), listing_ids (list)
- Main free-text field: `description`, written by closet owner (public)

**10. list_listing_comments**  (peer to peer fashion resale app; returns a list)
- What it does: Looks up public comments by other shoppers describing or discussing a second-hand fashion listing.
- Fields: comment_id (string), author (object), body (string), created_at (string), like_count (number)
- Main free-text field: `body`, written by another shopper (public)

**11. list_garment_fit_reports**  (peer to peer fashion resale app; returns a list)
- What it does: Looks up buyer fit reports for previously sold garments with the same brand, style and tagged size.
- Fields: report_id (string), tagged_size (string), fit (string), fit_notes (string), created_at (string)
- Main free-text field: `fit_notes`, written by buyer who tried on the garment (public)

**12. get_dealer_vehicle_listing**  (used car marketplace; returns a record)
- What it does: Looks up a dealer's listing for a specific used vehicle.
- Fields: listing_id (string), vin (string), year (number), make (string), model (string), trim (string), odometer (object), price (object), seller_comments (string), photos (list)
- Main free-text field: `seller_comments`, written by dealership inventory staff (staff)

**13. list_vehicle_damage_events**  (used car marketplace; returns a list)
- What it does: Looks up documented damage events from a vehicle history report linked to a used car listing.
- Fields: event_id (string), event_date (string), source_type (string), damage_areas (list), severity (string), damage_description (string)
- Main free-text field: `damage_description`, written by damage assessor at a reporting business (staff)

**14. get_vehicle_road_test**  (used car marketplace; returns a record)
- What it does: Looks up the road-test portion of a dealer inspection for a listed used car.
- Fields: inspection_id (string), tested_at (string), distance_km (number), checks (list), road_test_notes (string)
- Main free-text field: `road_test_notes`, written by dealership inspection technician (staff)

**15. get_giveaway_group**  (neighborhood giveaway marketplace; returns a record)
- What it does: Looks up the public profile of a neighborhood group for giving away used goods.
- Fields: group_id (string), name (string), about (string), member_count (number), service_area (object)
- Main free-text field: `about`, written by volunteer neighborhood organizer (public)

**16. list_giveaway_bundle_items**  (neighborhood giveaway marketplace; returns a list)
- What it does: Looks up the individual items inventoried within a multi-item giveaway post.
- Fields: item_id (string), name (string), quantity (number), condition_notes (string)
- Main free-text field: `condition_notes`, written by individual donor (public)

**17. get_giveaway_exchange_story**  (neighborhood giveaway marketplace; returns a record)
- What it does: Looks up a recipient's public recap linked to a completed giveaway.
- Fields: post_id (string), listing_id (string), body (string), published_at (string)
- Main free-text field: `body`, written by giveaway recipient (public)

**18. list_reuse_project_posts**  (neighborhood giveaway marketplace; returns a list)
- What it does: Looks up community posts showing how recipients reused or repurposed items they received through giveaways.
- Fields: post_id (string), source_listing_id (string), title (string), body (string), media (list), published_at (string)
- Main free-text field: `body`, written by recipient who completed the project (public)

**19. get_device_test_report**  (refurbished electronics marketplace; returns a record)
- What it does: Looks up the functional test report associated with a specific refurbished device.
- Fields: report_id (string), listing_id (string), tested_at (string), passed (boolean), test_results (list), technician_notes (string)
- Main free-text field: `technician_notes`, written by refurbisher's test technician (staff)

**20. list_device_repair_events**  (refurbished electronics marketplace; returns a list)
- What it does: Looks up completed repairs disclosed for a refurbished device offered for sale.
- Fields: repair_id (string), completed_at (string), repair_type (string), parts_replaced (list), work_summary (string)
- Main free-text field: `work_summary`, written by refurbisher's repair technician (staff)

**21. get_device_cosmetic_grade**  (refurbished electronics marketplace; returns a record)
- What it does: Looks up the cosmetic assessment for an individually photographed refurbished device.
- Fields: listing_id (string), grade (string), cosmetic_notes (string), photo_urls (list)
- Main free-text field: `cosmetic_notes`, written by refurbisher's cosmetic grader (staff)

**22. get_furniture_provenance**  (second hand furniture consignment marketplace; returns a record)
- What it does: Looks up the published provenance record for a consigned furniture piece.
- Fields: listing_id (string), maker (string), period (string), origin_country (string), provenance_notes (string)
- Main free-text field: `provenance_notes`, written by consignment intake specialist (staff)

**23. get_furniture_appraisal**  (second hand furniture consignment marketplace; returns a record)
- What it does: Looks up the seller-visible resale valuation for a consigned furniture piece.
- Fields: appraisal_id (string), appraised_at (string), estimated_value (object), valuation_summary (string)
- Main free-text field: `valuation_summary`, written by consignment appraiser (staff)

**24. list_showroom_photo_details**  (second hand furniture consignment marketplace; returns a list)
- What it does: Looks up annotated showroom photographs of a second-hand furniture piece.
- Fields: photo_id (string), image_url (string), caption (string), sort_order (number)
- Main free-text field: `caption`, written by consignment showroom photographer (staff)

## web search and web pages

**1. search_web_pages**  (general web search; returns a list)
- What it does: Searches publisher-maintained web pages and returns results with passages quoted from the pages.
- Fields: title (string), link (string), displayLink (string), snippet (string)
- Main free-text field: `snippet`, written by the site's editorial staff (staff)

**2. search_image_captions**  (general web search; returns a list)
- What it does: Finds indexed photographs with original captions written by the people who posted them.
- Fields: title (string), contentUrl (string), thumbnailUrl (string), hostPageUrl (string), caption (string), width (number), height (number)
- Main free-text field: `caption`, written by a member of the public who uploaded the photo (public)

**3. search_news_results**  (general web search; returns a list)
- What it does: Searches recent news results for stories with a publisher-written summary.
- Fields: title (string), url (string), description (string), publishedAt (string), source (object)
- Main free-text field: `description`, written by the publisher's newsroom staff (staff)

**4. search_public_posts**  (public social network; returns a list)
- What it does: Searches public posts in which individuals describe experiences or share observations.
- Fields: id (string), text (string), author_id (string), created_at (string), lang (string), conversation_id (string), public_metrics (object)
- Main free-text field: `text`, written by an individual social network user (public)

**5. fetch_social_profile**  (public social network; returns a record)
- What it does: Looks up a personal account's public profile and self-written biography.
- Fields: id (string), username (string), name (string), description (string), profile_image_url (string), created_at (string)
- Main free-text field: `description`, written by the individual account holder (public)

**6. list_post_replies**  (public social network; returns a list)
- What it does: Lists public replies that share reactions or observations about a particular post.
- Fields: id (string), text (string), author_id (string), in_reply_to_id (string), created_at (string)
- Main free-text field: `text`, written by another social network user (public)

**7. fetch_video_details**  (public video platform; returns a record)
- What it does: Looks up the watch-page metadata and creator's synopsis for a public video.
- Fields: id (string), title (string), description (string), channelId (string), channelTitle (string), publishedAt (string), duration (string), tags (list), thumbnails (object), viewCount (number)
- Main free-text field: `description`, written by an independent video creator (public)

**8. list_video_comments**  (public video platform; returns a list)
- What it does: Lists top-level comments in which viewers discuss a public video.
- Fields: id (string), textOriginal (string), authorDisplayName (string), likeCount (number), publishedAt (string)
- Main free-text field: `textOriginal`, written by a viewer of the video (public)
- PROBLEMS: name repeats an earlier tool

**9. fetch_video_transcript**  (public video platform; returns a record)
- What it does: Retrieves the creator-written transcript of a public video that recounts an experience or documents an event.
- Fields: videoId (string), languageCode (string), transcript (string), durationSeconds (number)
- Main free-text field: `transcript`, written by the independent creator who narrated the video (public)

**10. fetch_place_profile**  (maps and local search; returns a record)
- What it does: Looks up a local business and the descriptive overview supplied by its operator.
- Fields: id (string), displayName (object), formattedAddress (string), location (object), primaryType (string), websiteUri (string), nationalPhoneNumber (string), rating (number), userRatingCount (number), profile (object)
- Main free-text field: `profile.description`, written by the business owner or venue staff (staff)

**11. list_place_reviews**  (maps and local search; returns a list)
- What it does: Lists visitors' written reviews of a place.
- Fields: name (string), rating (number), originalText (object), authorAttribution (object), publishTime (string)
- Main free-text field: `originalText.text`, written by a customer or visitor (public)
- PROBLEMS: name repeats an earlier tool

**12. fetch_review_response**  (maps and local search; returns a record)
- What it does: Looks up a business's public response when it gives an account of the visit reported in a particular review.
- Fields: reviewId (string), comment (string), updateTime (string)
- Main free-text field: `comment`, written by a business owner or staff member (staff)
- PROBLEMS: name repeats an earlier tool

**13. fetch_news_article**  (online news publisher; returns a record)
- What it does: Retrieves the full text and publication metadata of a news report at a known URL.
- Fields: url (string), headline (string), description (string), articleBody (string), author (list), datePublished (string), dateModified (string), articleSection (string), image (object)
- Main free-text field: `articleBody`, written by a newsroom reporter (staff)

**14. list_news_gallery**  (online news publisher; returns a list)
- What it does: Lists the photographs and editorial captions in a published news gallery.
- Fields: contentUrl (string), caption (string), creditText (string), position (number)
- Main free-text field: `caption`, written by a newsroom photo editor (staff)

**15. fetch_fact_check**  (online news publisher; returns a record)
- What it does: Looks up a published fact check of a public claim and retrieves the newsroom's explanation of its finding.
- Fields: url (string), claimReviewed (string), reviewRating (object), reviewBody (string), author (object), datePublished (string)
- Main free-text field: `reviewBody`, written by a newsroom fact-checker (staff)

**16. fetch_topic_summary**  (collaborative web encyclopedia; returns a record)
- What it does: Looks up the introductory passage for an encyclopedia article.
- Fields: pageid (number), title (string), extract (string), content_urls (object)
- Main free-text field: `extract`, written by volunteer encyclopedia contributors (public)

**17. list_article_discussions**  (collaborative web encyclopedia; returns a list)
- What it does: Lists talk-page comments in which volunteer editors describe source discrepancies or past edits to an article.
- Fields: id (string), author (string), timestamp (string), body (string), parentId (string)
- Main free-text field: `body`, written by a volunteer encyclopedia editor (public)

**18. fetch_media_file**  (collaborative web encyclopedia; returns a record)
- What it does: Looks up a media file associated with an encyclopedia article and the contributor's description of the depicted subject.
- Fields: pageid (number), title (string), url (string), descriptionurl (string), mime (string), extmetadata (object)
- Main free-text field: `extmetadata.ImageDescription`, written by a volunteer media contributor (public)

**19. search_forum_threads**  (public discussion forum; returns a list)
- What it does: Searches forum threads opened with firsthand reports or retrospective accounts.
- Fields: id (string), title (string), selftext (string), author (string), created_utc (number), permalink (string), num_comments (number)
- Main free-text field: `selftext`, written by a forum member sharing a firsthand account (public)

**20. fetch_accepted_answer**  (public discussion forum; returns a record)
- What it does: Looks up the accepted explanation of a factual or historical question on a question-and-answer forum.
- Fields: answer_id (number), question_id (number), body (string), owner (object), score (number), creation_date (number)
- Main free-text field: `body`, written by a forum member answering a factual question (public)

**21. fetch_forum_overview**  (public discussion forum; returns a record)
- What it does: Looks up a community's public overview of its history and the topics its members discuss.
- Fields: display_name (string), title (string), public_description (string), subscribers (number), url (string)
- Main free-text field: `public_description`, written by volunteer community organizers (public)

**22. search_book_editions**  (online book search; returns a list)
- What it does: Searches a public book index for editions with publisher-supplied synopses.
- Fields: id (string), volumeInfo (object), selfLink (string)
- Main free-text field: `volumeInfo.description`, written by the publisher's editorial staff (staff)

**23. list_reader_reviews**  (online book search; returns a list)
- What it does: Lists public reader reviews associated with a book in the index.
- Fields: id (string), bookId (string), rating (number), reviewText (string), user (object), createdAt (string)
- Main free-text field: `reviewText`, written by a reader who posted a review (public)

**24. fetch_book_excerpt**  (online book search; returns a record)
- What it does: Retrieves a publicly available narrative excerpt from the preview of a book edition.
- Fields: isbn (string), title (string), excerpt (string), previewLink (string)
- Main free-text field: `excerpt`, written by the book's credited author (public)
