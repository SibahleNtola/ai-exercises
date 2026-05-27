# Step-by-Step Guide: Creating and Managing an Event in EventHub

## User Level
Beginner

---

## Prerequisites

Before creating an event in EventHub, ensure that:

- You have an EventHub organizer or administrator account
- The backend and frontend servers are running
- Your Stripe account is configured for ticket payments
- You are logged into the application dashboard

---

## Step 1: Log In to EventHub

1. Open the EventHub application in your browser
2. Enter your email and password
3. Click the **Login** button

[PLACEHOLDER FOR SCREENSHOT: Login Screen]

### Common Mistakes
- Entering incorrect credentials
- Using an inactive account

---

## Step 2: Access the Organizer Dashboard

1. From the navigation menu, select **Dashboard**
2. Click **My Events**

[PLACEHOLDER FOR SCREENSHOT: Dashboard Overview]

### Tip
Ensure your account has organizer permissions. Standard attendees cannot create events.

---

## Step 3: Create a New Event

1. Click the **Create Event** button
2. Enter the required event information:
   - Event title
   - Description
   - Location
   - Date and time
   - Ticket pricing
   - Maximum attendee limit

3. Upload an event banner image if desired

[PLACEHOLDER FOR SCREENSHOT: Event Creation Form]

### Common Issues
- Missing required fields
- Invalid event dates
- Unsupported image file formats

---

## Step 4: Configure Ticket Settings

1. Navigate to the **Tickets** section
2. Add ticket types such as:
   - General Admission
   - VIP
   - Early Bird

3. Set:
   - Price
   - Quantity available
   - Sales start/end dates

Example pricing setup:

```text
General Admission - $25
VIP Pass - $75
Early Bird - $15
```

[PLACEHOLDER FOR SCREENSHOT: Ticket Configuration]

### Potential Problems
- Ticket quantity set to zero
- Sales dates overlapping incorrectly

---

## Step 5: Publish the Event

1. Review all event details
2. Click **Preview Event**
3. If everything is correct, click **Publish**

The event is now visible to attendees.

[PLACEHOLDER FOR SCREENSHOT: Published Event Page]

---

## Step 6: Monitor Registrations

1. Return to the organizer dashboard
2. Select the event
3. Open the **Analytics** tab

You can now:
- View ticket sales
- Track attendee registrations
- Monitor revenue

---

## Step 7: Check In Attendees

On the event day:

1. Open the EventHub mobile or web check-in page
2. Select your event
3. Scan attendee QR codes or search manually

[PLACEHOLDER FOR SCREENSHOT: QR Check-In Interface]

### Common Issues
- Poor camera lighting affecting QR scanning
- Duplicate check-ins
- Offline network connectivity

---

## Troubleshooting

### Event Does Not Appear Publicly

- Ensure the event status is set to “Published”
- Confirm the event date is valid
- Check organizer approval settings

### Ticket Payments Are Failing

- Verify Stripe API keys
- Ensure Stripe account is active
- Confirm ticket prices are configured correctly

### QR Codes Will Not Scan

- Increase screen brightness
- Check internet connectivity
- Use manual attendee lookup if needed

---

## Next Steps

After publishing your first event, consider:
- Sending promotional emails
- Creating discount codes
- Exporting attendee reports
- Reviewing analytics after the event
