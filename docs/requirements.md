Pacific Tourism Intelligence Platform 

Angela Milford 

The Pacific Island Tourism Platform is a web application that helps travelers discover and organize tourism information for selected Pacific Island destinations. Users will be able to browse destinations, attractions, activities, accommodations, transportation information, and travel recommendations through a centralized platform. 

The first version will focus on Fiji, Samoa, and American Samoa. The application will not process hotel reservations, airline bookings, or payments. 

 
 

 

Section 1:  

Travel information for Pacific Island destinations is often distributed across many websites, social media pages, and tourism organizations. This makes it difficult for travelers to compare destinations, find reliable information, and plan an organized trip. 

The purpose of this project is to create a centralized tourism platform that allows users to: 

Explore Pacific Island countries and destinations. 

Search and filter tourism information. 

View detailed information about attractions and activities. 

Save locations to a personalized trip plan. 

View tourism locations on an interactive map. 

The system will provide structured tourism information in one accessible web application. 

Technologies Used: React, Django, PostgreSQL, PostGIS, Redis, Docker, RAG assistant 

 
 

 

Section 2a: 

MR-1: Country Browsing 

Requirement: 

The system shall allow users to view Fiji, Samoa, and American Samoa as separate country profiles. 

Success Measure: 

A user can select a country from the home page and view a page containing that country’s description, featured destinations, activities, and tourism highlights. 

Demonstration:   

1. Open the application. 

2. Select Fiji, Samoa, or American Samoa. 

3. Verify that the correct country information is displayed. 

4. Verify that selecting one country does not display another country’s content. 

 

 

MR-2: Destination and Attraction Listings 

Requirement: 

The system shall display a list of tourism destinations and attractions associated with each country. 

Success Measure: 

Each country page displays multiple tourism locations with a name, image, category, short description, and location. 

Demonstration:   

1. Open the Fiji page. 

2. View the available attractions. 

3. Select an attraction. 

4. Verify that the attraction’s detailed information is displayed. 

 

 

MR-3: Attraction Detail Pages 

Requirement: 

The system shall allow users to view detailed information about an individual attraction or activity. 

Success Measure: 

Each attraction detail page displays its name, description, images, category, country, location, estimated visit information, and relevant visitor details. 

Demonstration:   

1. Select an attraction from a listing. 

2. Verify that the detail page opens. 

3. Confirm that all required information is visible. 

4. Return to the attraction list without losing application functionality. 

 

 

MR-4: Search and Filtering 

Requirement: 

The system shall allow users to search for tourism locations by name and filter locations by country and category. 

Success Measure: 

Search results display only matching locations, and category or country filters update the displayed results correctly. 

Demonstration:   

1. Search for a known attraction. 

2. Verify that matching results are displayed. 

3. Apply an activity category filter. 

4. Apply a country filter. 

5. Clear the filters and verify that the complete list returns. 

 

 

MR-5: Interactive Tourism Map 

Requirement: 

The system shall display tourism locations on an interactive map. 

Success Measure: 

The map displays markers for stored attractions, and selecting a marker displays the attraction’s name and basic information. 

Demonstration:   

1. Open the map page. 

2. Verify that tourism locations appear as markers. 

3. Select a marker. 

4. Verify that the correct attraction information is displayed. 

5. Select a link to open the attraction’s detail page. 

 

 

MR-6: User Accounts 

Requirement: 

The system shall allow users to create an account, log in, and log out. 

Success Measure: 

A new user can register with valid information, log in using those credentials, and log out successfully. 

Demonstration:   

1. Create a new account. 

2. Log out. 

3. Log in using the new account. 

4. Verify that the user is identified as logged in. 

5. Log out again. 

6. Verify that protected account features are no longer available. 

 

 

MR-7: Saved Trips or Favorites 

Requirement: 

The system shall allow logged-in users to save and remove tourism locations from a personal trip list. 

Success Measure: 

A logged-in user can save an attraction, view it in the personal trip list, remove it, and see the change after logging back in. 

Demonstration:   

1. Log in. 

2. Open an attraction detail page. 

3. Select “Save to Trip.” 

4. Open the personal trip list. 

5. Verify that the attraction appears. 

6. Remove the attraction. 

7. Verify that it is no longer listed. 

 

 

MR-8: Responsive User Interface 

Requirement: 

The system shall provide a usable interface on desktop, tablet, and mobile screen sizes. 

  

Success Measure: 

The main pages remain readable and functional at desktop, tablet, and mobile resolutions without overlapping content or inaccessible controls. 

Demonstration:   

1. Open the application on a desktop-sized screen. 

2. Resize the browser to a tablet-sized screen. 

3. Resize the browser to a mobile-sized screen. 

4. Verify that navigation, search, attraction details, and trip features remain usable. 

 

 

MR-9: Content Management 

Requirement: 

The system shall allow an authorized administrator to add, edit, and remove tourism locations. 

Success Measure: 

An administrator can create a new attraction, modify its information, and remove it from the public listings. 

Demonstration:   

1. Log in as an administrator. 

2. Add a new tourism location. 

3. Verify that it appears in the public attraction list. 

4. Edit the location’s description. 

5. Verify that the updated description appears. 

6. Delete the location. 

7. Verify that it no longer appears publicly. 

 

 

MR-10: Input Validation 

Requirement: 

The system shall validate required user and administrator inputs before saving information. 

Success Measure: 

The system prevents incomplete or invalid forms from being submitted and provides a visible error message identifying the problem. 

Demonstration:   

1. Submit a registration form with missing required fields. 

2. Verify that the account is not created. 

3. Submit an attraction form with missing information. 

4. Verify that the attraction is not saved. 

5. Submit valid information and verify that it saves successfully. 

 

 

 

Section 2b:  

Stretch requirements will be completed only after the must-have requirements are functional. 

 

 

SR-1: User Reviews and Ratings 

Requirement: 

The system shall allow logged-in users to submit a rating and written review for an attraction. 

  

Success Measure: 

A user can submit one review, view it on the attraction page, and edit or delete their own review. 

  

Demonstration:   

1. Log in. 

2. Open an attraction page. 

3. Submit a rating and review. 

4. Verify that the review appears. 

5. Edit or delete the review. 

 

 

SR-2: Personalized Recommendations 

Requirement: 

The system shall recommend attractions based on a user’s selected interests or saved activities. 

  

Success Measure: 

When a user selects interests such as beaches, hiking, culture, or food, the system displays attractions matching those interests. 

  

Demonstration:   

1. Select one or more interests. 

2. Save the preferences. 

3. Verify that recommended attractions match the selected categories. 

 

 

SR-3: Itinerary Ordering 

Requirement: 

The system shall allow users to organize saved attractions into an ordered itinerary. 

  

Success Measure: 

A user can arrange saved attractions into a sequence and view the itinerary in that order. 

  

Demonstration:   

1. Save several attractions. 

2. Add them to an itinerary. 

3. Reorder the attractions. 

4. Verify that the new order is preserved. 

 

 

SR-4: Weather Information 

Requirement: 

The system shall display current or forecast weather information for supported tourism locations. 

  

Success Measure: 

A user can view weather information for a selected location, including temperature and general conditions. 

  

Demonstration:   

1. Open an attraction or destination page. 

2. View the weather section. 

3. Verify that the displayed location matches the selected destination. 

 

 

SR-5: Accessibility Features 

Requirement: 

The system shall provide accessibility features including descriptive image text, keyboard navigation, readable color contrast, and labeled form controls. 

  

Success Measure: 

The primary pages can be navigated using a keyboard, images contain alternative text, and form controls have meaningful labels. 

  

Demonstration:   

1. Navigate the application without a mouse. 

2. Verify that interactive elements receive focus. 

3. Inspect images for alternative text. 

4. Verify that form fields have visible or programmatic labels. 

 

 

SR-6: Multilingual Content 

Requirement: 

The system shall allow users to switch between English and at least one additional supported language. 

  

Success Measure: 

Selecting a language changes the interface labels and navigation text without breaking the application. 

  

Demonstration:   

1. Open the language selector. 

2. Select the additional language. 

3. Verify that supported interface text changes. 

4. Switch back to English. 

 

 

 

Section 2c:  

Week 

Tasks 

Estimated Hours 

1 

Confirm project scope, identify users, research Pacific tourism platforms 

9 

2 

Finalize requirements and submit requirements specification 

9 

3 

Design database schema and create entity relationship diagram 

9 

4 

Create wireframes and user interface prototype 

9 

5 

Set up repository, development environment, and application structure 

9 

6 

Implement database and backend models 

9 

7 

Implement country and attraction browsing 

9 

8 

Implement attraction detail pages and search/filtering 

9 

9 

Implement interactive map functionality 

9 

10 

Implement user registration, login, and logout 

9 

11 

Implement saved trips or favorites 

9 

12 

Implement administrator content management 

9 

13 

Complete testing, accessibility review, and responsive design fixes 

9 

14 

Final demonstration, documentation, deployment, and presentation preparation 

9 

 

 

 

Section 3: Design Overview of the Product. 

Workflow:  

 

 

 

Resources: 

 

 

 

Data at Rest: 

The application will store data in a database. 

Likely database entities include: 

users 

countries 

destinations 

attractions 

categories 

saved_trips 

saved_trip_items 

reviews 

administrator_accounts 

User data may include: 

Name 

Email address 

Encrypted password 

Account role 

Saved attractions 

Itinerary information 

Reviews 

Tourism data may include: 

Attraction name 

Country 

Description 

Category 

Address 

Latitude and longitude 

Image URL 

Visitor information 

Passwords must not be stored as plain text. They should be securely hashed. 

 

 

Data on the Wire:  

The frontend will communicate with the backend using HTTP requests, such as: 

GET requests for countries, attractions, categories, and map data. 

POST requests for registration, login, saved trips, reviews, and new attractions. 

PUT or PATCH requests for editing profiles or tourism locations. 

DELETE requests for removing saved attractions or administrator-managed content. 

The backend will validate requests before reading or changing database records. 

 

 

Data State: 

Main attraction data flow: 
 
Saved-trip data flow: 

 

 

HMI/HCI/GUI: 

The application will include the following primary screens: 

Home page 

Country selection page 

Country detail page 

Attraction listing page 

Attraction detail page 

Search and filter interface 

Interactive map page 

Login and registration pages 

Personal saved-trip page 

Administrator dashboard 

The interface will use consistent navigation, readable typography, clear buttons, accessible form labels, and responsive layouts. 

A basic prototype should show: 

The application header and navigation. 

A country selection area. 

Featured attraction cards. 

Search and filter controls. 

A map section. 

A saved-trip button. 

 
 

 

Section 4: Verification: 

Demo:  

The final demonstration will use prepared sample data for Fiji, Samoa, and American Samoa. 

The demonstration will show: 

Opening the home page. 

Selecting a country. 

Browsing attractions. 

Searching and filtering attractions. 

Opening an attraction detail page. 

Viewing an attraction on the map. 

Creating and logging into an account. 

Saving an attraction to a personal trip list. 

Logging in as an administrator. 

Adding, editing, and deleting an attraction. 

Testing the interface on a mobile-sized screen. 

 

Testing: 

Each requirement will be verified using functional testing. A requirement will be considered complete only when the expected behavior can be demonstrated through the running application. 

Requirement 

Verification Method 

Acceptable Result 

MR-1 

Select each country 

Correct country information appears 

MR-2 

Open country attraction listings 

Correct attractions and required fields appear 

MR-3 

Open attraction details 

Complete attraction information is displayed 

MR-4 

Search and apply filters 

Results accurately match search and filter selections 

MR-5 

Select map markers 

Correct attraction information appears 

MR-6 

Register, log in, and log out 

Account actions work with valid credentials 

MR-7 

Save and remove attractions 

Personal trip list updates correctly 

MR-8 

Test multiple screen sizes 

Main functions remain usable 

MR-9 

Perform administrator CRUD actions 

Public content reflects administrator changes 

MR-10 

Submit invalid forms 

Invalid data is rejected with a useful message 

 

A requirement will not be considered fulfilled if: 

The feature only exists in source code but cannot be demonstrated. 

The feature works only for one hard-coded example. 

The feature produces incorrect or incomplete results. 

The feature causes an error during normal use. 

Required data is lost after refreshing or logging back in. 

 

 

 

Sources/Citation/Resources Links:  

Fiji Tourism. “Official Fiji Tourism Website.” Used for destination descriptions, attractions, and tourism information. https://www.fiji.travel/ 

Samoa Tourism Authority. “Official Samoa Tourism Website.” Used for Samoa destination and attraction information. https://www.samoa.travel/ 

American Samoa Visitors Bureau. “Official American Samoa Tourism Website.” Used for American Samoa destination and attraction information. https://www.americansamoa.travel/ 

OpenStreetMap. Used as the source of map data and geographic locations displayed in the application. https://www.openstreetmap.org/ 

Leaflet. “Leaflet Documentation.” Used to implement the interactive tourism map and location markers. https://leafletjs.com/ 

React. “React Documentation.” Used to design and implement the frontend user interface. https://react.dev/ 

PostgreSQL. “PostgreSQL Documentation.” Used to design and implement the application database. https://www.postgresql.org/docs/ 

OWASP Foundation. “Authentication Cheat Sheet.” Used to guide secure account registration, login, password handling, and authentication practices. https://owasp.org/www-project-authentication-cheat-sheet/ 

 