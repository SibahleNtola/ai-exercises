EventHub
A full-stack event management platform for creating, managing, and promoting events with attendee registration, ticket sales, analytics, and automated notifications.
---
Features
Event Management
Create and manage online or in-person events
Configure ticket types, pricing, and attendee limits
Publish draft or scheduled events
Registration and Ticketing
Secure attendee registration flow
Integrated Stripe payment processing
Automated ticket confirmation emails
Notifications and Reminders
Email reminders before events
Registration confirmations and updates
Admin notifications for ticket sales
Event Check-In
QR code-based attendee check-in
Real-time attendance tracking
Manual attendee verification options
Analytics Dashboard
View ticket sales trends
Monitor attendee engagement
Export event performance reports
---
Technologies Used
Node.js
Express.js
MongoDB
React
Redux
Stripe API
---
Installation
Prerequisites
Before installing EventHub, ensure you have the following:
Node.js 14 or higher
MongoDB installed and running
npm or yarn package manager
Clone the Repository
```bash
git clone https://github.com/yourusername/eventhub.git
cd eventhub
```
Install Backend Dependencies
```bash
cd server
npm install
```
Install Frontend Dependencies
```bash
cd ../client
npm install
```
Configure Environment Variables
Create a `.env` file inside the `/server` directory.
Example configuration:
```env
PORT=5000
MONGO_URI=mongodb://localhost:27017/eventhub
JWT_SECRET=your_secret_key
STRIPE_SECRET_KEY=your_stripe_key
CLIENT_URL=http://localhost:3000
```
Start the Development Servers
Backend:
```bash
cd server
npm run dev
```
Frontend:
```bash
cd client
npm start
```
---
Usage
Create an Event
Sign in as an administrator or organizer
Navigate to the dashboard
Select “Create Event”
Enter event details and publish
Register for an Event
Browse available events
Select an event page
Choose ticket quantity
Complete payment using Stripe
Check In Attendees
```bash
Admin Dashboard → Events → Check-In
```
Scan attendee QR codes or manually search attendee names.
---
Features Overview
Feature	Description
Event Creation	Create and edit event listings
Ticket Sales	Accept online payments securely
Email Notifications	Send automated reminders
Analytics Dashboard	Monitor attendance and revenue
QR Check-In	Streamline attendee entry
---
Configuration Options
Variable	Purpose
PORT	Backend application port
MONGO_URI	MongoDB connection string
JWT_SECRET	Authentication token secret
STRIPE_SECRET_KEY	Stripe payment processing key
CLIENT_URL	Frontend application URL
---
Project Structure
```text
/client                     React frontend application
/server                     Express backend API

/server/routes              API route definitions
/server/controllers         Business logic
/server/models              MongoDB schemas
/server/middleware          Authentication and validation

/client/src/components      Reusable React components
/client/src/pages           Page-level React views
/client/src/redux           Redux state management
/client/src/utils           Utility helpers
```
---
Troubleshooting
MongoDB Connection Errors
Verify MongoDB is running locally
Confirm the `MONGO_URI` value in `.env`
Ensure firewall settings allow database access
Stripe Payment Failures
Confirm valid Stripe API keys
Check Stripe dashboard logs
Ensure webhook endpoints are configured correctly
Frontend Cannot Reach Backend
Verify backend server is running on the correct port
Confirm `CLIENT_URL` and API base URLs are correct
Check CORS middleware configuration
---
Contributing
Fork the repository
Create a feature branch
```bash
git checkout -b feature/new-feature
```
Commit changes
```bash
git commit -m "Add new feature"
```
Push branch
```bash
git push origin feature/new-feature
```
Open a pull request
---
License
This project is licensed under the MIT License.
---
Acknowledgments
Stripe for payment processing
MongoDB for database services
React ecosystem contributors