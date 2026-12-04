# CP317
# Carco E-Store

Carco is an automotive performance-parts e-commerce prototype developed for CP317A Software Engineering.

The application allows customers to browse performance products, find parts that fit their vehicle, view product information, manage a shopping cart, and track orders. Administrator features include product management and daily/monthly sales reporting. The system also includes accessibility settings, a guided site tour, and privacy/data-retention functionality.

## Requirements

- Python 3
- Tkinter
- SQLite

The project uses Python's standard library and does not require additional pip packages.

## Running the Application

1. Download or clone the repository.
2. Open Terminal or Command Prompt.
3. Navigate to the project folder.
4. Run:

   `python3 app.py`

   On Windows, use:

   `python app.py`

5. When prompted:

   `Newer (1) or older (2) functions:`

   enter:

   `1`

   to launch the current graphical version of Carco.

The application automatically creates the SQLite database from `carco-db/database.sql` if the database file is missing.

## Main Features

- Browse and filter automotive products
- Search for compatible parts using vehicle information
- View product descriptions, pricing, availability, and fitment
- Add products to the shopping cart
- Calculate subtotal and Ontario HST
- Track orders through Confirmed, Processing, Shipping, and Delivered
- Administrator product management
- Daily and monthly sales reports
- Guided site tour
- Light and dark themes
- High-contrast mode
- Adjustable font sizing
- Data-retention and breach-notification utilities

## Admin Access

To access **Admin Options**, use:

`cp317carco`

Admin access is disabled after three unsuccessful password attempts during the current application session.

## Database

The SQLite database is stored at:

`carco-db/carco.db`

The database schema and seed data are stored at:

`carco-db/database.sql`

The database contains product, vehicle, fitment, user, cart, order, and sales information used by the application.

## Running the Tests

From the project directory, run:

`python3 test_app.py`

`python3 test_fr7.py`

`python3 test_sales_reports.py`

`python3 test_fr10.py`

`python3 test_connection.py`

On Windows, replace `python3` with `python`.

Some tests create or modify local database records. Run the tests on a development copy of the project rather than a production database.

## Project Structure

- `app.py` — main Tkinter application and user interface
- `services.py` — application/business logic
- `db.py` — SQLite data-access functions
- `accessibility.py` — accessibility preferences and theme configuration
- `fr10.py` — data-retention and breach-notification functionality
- `carco-db/database.sql` — database schema and seed data
- `carco-db/carco.db` — SQLite database
- `test_app.py` — product and administrator tests
- `test_fr7.py` — order-tracking tests
- `test_sales_reports.py` — sales-report testing
- `test_fr10.py` — privacy and breach-notification tests

## Course Project

CP317A – Software Engineering  
Group 5 – Carco
