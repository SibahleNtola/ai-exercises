EventHub Frequently Asked Questions (FAQ)
Getting Started
What is EventHub?
EventHub is a web-based event management platform that allows organizers to create events, sell tickets, manage attendees, and track analytics.
Who is EventHub designed for?
EventHub is designed for:
Event organizers
Conference coordinators
Community managers
Businesses hosting public or private events
What are the system requirements?
You need:
Node.js 14+
MongoDB
npm or yarn
A modern web browser
How do I install EventHub?
Clone the repository and install dependencies for both the server and client applications.
```bash
git clone https://github.com/yourusername/eventhub.git
cd eventhub
```
Install backend dependencies:
```bash
cd server
npm install
```
Install frontend dependencies:
```bash
cd ../client
npm install
```
---
Event Management
How do I create an event?
After logging in as an organizer:
Open the dashboard
Click “Create Event”
Complete the event form
Publish the event
Can I edit an event after publishing it?
Yes. Organizers can update event details, ticket pricing, and schedules from the dashboard.
Can I cancel an event?
Yes. Open the event settings and select “Cancel Event.” Attendees can then be notified automatically.
---
Ticketing and Payments
How does ticket payment processing work?
EventHub integrates with Stripe to process payments securely.
What payment methods are supported?
Supported methods depend on Stripe configuration, but generally include:
Credit cards
Debit cards
Digital wallets
Can attendees request refunds?
Yes, organizers can issue refunds through the Stripe dashboard or EventHub admin panel.
---
Attendee Management
How are attendees checked in?
Attendees receive QR codes in their confirmation emails. Organizers can scan these QR codes during check-in.
Can I manually check in attendees?
Yes. Search attendees by name or email if QR scanning is unavailable.
Does EventHub support attendee limits?
Yes. You can define maximum ticket quantities per event or ticket type.
---
Notifications and Emails
Are reminder emails sent automatically?
Yes. Reminder emails can be configured before the event date.
Can organizers customize email templates?
Yes. Email templates can be edited in the admin configuration settings.
---
Troubleshooting
Why is my MongoDB connection failing?
Possible causes include:
MongoDB service not running
Incorrect connection string
Firewall or network restrictions
Why are Stripe payments failing?
Check:
Stripe API keys
Stripe account status
Payment webhook configuration
Why can’t attendees access tickets?
Possible reasons:
Incorrect attendee email
Payment not completed
Ticket email blocked by spam filters
---
Analytics and Reporting
What analytics are available?
EventHub provides:
Ticket sales reports
Attendance tracking
Revenue summaries
Registration trends
Can reports be exported?
Yes. Reports can be exported as CSV files from the analytics dashboard.
---
Security and Permissions
Does EventHub support user roles?
Yes. Roles include:
Admin
Organizer
Attendee
Is attendee information secure?
Yes. EventHub uses authentication middleware and secure payment handling through Stripe.
---
Advanced Features
Can EventHub support multiple events simultaneously?
Yes. Organizers can manage multiple active or draft events from one account.
Does EventHub support mobile devices?
Yes. The platform is responsive and accessible on desktop and mobile browsers.
Can EventHub integrate with external tools?
Yes. Integrations can be configured using APIs and webhook services.