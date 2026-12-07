# Tools returned by ChatGPT

## travel and accommodation

**1. lookup_hotel_property**  (hotel booking marketplace; returns a record)
- What it does: Looks up a hotel's public listing by property ID.
- Fields: property_id (string), name (string), address (object), coordinates (object), star_rating (number), description (string), amenities (list), check_in_time (string), check_out_time (string), photos (list)
- Main free-text field: `description`, written by hotel listing manager

**2. get_arrival_instructions**  (vacation rental guest portal; returns a record)
- What it does: Retrieves arrival instructions for a confirmed vacation rental reservation.
- Fields: reservation_id (string), check_in_window (object), entry_method (string), check_in_instructions (string)
- Main free-text field: `check_in_instructions`, written by rental host

**3. get_flight_disruption**  (airline flight status service; returns a record)
- What it does: Looks up an airline's current disruption update for a specific flight and departure date.
- Fields: flight_number (string), departure_airport (string), scheduled_departure (string), estimated_departure (string), status (string), reason_code (string), customer_notice (string), updated_at (string)
- Main free-text field: `customer_notice`, written by airline station operations agent

**4. search_found_items**  (airport lost property service; returns a list)
- What it does: Searches shareable airport lost-property records by terminal, date range, and item category.
- Fields: item_id (string), category (string), found_date (string), terminal (string), item_description (string), status (string)
- Main free-text field: `item_description`, written by lost property intake clerk

**5. get_rail_refund_decision**  (rail compensation portal; returns a record)
- What it does: Retrieves the recorded decision on a rail passenger's submitted refund claim.
- Fields: claim_id (string), outcome (string), refund_amount (number), currency (string), decision_reason (string), decided_at (string)
- Main free-text field: `decision_reason`, written by rail refunds caseworker

**6. lookup_ferry_baggage**  (ferry operator passenger guide; returns a record)
- What it does: Looks up the baggage allowance and policy for a fare on a specified ferry route.
- Fields: route_id (string), fare_class (string), allowance (object), baggage_policy (string)
- Main free-text field: `baggage_policy`, written by ferry passenger services team

**7. list_coach_pickup_points**  (intercity coach journey planner; returns a list)
- What it does: Lists a coach operator's pickup points in a requested city.
- Fields: stop_id (string), stop_name (string), location (object), boarding_directions (string)
- Main free-text field: `boarding_directions`, written by local coach station staff

**8. search_travel_threads**  (traveler discussion forum; returns a list)
- What it does: Searches public discussion threads about a destination or travel topic.
- Fields: thread_id (string), title (string), url (string), tags (list), reply_count (number), opening_post (object)
- Main free-text field: `opening_post.body`, written by forum member who started the thread

**9. list_verified_stay_reviews**  (accommodation review platform; returns a list)
- What it does: Lists published guest reviews tied to verified stays at a property.
- Fields: review_id (string), rating (number), title (string), review_text (string), stay_date (string), reviewer (object), management_response (object)
- Main free-text field: `review_text`, written by guest with a verified stay

**10. list_guided_day_trips**  (local excursions marketplace; returns a list)
- What it does: Lists bookable guided day trips departing from a destination on a requested date.
- Fields: departure_id (string), title (string), operator_name (string), starts_at (string), duration_minutes (number), languages (list), price (object), spots_remaining (number), itinerary_summary (string), itinerary_stops (list)
- Main free-text field: `itinerary_summary`, written by local tour operator's itinerary planner

**11. get_vehicle_return_report**  (car rental customer portal; returns a record)
- What it does: Retrieves the vehicle condition report recorded at the end of a specific rental.
- Fields: rental_id (string), inspection_id (string), inspected_at (string), odometer (object), fuel_level_percent (number), inspection_notes (string), damage_items (list)
- Main free-text field: `inspection_notes`, written by vehicle return inspector

**12. list_park_trail_alerts**  (public park conditions service; returns a list)
- What it does: Lists active trail advisories for a park or recreation area.
- Fields: alert_id (string), trail_ids (list), severity (string), effective_from (string), message (string), updated_at (string)
- Main free-text field: `message`, written by park ranger

**13. list_accessibility_audits**  (accessible travel directory; returns a list)
- What it does: Lists published on-site accessibility assessments for venues in a destination.
- Fields: audit_id (string), venue_id (string), venue_name (string), assessed_on (string), features (object), assessor_notes (string)
- Main free-text field: `assessor_notes`, written by on-site accessibility assessor

**14. list_consular_case_replies**  (consular inquiry portal; returns a list)
- What it does: Retrieves messages sent by consular staff on a travel document inquiry.
- Fields: message_id (string), sent_at (string), subject (string), body (string), attachments (list)
- Main free-text field: `body`, written by consular support officer

**15. get_insurance_claim_assessment**  (travel insurance claims portal; returns a record)
- What it does: Looks up the insurer's assessment of a submitted travel insurance claim.
- Fields: claim_id (string), benefit_type (string), status (string), assessed_at (string), coverage_explanation (string), line_items (list)
- Main free-text field: `coverage_explanation`, written by travel insurance adjuster

**16. list_travel_reward_offers**  (travel loyalty rewards portal; returns a list)
- What it does: Lists current bonus-point offers available through a travel loyalty program.
- Fields: offer_id (string), title (string), partner_name (string), offer_description (string), terms_and_conditions (string), booking_deadline (string), registration_required (boolean)
- Main free-text field: `offer_description`, written by loyalty program promotions team

**17. get_cruise_port_briefing**  (cruise passenger app; returns a record)
- What it does: Retrieves the onboard team's briefing for a port call on the passenger's sailing.
- Fields: port_call_id (string), port_name (string), arrival_time (string), all_aboard_time (string), tender_required (boolean), port_briefing (string)
- Main free-text field: `port_briefing`, written by onboard destination services manager

**18. get_dietary_request_reply**  (restaurant reservation service; returns a record)
- What it does: Looks up the restaurant's response to a dietary accommodation request attached to a table reservation.
- Fields: reservation_id (string), request_status (string), restaurant_reply (string), replied_at (string)
- Main free-text field: `restaurant_reply`, written by restaurant reservations manager

**19. list_destination_photos**  (destination photo discovery app; returns a list)
- What it does: Lists publicly shared traveler photos tagged to a particular place.
- Fields: photo_id (string), image_url (string), caption (string), place_id (string), photographer (object), taken_at (string)
- Main free-text field: `caption`, written by traveler who took the photo

**20. list_museum_exhibitions**  (museum visitor information service; returns a list)
- What it does: Lists exhibitions scheduled at a museum during a proposed visit.
- Fields: exhibition_id (string), title (string), start_date (string), end_date (string), gallery (string), curatorial_statement (string), separate_ticket_required (boolean)
- Main free-text field: `curatorial_statement`, written by exhibition curator

**21. get_exchange_member_profile**  (home exchange network; returns a record)
- What it does: Retrieves the public profile of a prospective home exchange partner.
- Fields: member_id (string), display_name (string), bio (string), languages (list), identity_verified (boolean), completed_exchanges (number)
- Main free-text field: `bio`, written by prospective home exchange partner

**22. list_travel_audit_findings**  (corporate travel expense platform; returns a list)
- What it does: Lists finance audit findings linked to an employee's submitted business trip expenses.
- Fields: finding_id (string), expense_id (string), policy_code (string), status (string), reviewer_comment (string), reviewed_at (string)
- Main free-text field: `reviewer_comment`, written by corporate expense reviewer

**23. get_trip_emissions_estimate**  (travel carbon accounting service; returns a record)
- What it does: Looks up an existing emissions estimate for a saved travel itinerary.
- Fields: estimate_id (string), total_kg_co2e (number), segments (list), methodology (object), calculated_at (string)
- Main free-text field: `methodology.notes`, written by transport emissions analyst

**24. list_mobility_rental_equipment**  (destination mobility equipment rental; returns a list)
- What it does: Lists wheelchairs and mobility scooters available for rental at a destination during a requested stay.
- Fields: equipment_id (string), model_name (string), equipment_type (string), specifications (object), daily_rate (object), fit_notes (string), hotel_delivery_available (boolean)
- Main free-text field: `fit_notes`, written by mobility equipment rental technician

## smart home devices

**1. get_device_listing**  (smart home marketplace; returns a record)
- What it does: Looks up a seller's listing for a smart home device.
- Fields: listing_id (string), title (string), seller_id (string), model_number (string), condition (string), price (number), currency (string), stock_quantity (number), image_urls (list), description (string)
- Main free-text field: `description`, written by marketplace seller

**2. list_device_reviews**  (consumer device review site; returns a list)
- What it does: Looks up customer reviews for a smart home device model.
- Fields: review_id (string), display_name (string), rating (number), title (string), body (string), verified_purchase (boolean), created_at (string)
- Main free-text field: `body`, written by another device owner

**3. get_integration_profile**  (hub integration directory; returns a record)
- What it does: Looks up a hub integration's supported device capabilities and setup caveats.
- Fields: integration_id (string), display_name (string), supported_domains (list), connection_type (string), documentation_url (string), setup_notes (string)
- Main free-text field: `setup_notes`, written by integration maintainer

**4. get_accepted_answer**  (home automation help forum; returns a record)
- What it does: Looks up the answer marked as the solution to a smart home troubleshooting question.
- Fields: topic_id (string), post_id (string), username (string), content (string)
- Main free-text field: `content`, written by forum member

**5. list_firmware_releases**  (device firmware portal; returns a list)
- What it does: Looks up published firmware releases for a particular device model.
- Fields: release_id (string), version (string), hardware_revisions (list), released_at (string), rollout_status (string), release_notes (string)
- Main free-text field: `release_notes`, written by manufacturer release team

**6. list_product_recalls**  (consumer product safety registry; returns a list)
- What it does: Looks up public recall notices that match a smart home product model.
- Fields: recall_number (string), recall_date (string), product_name (string), model_numbers (list), hazard_description (string), remedy_description (string), recall_url (string)
- Main free-text field: `hazard_description`, written by product safety agency staff

**7. list_support_replies**  (smart device support portal; returns a list)
- What it does: Looks up agent replies visible to the customer on a device support ticket.
- Fields: message_id (string), author_name (string), sent_at (string), body (string), attachments (list)
- Main free-text field: `body`, written by customer support agent

**8. get_installation_handover**  (smart home installer portal; returns a record)
- What it does: Looks up the handover record for a completed smart home installation.
- Fields: job_id (string), site_id (string), completed_at (string), installer_name (string), installed_devices (list), test_results (list), handover_notes (string), documents (list)
- Main free-text field: `handover_notes`, written by lead smart home installer

**9. list_energy_events**  (utility demand response portal; returns a list)
- What it does: Looks up scheduled demand response events for a customer's enrolled smart thermostat program.
- Fields: event_id (string), program_id (string), start_at (string), end_at (string), event_status (string), opt_out_available (boolean), event_message (string)
- Main free-text field: `event_message`, written by utility program coordinator

**10. get_thermostat_rebate**  (energy incentive clearinghouse; returns a record)
- What it does: Looks up a smart thermostat rebate offer and its eligibility rules.
- Fields: offer_id (string), sponsor_name (string), rebate_amount (number), currency (string), eligible_models (list), application_deadline (string), eligibility_details (string), application_url (string)
- Main free-text field: `eligibility_details`, written by rebate program administrator

**11. list_building_notices**  (connected apartment resident portal; returns a list)
- What it does: Looks up resident notices about changes or outages affecting building-managed smart devices.
- Fields: notice_id (string), subject (string), published_at (string), affected_systems (list), body (string)
- Main free-text field: `body`, written by building property manager

**12. list_inspection_findings**  (home inspection reporting app; returns a list)
- What it does: Looks up inspection findings about connected equipment in a property report.
- Fields: finding_id (string), location (string), component (string), condition_rating (string), observation (string), recommendation (string), photo_urls (list)
- Main free-text field: `observation`, written by home inspector

**13. get_claim_assessment**  (home insurance claims portal; returns a record)
- What it does: Looks up a published adjuster assessment for a claim involving a smart home device.
- Fields: claim_id (string), assessment_id (string), assessed_at (string), loss_category (string), assessed_amount (number), currency (string), assessment_summary (string)
- Main free-text field: `assessment_summary`, written by insurance claims adjuster

**14. list_automation_templates**  (home automation recipe gallery; returns a list)
- What it does: Looks up published automation templates matching a device category or household task.
- Fields: template_id (string), title (string), author_name (string), trigger_types (list), required_capabilities (list), description (string), setup_instructions (string), updated_at (string)
- Main free-text field: `description`, written by community automation creator

**15. get_monitoring_incident**  (professional home alarm monitoring; returns a record)
- What it does: Looks up the customer-visible record of a monitored home alarm incident.
- Fields: incident_id (string), site_id (string), signal_type (string), opened_at (string), closed_at (string), disposition (string), operator_summary (string)
- Main free-text field: `operator_summary`, written by alarm monitoring operator

**16. list_shared_clips**  (doorbell camera community app; returns a list)
- What it does: Looks up captioned doorbell camera clips shared with a neighborhood group the user belongs to.
- Fields: post_id (string), posted_at (string), author_display_name (string), caption (string), media (object)
- Main free-text field: `caption`, written by neighbor sharing their own footage

**17. list_visitor_requests**  (residential video intercom service; returns a list)
- What it does: Looks up visitor access requests submitted through a building intercom for the user's unit.
- Fields: request_id (string), visitor_name (string), entry_point_name (string), requested_at (string), status (string), visitor_message (string)
- Main free-text field: `visitor_message`, written by visitor requesting entry

**18. get_service_report**  (connected HVAC maintenance portal; returns a record)
- What it does: Looks up the technician's report for a service visit involving a connected thermostat or its HVAC equipment.
- Fields: work_order_id (string), technician_name (string), completed_at (string), equipment_id (string), diagnosis (string), work_performed (string), parts_used (list), follow_up_required (boolean)
- Main free-text field: `diagnosis`, written by HVAC service technician

**19. get_certification_report**  (device interoperability certification registry; returns a record)
- What it does: Looks up the published certification summary for a connected device's tested hardware and firmware combination.
- Fields: certificate_id (string), manufacturer (string), model_number (string), hardware_version (string), firmware_version (string), standard_version (string), certified_at (string), test_summary (string)
- Main free-text field: `test_summary`, written by certification lab reviewer

**20. list_replacement_parts**  (smart device spare parts catalog; returns a list)
- What it does: Looks up manufacturer-approved replacement parts for a specified smart device model.
- Fields: part_number (string), part_name (string), compatible_models (list), fitment_notes (string), superseded_by (string)
- Main free-text field: `fitment_notes`, written by manufacturer parts specialist

**21. list_freeze_warnings**  (weather alert feed for home controllers; returns a list)
- What it does: Looks up active freeze warnings for the location served by a smart irrigation controller.
- Fields: alert_id (string), event (string), area_desc (string), sent (string), onset (string), expires (string), severity (string), description (string), instruction (string)
- Main free-text field: `description`, written by weather office forecaster

**22. get_sensor_calibration**  (sensor calibration laboratory portal; returns a record)
- What it does: Looks up the calibration certificate for a connected household environmental sensor.
- Fields: certificate_number (string), serial_number (string), calibrated_at (string), results (list), remarks (string)
- Main free-text field: `remarks`, written by calibration laboratory technician

**23. get_warranty_decision**  (manufacturer warranty portal; returns a record)
- What it does: Looks up the manufacturer's final decision on a submitted smart device warranty claim.
- Fields: claim_number (string), status (string), decided_at (string), decision_reason (string)
- Main free-text field: `decision_reason`, written by manufacturer warranty reviewer

**24. list_installer_profiles**  (home services provider directory; returns a list)
- What it does: Looks up smart home professionals serving a particular postal code.
- Fields: provider_id (string), business_name (string), service_categories (list), service_area (object), average_rating (number), review_count (number), bio (string)
- Main free-text field: `bio`, written by installation business owner
