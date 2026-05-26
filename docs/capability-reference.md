# Capability Reference

Generated from `swagger.json`. Safe placeholders only; no credentials are required to read this file.

| Tool | Toggl Operation | Side Effect | Required Inputs |
|------|-----------------|-------------|-----------------|
| `toggl_get_audit_logs` | `GET /audit_logs/{organization_id}/{from}/{to}` | read | path.organization_id, path.from, path.to |
| `toggl_get_saml2_login_url` | `GET /auth/saml2/login` | read | query.email |
| `toggl_post_saml2_callback` | `POST /auth/saml2/login/{workspace_id}` | action | path.workspace_id, formData.SAMLResponse |
| `toggl_post_avatars` | `POST /avatars` | action | formData.file |
| `toggl_delete_avatars` | `DELETE /avatars` | delete | none |
| `toggl_post_use_gravatar` | `POST /avatars/use_gravatar` | action | none |
| `toggl_get_countries` | `GET /countries` | read | none |
| `toggl_get_countries_country_id_subdivisions` | `GET /countries/{country_id}/subdivisions` | read | path.country_id |
| `toggl_get_currencies` | `GET /currencies` | read | none |
| `toggl_get_desktop_login` | `GET /desktop_login` | read | none |
| `toggl_post_desktop_login_tokens` | `POST /desktop_login_tokens` | action | none |
| `toggl_post_unified_feedback` | `POST /feedback` | create | formData.toggl_version, formData.date, formData.details |
| `toggl_get_ical` | `GET /ical/workspace_user/{token}` | read | path.token |
| `toggl_get_integrations_calendar` | `GET /integrations/calendar` | read | none |
| `toggl_get_integrations_calendar_calendars` | `GET /integrations/calendar/calendars` | read | none |
| `toggl_get_integrations_calendar_calendars_selected` | `GET /integrations/calendar/calendars/selected` | read | none |
| `toggl_get_integrations_calendar_events` | `GET /integrations/calendar/events` | read | query.start_date, query.end_date |
| `toggl_post_integrations_calendar_events_details_suggestion` | `POST /integrations/calendar/events/details-suggestion` | create | body.request |
| `toggl_post_integrations_calendar_events_update` | `POST /integrations/calendar/events/update` | create | none |
| `toggl_get_integrations_calendar_events_event_id_details_suggestion` | `GET /integrations/calendar/events/{event_id}/details-suggestion` | read | path.event_id |
| `toggl_get_integrations_calendar_setup` | `GET /integrations/calendar/setup` | read | query.provider |
| `toggl_put_integrations_calendar_integration_id` | `PUT /integrations/calendar/{integration_id}` | update | path.integration_id |
| `toggl_delete_integrations_calendar_integration_id` | `DELETE /integrations/calendar/{integration_id}` | delete | path.integration_id |
| `toggl_get_integrations_calendar_integration_id_calendars` | `GET /integrations/calendar/{integration_id}/calendars` | read | path.integration_id |
| `toggl_post_integrations_calendar_integration_id_calendars_update` | `POST /integrations/calendar/{integration_id}/calendars/update` | create | path.integration_id |
| `toggl_patch_integrations_calendar_integration_id_calendars_calendar_id` | `PATCH /integrations/calendar/{integration_id}/calendars/{calendar_id}` | update | path.integration_id, path.calendar_id |
| `toggl_get_integrations_calendar_integration_id_calendars_calendar_id_events_event_id_attendees` | `GET /integrations/calendar/{integration_id}/calendars/{calendar_id}/events/{event_id}/attendees` | read | path.integration_id, path.calendar_id, path.event_id |
| `toggl_get_integrations_calendar_integration_id_calendars_id_calendar_events` | `GET /integrations/calendar/{integration_id}/calendars/{id_calendar}/events` | read | path.integration_id, path.id_calendar, query.start_date, query.end_date |
| `toggl_get_invitations` | `GET /invitations/{invitation_code}` | read | path.invitation_code |
| `toggl_get_keys` | `GET /keys` | read | none |
| `toggl_get_me` | `GET /me` | read | none |
| `toggl_put_me` | `PUT /me` | update | body.payload |
| `toggl_post_me_accept_tos` | `POST /me/accept_tos` | create | none |
| `toggl_get_clients` | `GET /me/clients` | read | none |
| `toggl_post_close_account` | `POST /me/close_account` | create | none |
| `toggl_post_me_disable_product_emails` | `POST /me/disable_product_emails/{disable_code}` | create | path.disable_code |
| `toggl_post_me_disable_weekly_report` | `POST /me/disable_weekly_report/{weekly_report_code}` | create | path.weekly_report_code |
| `toggl_post_enable_sso` | `POST /me/enable_sso` | create | body.enable_sso_post |
| `toggl_get_me_export` | `GET /me/export` | read | none |
| `toggl_post_me_export` | `POST /me/export` | action | body.data_export_object |
| `toggl_get_me_export_data_uuid_zip` | `GET /me/export/data/{uuid}.zip` | read | path.uuid |
| `toggl_get_favorites` | `GET /me/favorites` | read | none |
| `toggl_update_favorite` | `PUT /me/favorites` | update | body.favorite |
| `toggl_create_favorite` | `POST /me/favorites` | create | body.favorite |
| `toggl_post_favorites_suggestions` | `POST /me/favorites/suggestions` | create | none |
| `toggl_delete_favorite` | `DELETE /me/favorites/{favorite_id}` | delete | path.favorite_id |
| `toggl_get_me_features` | `GET /me/features` | read | none |
| `toggl_get_me_flags` | `GET /me/flags` | read | none |
| `toggl_post_me_flags` | `POST /me/flags` | create | body.postFlags |
| `toggl_get_me_id` | `GET /me/id` | read | none |
| `toggl_get_me_location` | `GET /me/location` | read | none |
| `toggl_get_me_logged` | `GET /me/logged` | read | none |
| `toggl_get_organizations` | `GET /me/organizations` | read | none |
| `toggl_get_preferences` | `GET /me/preferences` | read | none |
| `toggl_post_preferences` | `POST /me/preferences` | create | body.preferences |
| `toggl_get_preferences_client` | `GET /me/preferences/{client}` | read | none |
| `toggl_post_preferences_client` | `POST /me/preferences/{client}` | create | body.preferences |
| `toggl_get_me_projects` | `GET /me/projects` | read | none |
| `toggl_get_me_projects_paginated` | `GET /me/projects/paginated` | read | none |
| `toggl_get_push_services` | `GET /me/push_services` | read | none |
| `toggl_post_push_services` | `POST /me/push_services` | create | body.post_push_services_subscribe |
| `toggl_delete_push_services` | `DELETE /me/push_services` | delete | body.delete_push_services_unsubscribe |
| `toggl_get_quota` | `GET /me/quota` | read | none |
| `toggl_post_reset_token` | `POST /me/reset_token` | action | none |
| `toggl_get_tags` | `GET /me/tags` | read | none |
| `toggl_get_tasks` | `GET /me/tasks` | read | none |
| `toggl_get_time_entries` | `GET /me/time_entries` | read | none |
| `toggl_get_time_entries_checklist` | `GET /me/time_entries/checklist` | read | none |
| `toggl_get_current_time_entry` | `GET /me/time_entries/current` | read | none |
| `toggl_get_time_entry_by_id` | `GET /me/time_entries/{time_entry_id}` | read | path.time_entry_id |
| `toggl_post_me_time_entries_shared_with` | `POST /me/time_entries_shared_with` | create | body.request |
| `toggl_get_me_timesheets` | `GET /me/timesheets` | read | none |
| `toggl_get_me_track_reminders` | `GET /me/track_reminders` | read | none |
| `toggl_get_web_timer` | `GET /me/web-timer` | read | none |
| `toggl_get_workspaces` | `GET /me/workspaces` | read | none |
| `toggl_post_organization` | `POST /organizations` | create | body.post_organizations_request |
| `toggl_post_organization_accept_invitation` | `POST /organizations/invitations/{invitation_code}/accept` | create | path.invitation_code |
| `toggl_post_reject_invitation` | `POST /organizations/invitations/{invitation_code}/reject` | create | path.invitation_code |
| `toggl_get_organization` | `GET /organizations/{organization_id}` | read | path.organization_id |
| `toggl_put_organization` | `PUT /organizations/{organization_id}` | update | path.organization_id, body.put_organizations_request |
| `toggl_get_organization_groups` | `GET /organizations/{organization_id}/groups` | read | path.organization_id |
| `toggl_post_organization_group` | `POST /organizations/{organization_id}/groups` | create | path.organization_id, body.post_group_request |
| `toggl_put_organization_group` | `PUT /organizations/{organization_id}/groups/{group_id}` | update | path.organization_id, path.group_id, body.put_group_request |
| `toggl_delete_organization_group` | `DELETE /organizations/{organization_id}/groups/{group_id}` | delete | path.organization_id, path.group_id |
| `toggl_patch_organization_group` | `PATCH /organizations/{organization_id}/groups/{group_id}` | update | path.organization_id, path.group_id, body.patch_group_request |
| `toggl_post_organization_slack_integration_request` | `POST /organizations/{organization_id}/integrations/slack/request` | create | path.organization_id |
| `toggl_post_organization_invitation` | `POST /organizations/{organization_id}/invitations` | create | path.organization_id, body.post_invitation_request |
| `toggl_put_invitation` | `PUT /organizations/{organization_id}/invitations/{invitation_id}/resend` | update | path.organization_id, path.invitation_id |
| `toggl_get_organization_invoice` | `GET /organizations/{organization_id}/invoices/{invoice_uid}.pdf` | read | path.organization_id, path.invoice_uid |
| `toggl_get_organization_owner` | `GET /organizations/{organization_id}/owner` | read | path.organization_id |
| `toggl_get_ownership_transfers` | `GET /organizations/{organization_id}/owner/transfer` | read | path.organization_id |
| `toggl_post_ownership_transfer` | `POST /organizations/{organization_id}/owner/transfer` | create | path.organization_id |
| `toggl_get_ownership_transfer` | `GET /organizations/{organization_id}/owner/transfer/{transfer_id}` | read | path.organization_id, path.transfer_id |
| `toggl_post_ownership_transfer_actions` | `POST /organizations/{organization_id}/owner/transfer/{transfer_id}/{action}` | create | path.organization_id, path.transfer_id, path.action |
| `toggl_get_organizations_payments_records` | `GET /organizations/{organization_id}/payment_records` | read | path.organization_id |
| `toggl_get_organizations_plans` | `GET /organizations/{organization_id}/plans` | read | path.organization_id |
| `toggl_get_organizations_plan` | `GET /organizations/{organization_id}/plans/{plan_id}` | read | path.organization_id, path.plan_id |
| `toggl_post_organization_premium_upgrade_discount_email` | `POST /organizations/{organization_id}/premium-upgrade-discount-email` | create | path.organization_id |
| `toggl_get_organization_roles` | `GET /organizations/{organization_id}/roles` | read | path.organization_id |
| `toggl_get_organization_segmentation` | `GET /organizations/{organization_id}/segmentation` | read | path.organization_id |
| `toggl_put_organization_segmentation` | `PUT /organizations/{organization_id}/segmentation` | update | path.organization_id |
| `toggl_get_organization_subscription` | `GET /organizations/{organization_id}/subscription` | read | path.organization_id |
| `toggl_put_organization_subscription` | `PUT /organizations/{organization_id}/subscription` | update | path.organization_id, body.organization_subscription_request |
| `toggl_post_organization_subscription` | `POST /organizations/{organization_id}/subscription` | create | path.organization_id, body.organization_subscription_request |
| `toggl_delete_organization_subscription` | `DELETE /organizations/{organization_id}/subscription` | delete | path.organization_id, query.immediateCancel |
| `toggl_post_organization_subscription_cancellation_feedback` | `POST /organizations/{organization_id}/subscription/cancellation_feedback` | create | body.cancellationPayload, path.organization_id |
| `toggl_get_unified_customer` | `GET /organizations/{organization_id}/subscription/customer` | read | path.organization_id |
| `toggl_put_unified_customer` | `PUT /organizations/{organization_id}/subscription/customer` | update | path.organization_id |
| `toggl_post_unified_customer` | `POST /organizations/{organization_id}/subscription/customer` | create | path.organization_id |
| `toggl_post_organization_subscription_discount_request` | `POST /organizations/{organization_id}/subscription/discount_request` | create | path.organization_id, body.responses_submitted |
| `toggl_get_feature_upsell_multi` | `POST /organizations/{organization_id}/subscription/feature_upsell_multi` | create | path.organization_id |
| `toggl_get_organization_invoice_summary` | `GET /organizations/{organization_id}/subscription/invoice_summary` | read | path.organization_id |
| `toggl_get_organization_subscription_payment_failed` | `GET /organizations/{organization_id}/subscription/payment_failed` | read | path.organization_id |
| `toggl_post_promotion_code` | `POST /organizations/{organization_id}/subscription/promocode` | create | path.organization_id |
| `toggl_delete_promotion_code` | `DELETE /organizations/{organization_id}/subscription/promocode` | delete | path.organization_id |
| `toggl_get_organization_purchase_order_pdf` | `GET /organizations/{organization_id}/subscription/purchase_orders/{purchase_order_uid}.pdf` | read | path.organization_id, path.purchase_order_uid |
| `toggl_create_setup_intent` | `POST /organizations/{organization_id}/subscription/setup_intent` | create | path.organization_id |
| `toggl_post_organization_subscription_create_trial` | `POST /organizations/{organization_id}/subscription/trial` | create | path.organization_id |
| `toggl_delete_organization_trial` | `DELETE /organizations/{organization_id}/subscription/trial` | delete | path.organization_id |
| `toggl_get_organization_subscription_trial_opt_in_eligibility` | `GET /organizations/{organization_id}/subscription/trial/opt-in` | read | path.organization_id |
| `toggl_post_organization_subscription_trial_opt_in` | `POST /organizations/{organization_id}/subscription/trial/opt-in` | create | path.organization_id |
| `toggl_post_organization_subscription_upgrade_request` | `POST /organizations/{organization_id}/subscription/upgrade_request/{feature_id}` | create | path.organization_id, path.feature_id |
| `toggl_post_organization_subscription_usage_based_discount` | `POST /organizations/{organization_id}/subscription/usage_based_discount` | create | path.organization_id, body.variant |
| `toggl_delete_organization_subscription_usage_based_discount` | `DELETE /organizations/{organization_id}/subscription/usage_based_discount` | delete | path.organization_id |
| `toggl_get_organization_users` | `GET /organizations/{organization_id}/users` | read | path.organization_id |
| `toggl_patch_organization_users` | `PATCH /organizations/{organization_id}/users` | update | path.organization_id, body.params |
| `toggl_get_organization_users_detailed` | `GET /organizations/{organization_id}/users/detailed` | read | path.organization_id |
| `toggl_delete_organization_users_leave` | `DELETE /organizations/{organization_id}/users/leave` | delete | path.organization_id |
| `toggl_put_organization_users` | `PUT /organizations/{organization_id}/users/{organization_user_id}` | update | path.organization_id, path.organization_user_id, body.params |
| `toggl_post_organization_workspaces` | `POST /organizations/{organization_id}/workspaces` | create | path.organization_id, body.post |
| `toggl_get_organization_workspaces_statistics` | `GET /organizations/{organization_id}/workspaces/statistics` | read | path.organization_id |
| `toggl_get_organization_workspaces_groups` | `GET /organizations/{organization_id}/workspaces/{workspace_id}/groups` | read | path.organization_id, path.workspace_id |
| `toggl_get_organization_workspaces_workspaceusers` | `GET /organizations/{organization_id}/workspaces/{workspace_id}/workspace_users` | read | path.organization_id, path.workspace_id, formData.name, formData.search |
| `toggl_patch_organization_workspace_users` | `PATCH /organizations/{organization_id}/workspaces/{workspace_id}/workspace_users` | update | path.organization_id, path.workspace_id, body.params |
| `toggl_post_smail_contact` | `POST /smail/contact` | create | body.email_info |
| `toggl_post_smail_demo` | `POST /smail/demo` | create | body.email_info |
| `toggl_post_smail_meet` | `POST /smail/meet` | create | body.email_location |
| `toggl_get_status` | `GET /status` | read | none |
| `toggl_get_all_plans` | `GET /subscriptions/plans` | read | none |
| `toggl_get_sync_server_me_goals` | `GET /sync-server/me/goals` | read | none |
| `toggl_get_timeline` | `GET /timeline` | read | none |
| `toggl_post_timeline` | `POST /timeline` | create | none |
| `toggl_delete_timeline` | `DELETE /timeline` | delete | none |
| `toggl_get_timezones` | `GET /timezones` | read | none |
| `toggl_get_offsets` | `GET /timezones/offsets` | read | none |
| `toggl_get_public_subscription_plans` | `GET /workspaces/plans` | read | none |
| `toggl_get_workspace` | `GET /workspaces/{workspace_id}` | read | path.workspace_id |
| `toggl_put_workspaces` | `PUT /workspaces/{workspace_id}` | update | path.workspace_id, body.post |
| `toggl_get_alerts` | `GET /workspaces/{workspace_id}/alerts` | read | path.workspace_id |
| `toggl_post_alerts` | `POST /workspaces/{workspace_id}/alerts` | create | path.workspace_id, body.request |
| `toggl_put_alerts` | `PUT /workspaces/{workspace_id}/alerts/{alert_id}` | update | path.workspace_id, path.alert_id, body.request |
| `toggl_delete_alerts` | `DELETE /workspaces/{workspace_id}/alerts/{alert_id}` | delete | path.workspace_id, path.alert_id |
| `toggl_get_workspace_clients` | `GET /workspaces/{workspace_id}/clients` | read | path.workspace_id |
| `toggl_post_workspace_clients` | `POST /workspaces/{workspace_id}/clients` | create | path.workspace_id, body.posted_client |
| `toggl_archive_clients` | `POST /workspaces/{workspace_id}/clients/archive` | create | path.workspace_id, body.body |
| `toggl_get_workspace_clients_data` | `POST /workspaces/{workspace_id}/clients/data` | create | path.workspace_id, body.client_ids |
| `toggl_delete_workspace_clients` | `POST /workspaces/{workspace_id}/clients/delete` | create | path.workspace_id, body.body |
| `toggl_get_workspace_client` | `GET /workspaces/{workspace_id}/clients/{client_id}` | read | path.workspace_id, path.client_id |
| `toggl_put_workspace_clients` | `PUT /workspaces/{workspace_id}/clients/{client_id}` | update | path.workspace_id, path.client_id, body.posted_client |
| `toggl_delete_workspace_client` | `DELETE /workspaces/{workspace_id}/clients/{client_id}` | delete | path.workspace_id, path.client_id |
| `toggl_archive_client` | `POST /workspaces/{workspace_id}/clients/{client_id}/archive` | create | path.workspace_id, path.client_id |
| `toggl_restore_client` | `POST /workspaces/{workspace_id}/clients/{client_id}/restore` | create | path.workspace_id, path.client_id |
| `toggl_get_workspace_currencies` | `GET /workspaces/{workspace_id}/currencies` | read | path.workspace_id |
| `toggl_get_workspace_all_activities` | `GET /workspaces/{workspace_id}/dashboard/all_activity` | read | path.workspace_id |
| `toggl_get_workspace_most_active` | `GET /workspaces/{workspace_id}/dashboard/most_active` | read | path.workspace_id |
| `toggl_get_workspace_top_activity` | `GET /workspaces/{workspace_id}/dashboard/top_activity` | read | path.workspace_id |
| `toggl_get_expense` | `GET /workspaces/{workspace_id}/expenses` | read | path.workspace_id |
| `toggl_post_expense` | `POST /workspaces/{workspace_id}/expenses/upload` | action | path.workspace_id, formData.file |
| `toggl_get_workspace_exports` | `GET /workspaces/{workspace_id}/exports` | read | path.workspace_id |
| `toggl_post_workspace_exports` | `POST /workspaces/{workspace_id}/exports` | action | path.workspace_id, body.tokens_list |
| `toggl_get_workspace_exports_data_uuid_zip` | `GET /workspaces/{workspace_id}/exports/data/{uuid}.zip` | read | path.workspace_id, path.uuid |
| `toggl_get_workspace_favorites` | `GET /workspaces/{workspace_id}/favorites` | read | path.workspace_id |
| `toggl_update_workspace_favorite` | `PUT /workspaces/{workspace_id}/favorites` | update | path.workspace_id, body.favorite |
| `toggl_create_workspace_favorite` | `POST /workspaces/{workspace_id}/favorites` | create | path.workspace_id, body.favorite |
| `toggl_post_workspace_favorites_suggestions` | `POST /workspaces/{workspace_id}/favorites/suggestions` | create | path.workspace_id |
| `toggl_workspace_delete_favorite` | `DELETE /workspaces/{workspace_id}/favorites/{favorite_id}` | delete | path.workspace_id, path.favorite_id |
| `toggl_get_workspaces_workspace_id_goals` | `GET /workspaces/{workspace_id}/goals` | read | path.workspace_id |
| `toggl_post_workspaces_workspace_id_goals` | `POST /workspaces/{workspace_id}/goals` | create | path.workspace_id, body.goal |
| `toggl_get_workspaces_workspace_id_goals_goal_id` | `GET /workspaces/{workspace_id}/goals/{goal_id}` | read | path.workspace_id, path.goal_id |
| `toggl_put_workspaces_workspace_id_goals_goal_id` | `PUT /workspaces/{workspace_id}/goals/{goal_id}` | update | path.workspace_id, path.goal_id, body.goal |
| `toggl_delete_workspaces_workspace_id_goals_goal_id` | `DELETE /workspaces/{workspace_id}/goals/{goal_id}` | delete | path.workspace_id, path.goal_id |
| `toggl_post_workspace_group` | `POST /workspaces/{workspace_id}/groups` | create | path.workspace_id, body.post_group_request |
| `toggl_put_workspace_group` | `PUT /workspaces/{workspace_id}/groups/{group_id}` | update | path.workspace_id, path.group_id, body.put_group_request |
| `toggl_delete_workspace_group` | `DELETE /workspaces/{workspace_id}/groups/{group_id}` | delete | path.workspace_id, path.group_id |
| `toggl_post_workspace_ical_reset` | `POST /workspaces/{workspace_id}/ical/reset` | action | path.workspace_id |
| `toggl_post_workspace_ical_toggle` | `POST /workspaces/{workspace_id}/ical/toggle` | create | path.workspace_id |
| `toggl_get_workspace_invoices` | `GET /workspaces/{workspace_id}/invoices` | read | path.workspace_id |
| `toggl_post_workspace_user_invoice` | `POST /workspaces/{workspace_id}/invoices` | create | path.workspace_id, body.tag_post |
| `toggl_get_workspace_invoice` | `GET /workspaces/{workspace_id}/invoices/{invoice_id}.pdf` | read | path.workspace_id, path.invoice_id |
| `toggl_delete_workspace_invoice` | `DELETE /workspaces/{workspace_id}/invoices/{user_invoice_id}` | delete | path.workspace_id, path.user_invoice_id |
| `toggl_get_workspace_sso` | `GET /workspaces/{workspace_id}/linked_sso_profiles` | read | path.workspace_id |
| `toggl_put_workspace_sso` | `PUT /workspaces/{workspace_id}/linked_sso_profiles/{sso_profile_id}` | update | path.workspace_id, path.sso_profile_id |
| `toggl_delete_workspace_linked_sso_profiles` | `DELETE /workspaces/{workspace_id}/linked_sso_profiles/{sso_profile_id}` | delete | path.workspace_id, path.sso_profile_id |
| `toggl_get_workspace_logo` | `GET /workspaces/{workspace_id}/logo` | read | path.workspace_id |
| `toggl_post_workspace_logo` | `POST /workspaces/{workspace_id}/logo` | create | path.workspace_id |
| `toggl_delete_workspace_logo` | `DELETE /workspaces/{workspace_id}/logo` | delete | path.workspace_id |
| `toggl_get_workspace_payment_receipts` | `GET /workspaces/{workspace_id}/payment_receipts/{payment_id}.pdf` | read | path.workspace_id, path.payment_id |
| `toggl_get_workspace_preferences` | `GET /workspaces/{workspace_id}/preferences` | read | path.workspace_id |
| `toggl_post_workspace_preferences` | `POST /workspaces/{workspace_id}/preferences` | create | path.workspace_id, body.preferences |
| `toggl_get_project_groups` | `GET /workspaces/{workspace_id}/project_groups` | read | path.workspace_id, formData.project_ids |
| `toggl_post_project_group` | `POST /workspaces/{workspace_id}/project_groups` | create | path.workspace_id, body.project_group_post |
| `toggl_delete_project_group` | `DELETE /workspaces/{workspace_id}/project_groups/{project_group_id}` | delete | path.workspace_id, path.project_group_id |
| `toggl_get_workspace_project_users` | `GET /workspaces/{workspace_id}/project_users` | read | path.workspace_id |
| `toggl_post_workspace_project_users` | `POST /workspaces/{workspace_id}/project_users` | create | path.workspace_id, body.project_user |
| `toggl_post_workspace_project_users_paginated` | `POST /workspaces/{workspace_id}/project_users/paginated` | create | path.workspace_id, body.project_ids |
| `toggl_patch_workspace_project_users_ids` | `PATCH /workspaces/{workspace_id}/project_users/{project_user_ids}` | update | path.workspace_id, path.project_user_ids |
| `toggl_put_workspace_project_users` | `PUT /workspaces/{workspace_id}/project_users/{project_user_id}` | update | path.workspace_id, path.project_user_id, body.project_user |
| `toggl_delete_workspace_project_users` | `DELETE /workspaces/{workspace_id}/project_users/{project_user_id}` | delete | path.workspace_id, path.project_user_id |
| `toggl_get_projects` | `GET /workspaces/{workspace_id}/projects` | read | path.workspace_id, query.name, query.page, query.sort_field, query.sort_order, query.only_templates, query.sort_pinned, query.search |
| `toggl_post_workspace_project_create` | `POST /workspaces/{workspace_id}/projects` | create | path.workspace_id, body.post_input |
| `toggl_post_workspaces_workspace_id_projects_billable_amounts` | `POST /workspaces/{workspace_id}/projects/billable-amounts` | create | path.workspace_id, body.post_input |
| `toggl_project_task_count` | `POST /workspaces/{workspace_id}/projects/task_count` | create | path.workspace_id, body.post_input |
| `toggl_get_projects_templates` | `GET /workspaces/{workspace_id}/projects/templates` | read | path.workspace_id |
| `toggl_project_user_count` | `POST /workspaces/{workspace_id}/projects/user_count` | create | path.workspace_id, body.post_input |
| `toggl_patch_workspace_projects` | `PATCH /workspaces/{workspace_id}/projects/{project_ids}` | update | path.workspace_id, path.project_ids, body.patch_input |
| `toggl_get_workspaces_workspace_id_projects_project_id` | `GET /workspaces/{workspace_id}/projects/{project_id}` | read | path.workspace_id, path.project_id |
| `toggl_put_workspace_project` | `PUT /workspaces/{workspace_id}/projects/{project_id}` | update | path.workspace_id, path.project_id, body.post_input |
| `toggl_delete_workspace_project` | `DELETE /workspaces/{workspace_id}/projects/{project_id}` | delete | path.workspace_id, path.project_id |
| `toggl_get_workspace_project_periods` | `GET /workspaces/{workspace_id}/projects/{project_id}/periods` | read | path.workspace_id, path.project_id |
| `toggl_post_pinned_project` | `POST /workspaces/{workspace_id}/projects/{project_id}/pin` | create | path.workspace_id, path.project_id, body.post_input |
| `toggl_get_workspaces_workspace_id_projects_project_id_statistics` | `GET /workspaces/{workspace_id}/projects/{project_id}/statistics` | read | path.workspace_id, path.project_id |
| `toggl_get_workspace_project_tasks` | `GET /workspaces/{workspace_id}/projects/{project_id}/tasks` | read | path.workspace_id, path.project_id |
| `toggl_post_workspace_project_tasks` | `POST /workspaces/{workspace_id}/projects/{project_id}/tasks` | create | path.workspace_id, path.project_id, body.post_input |
| `toggl_patch_workspace_project_tasks` | `PATCH /workspaces/{workspace_id}/projects/{project_id}/tasks/{task_ids}` | update | path.workspace_id, path.project_id, path.task_ids, body.patch_input |
| `toggl_get_workspace_project_task` | `GET /workspaces/{workspace_id}/projects/{project_id}/tasks/{task_id}` | read | path.workspace_id, path.project_id, path.task_id |
| `toggl_put_workspace_project_task` | `PUT /workspaces/{workspace_id}/projects/{project_id}/tasks/{task_id}` | update | path.workspace_id, path.project_id, path.task_id, body.patch_input |
| `toggl_delete_workspace_project_task` | `DELETE /workspaces/{workspace_id}/projects/{project_id}/tasks/{task_id}` | delete | path.workspace_id, path.project_id, path.task_id |
| `toggl_create_rate` | `POST /workspaces/{workspace_id}/rates` | create | path.workspace_id, body.rate_post |
| `toggl_get_rates_by_level` | `GET /workspaces/{workspace_id}/rates/{level}/{level_id}` | read | path.workspace_id, path.level, path.level_id |
| `toggl_get_shared_report` | `GET /workspaces/{workspace_id}/reports/shared` | read | path.workspace_id |
| `toggl_put_shared_report` | `PUT /workspaces/{workspace_id}/reports/shared` | update | path.workspace_id, body.saved_report_payload |
| `toggl_post_shared_report` | `POST /workspaces/{workspace_id}/reports/shared` | create | path.workspace_id, body.saved_report_payload |
| `toggl_bulk_delete_saved_report_resource` | `PATCH /workspaces/{workspace_id}/reports/shared/bulk_delete` | update | path.workspace_id, body.input_data |
| `toggl_get_saved_report_resource` | `GET /workspaces/{workspace_id}/reports/shared/{report_id}` | read | path.workspace_id, path.report_id |
| `toggl_put_saved_report_resource` | `PUT /workspaces/{workspace_id}/reports/shared/{report_id}` | update | path.workspace_id, path.report_id, body.saved_report_payload |
| `toggl_delete_saved_report_resource` | `DELETE /workspaces/{workspace_id}/reports/shared/{report_id}` | delete | path.workspace_id, path.report_id |
| `toggl_get_workspace_scheduled_reports` | `GET /workspaces/{workspace_id}/scheduled_reports` | read | path.workspace_id |
| `toggl_post_workspace_scheduled_reports` | `POST /workspaces/{workspace_id}/scheduled_reports` | create | path.workspace_id, body.workspace_id |
| `toggl_delete_workspace_scheduled_reports` | `DELETE /workspaces/{workspace_id}/scheduled_reports/{report_id}` | delete | path.workspace_id, path.report_id |
| `toggl_get_workspace_statistics` | `GET /workspaces/{workspace_id}/statistics` | read | path.workspace_id |
| `toggl_get_workspace_subscription` | `GET /workspaces/{workspace_id}/subscription` | read | path.workspace_id |
| `toggl_get_workspace_purchase_order_pdf` | `GET /workspaces/{workspace_id}/subscription/purchase_orders/{purchase_order_id}.pdf` | read | path.workspace_id, path.purchase_order_id |
| `toggl_get_workspace_tag` | `GET /workspaces/{workspace_id}/tags` | read | path.workspace_id |
| `toggl_post_workspace_tag` | `POST /workspaces/{workspace_id}/tags` | create | path.workspace_id, body.tag_post |
| `toggl_patch_workspace_tags` | `PATCH /workspaces/{workspace_id}/tags` | update | path.workspace_id |
| `toggl_put_workspace_tag` | `PUT /workspaces/{workspace_id}/tags/{tag_id}` | update | path.workspace_id, path.tag_id, body.tag_post |
| `toggl_delete_workspace_tag` | `DELETE /workspaces/{workspace_id}/tags/{tag_id}` | delete | path.workspace_id, path.tag_id |
| `toggl_get_workspace_tasks` | `GET /workspaces/{workspace_id}/tasks` | read | path.workspace_id |
| `toggl_get_workspace_tasks_basic` | `GET /workspaces/{workspace_id}/tasks/basic` | read | path.workspace_id |
| `toggl_getworkspacetasksdata` | `POST /workspaces/{workspace_id}/tasks/data` | create | path.workspace_id, body.payload, query.search, query.per_page, query.page |
| `toggl_post_workspace_time_entries` | `POST /workspaces/{workspace_id}/time_entries` | create | path.workspace_id, body.workspace_time_entry_post |
| `toggl_patch_time_entries` | `PATCH /workspaces/{workspace_id}/time_entries/{time_entry_ids}` | update | path.workspace_id, path.time_entry_ids, body.patch_input |
| `toggl_put_workspace_time_entry_handler` | `PUT /workspaces/{workspace_id}/time_entries/{time_entry_id}` | update | path.workspace_id, path.time_entry_id, body.workspace_time_entry_post |
| `toggl_delete_workspace_time_entries` | `DELETE /workspaces/{workspace_id}/time_entries/{time_entry_id}` | delete | path.workspace_id, path.time_entry_id |
| `toggl_patch_workspace_stop_time_entry_handler` | `PATCH /workspaces/{workspace_id}/time_entries/{time_entry_id}/stop` | update | path.workspace_id, path.time_entry_id |
| `toggl_get_workspace_time_entry_constraints` | `GET /workspaces/{workspace_id}/time_entry_constraints` | read | path.workspace_id |
| `toggl_post_workspace_time_entry_constraints` | `POST /workspaces/{workspace_id}/time_entry_constraints` | create | path.workspace_id, body.time_entry_constraints |
| `toggl_get_workspace_time_entry_invitations` | `GET /workspaces/{workspace_id}/time_entry_invitations` | read | path.workspace_id |
| `toggl_post_workspace_time_entry_invitation_action` | `POST /workspaces/{workspace_id}/time_entry_invitations/{time_entry_invitation_id}/{action}` | create | path.workspace_id, path.time_entry_invitation_id, path.action |
| `toggl_get_timesheet_setups` | `GET /workspaces/{workspace_id}/timesheet_setups` | read | path.workspace_id |
| `toggl_post_timesheet_setups` | `POST /workspaces/{workspace_id}/timesheet_setups` | create | path.workspace_id, body.payload |
| `toggl_put_timesheet_setups` | `POST /workspaces/{workspace_id}/timesheet_setups/{setup_id}` | create | path.workspace_id, path.setup_id, body.payload |
| `toggl_delete_timesheet_setups` | `DELETE /workspaces/{workspace_id}/timesheet_setups/{setup_id}` | delete | path.workspace_id |
| `toggl_get_workspace_timesheets_handler` | `GET /workspaces/{workspace_id}/timesheets` | read | path.workspace_id |
| `toggl_put_workspace_timesheets_batch_handler` | `PUT /workspaces/{workspace_id}/timesheets` | update | path.workspace_id, body.payload |
| `toggl_get_workspace_timesheet_hours_handler` | `POST /workspaces/{workspace_id}/timesheets/hours` | create | path.workspace_id, body.payload |
| `toggl_put_workspace_timesheets_handler` | `PUT /workspaces/{workspace_id}/timesheets/{setup_id}/{start_date}` | update | path.workspace_id, path.setup_id, path.start_date, body.payload |
| `toggl_get_workspace_timesheet_history_handler` | `GET /workspaces/{workspace_id}/timesheets/{setup_id}/{start_date}/history` | read | path.workspace_id, path.setup_id, path.start_date |
| `toggl_get_workspace_timesheet_time_entries_handler` | `GET /workspaces/{workspace_id}/timesheets/{setup_id}/{start_date}/time_entries` | read | path.workspace_id, path.setup_id, path.start_date |
| `toggl_get_workspace_track_reminders` | `GET /workspaces/{workspace_id}/track_reminders` | read | path.workspace_id |
| `toggl_post_workspace_track_reminders` | `POST /workspaces/{workspace_id}/track_reminders` | create | path.workspace_id, body.track_reminder_post |
| `toggl_put_workspace_track_reminder` | `PUT /workspaces/{workspace_id}/track_reminders/{reminder_id}` | update | path.workspace_id, path.reminder_id, body.track_reminder_post |
| `toggl_delete_workspace_track_reminder` | `DELETE /workspaces/{workspace_id}/track_reminders/{reminder_id}` | delete | path.workspace_id, path.reminder_id |
| `toggl_get_workspace_users` | `GET /workspaces/{workspace_id}/users` | read | path.workspace_id |
| `toggl_post_workspace_users_data` | `POST /workspaces/{workspace_id}/users/data` | create | path.workspace_id, body.user_ids |
| `toggl_put_workspace_users` | `PUT /workspaces/{workspace_id}/users/{user_id}` | update | path.workspace_id, path.user_id |
| `toggl_get_workspace_workspace_users` | `GET /workspaces/{workspace_id}/workspace_users` | read | path.workspace_id, query.includeIndirect |
| `toggl_put_workspace_workspace_users` | `PUT /workspaces/{workspace_id}/workspace_users/{workspace_user_id}` | update | path.workspace_id, path.workspace_user_id, body.post |
| `toggl_delete_workspace_user` | `DELETE /workspaces/{workspace_id}/workspace_users/{workspace_user_id}` | delete | path.workspace_id, path.workspace_user_id |
