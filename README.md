

Parcel Tracking and Management System

""

1. PROJECT DESCRIPTION

""

Swift Arrow Couriers is a simple Python parcel tracking and management
system developed for a courier company.

The system allows authorized staff to:

* Log into the tracking window using a username and password.
* Search for a parcel using its tracking code.
* Search for parcels going to a particular city.
* Search for parcels with a particular delivery status.
* Add a new parcel.
* Update an existing parcel.
* Delete a parcel.
* Save parcel information so that it is available when the program is
  opened again.

The project is designed as a Python package rather than putting the
entire program into one file.

"""

2. PROJECT STRUCTURE

"""

swift_arrow/
|
|-- main.py
|-- README.txt
|-- parcels.json
|
|-- courier/
|
|-- **init**.py
|-- auth.py
|-- cache.py
|-- database.py
|-- indexes.py
|-- parcels.py
|-- responses.py

# main.py

This is the main entry point of the application.

It displays the tracking window, receives commands from the user and
calls functions from the courier package.

It contains the main program loop.

# courier/**init**.py

This file marks the courier folder as a Python package.

# courier/auth.py

This module handles user authentication.

It stores the registered usernames, password hashes and user roles.

The system has two roles:

* Station Master
* Clerk

The Station Master has permission to delete parcels, while Clerks do
not have permission to delete parcels.

# courier/database.py

This module handles saving and loading parcel information.

It reads parcel information from parcels.json and writes updated parcel
information back to the same file.

If parcels.json does not exist, the program starts with an empty parcel
list instead of crashing.

If the JSON file is damaged or cannot be read, the program handles the
problem and starts with an empty list.

# courier/parcels.py

This module contains the main parcel operations.

It handles:

* Finding a parcel.
* Finding parcels by city.
* Finding parcels by status.
* Adding parcels.
* Updating parcels.
* Deleting parcels.

# courier/indexes.py

This module creates indexes that make parcel searching faster.

The system creates indexes for:

* Tracking code
* Destination city
* Parcel status

The tracking-code index allows the program to locate a parcel without
checking every parcel in the large dataset.

# courier/cache.py

This module manages the small in-memory cache.

The cache stores up to 10 recent search results.

If the same city search is requested again, the program can return the
previous result from the cache instead of performing the search again.

The cache is cleared when parcel information changes so that old
results are not returned.

# courier/responses.py

This module provides the standard response codes used by the system.

The main response codes are:

200 - Successful request
201 - Parcel created successfully
400 - Bad request
401 - Invalid username or password
403 - User does not have permission
404 - Parcel was not found

# parcels.json

This file is the persistent parcel ledger.

Parcel information is stored as JSON so that the data remains available
after the program is closed and started again.

---

3. HOW TO RUN THE PROGRAM

---

1. Make sure Python is installed on your computer.

2. Open a terminal in the project folder.

3. Run:

   py main.py

The program will open the Swift Arrow tracking window.

---

4. LOGIN

---

The program requires a username and password.

Example:

Username: kemi_dispatch
Password: parcels4kemi

Another example:

Username: oga_musty
Password: stationmaster1

The system identifies the user's role after successful login.

---

5. AVAILABLE COMMANDS

---

GET parcel <tracking_code>

Used to find one parcel.

Example:

GET parcel SA-4861163-AY

GET parcels to <city>

Used to find parcels going to a particular city.

Example:

GET parcels to Kano

GET parcels out

Used to find parcels whose status is "out for delivery".

POST parcel

Used to create a new parcel.

The program will ask for the parcel information one field at a time.

PUT parcel <tracking_code>

Used to update an existing parcel.

Example:

PUT parcel SA-4861163-AY

Press ENTER when asked for a field if the existing value should remain
unchanged.

DELETE parcel <tracking_code>

Used to delete a parcel.

Example:

DELETE parcel SA-4861163-AY

Only the Station Master can delete parcels.

CLOSE

Closes the tracking window.

---

6. DATA PERSISTENCE

---

The parcel information is stored in parcels.json.

When the program starts:

```
main.py
   |
   v
database.py
   |
   v
parcels.json
   |
   v
parcel data
```

When a parcel is added, updated or deleted, the changes are saved back
to parcels.json.

This means that the information does not disappear when the program
is closed.

---

7. INDEXING

---

The project uses indexes to make searching more efficient.

The main tracking-code index works like a dictionary:

```
tracking code -> parcel
```

For example:

```
SA-4861163-AY -> parcel information
```

Instead of checking every parcel in the ledger, the program can use the
tracking code as a key to locate the required parcel.

A city index is also created:

```
city -> list of parcels
```

For example:

```
kano -> [parcel, parcel, parcel]
```

A status index is also created:

```
status -> list of parcels
```

For example:

```
out for delivery -> [parcel, parcel, parcel]
```

The indexes are created when the program starts from the information
stored in parcels.json.

---

8. CACHE

---

The project contains a small cache for recent city searches.

The cache stores up to 10 recent results.

For example, if the user enters:

```
GET parcels to Kano
```

the system searches the city index and stores the result in the cache.

If the user enters the same request again, the system can retrieve the
result from the cache.

When parcel information changes, the cache is cleared to prevent stale
information from being displayed.

---

9. AUTHENTICATION AND ROLES

---

The authentication system uses usernames and passwords.

Passwords are converted into SHA-256 hashes before comparison.

The system does not need to compare a readable password with the
stored password hash.

After successful login, the system returns the user's username and
role.

There are two roles:

## Station Master

Can perform normal parcel operations and delete parcels.

## Clerk

Can perform normal parcel operations but cannot delete parcels.

If a Clerk attempts to delete a parcel, the system returns:

```
403 - Clerks may not delete parcels.
```

---

10. ERROR HANDLING

---

The program attempts to handle common errors without crashing.

Examples include:

* Empty commands.
* Unknown commands.
* Invalid usernames or passwords.
* Missing tracking codes.
* Non-existing parcels.
* Invalid weight values.
* Duplicate tracking codes.
* Missing parcels.json.
* Corrupted JSON data.
* Unauthorized delete operations.

The system uses response codes to make errors easy to understand.

Example:

```
404 - There is no parcel SA-123456.
```

---

11. IMPORT STRUCTURE

---

The project uses a package called courier.

main.py imports functionality from different modules in the package.

Examples include:

```
from courier import auth
```

and:

```
from courier.database import parcels_load, parcels_save
```

The first style imports a module, while the second imports specific
functions from a module.

This keeps the project organized and makes each module responsible for
a clear task.

---

12. DESIGN PRINCIPLE

---

The project follows a simple separation-of-responsibilities approach.

Authentication is handled by auth.py.

Parcel operations are handled by parcels.py.

Data storage is handled by database.py.

Searching indexes are handled by indexes.py.

Caching is handled by cache.py.

Response messages are handled by responses.py.

The main.py file acts as the tracking window that connects these
different parts together.

This makes the project easier to understand, test and maintain than
putting all the code into one large Python file.

---

13. IMPORTANT NOTES

---

Do not delete parcels.json if you want to keep the current parcel data.

If parcels.json is missing, the program will start with an empty ledger.

The program should always be started from the project root:

```
py main.py
```

Do not run the individual files inside the courier folder directly.

---

14. AUTHOR

---

Project: Swift Arrow Couriers
Language: Python
Project Type: Parcel Tracking and Management System

End of README
