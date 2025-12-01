# UNESCO Tracker

A Django-based application to track your visits to UNESCO World Heritage sites. View sites on an interactive map, filter by country, mark them as "Visited" or "Want to Visit", and see your travel metrics.

## Features

-   **Interactive Map:** View all UNESCO World Heritage sites on a global map with color-coded markers (Green for visited, Gold for want to visit).
-   **Search & Filter:** Find sites by name, and **filter sites by country**.
-   **User Tracking:** Create an account to track sites you have visited or want to visit.
-   **Metrics Dashboard:** View statistics on your travels, including total sites visited and breakdowns by country and region.
-   **Responsive Design:** Works on desktop and mobile.

## Prerequisites

-   Python 3.8 or higher
-   pip (Python package manager)

## Installation & Setup

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd heritage_tracker
    ```

2.  **Create and activate a virtual environment (optional but recommended):**
    ```bash
    python3 -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Apply database migrations:**
    ```bash
    python3 manage.py migrate
    ```

5.  **Import Data:**
    The application needs the UNESCO sites data to function.

    First, download the dataset CSV:
    ```bash
    curl -o whc-sites-2021.csv "https://gist.githubusercontent.com/jawj/01c21d04531570cf0206d67748f240d3/raw/e5e2d7a847e5ca62a7d6050293cfe1e6af30ff06/whc-sites-2021.csv"
    ```

    Then, run the management command to import the sites:
    ```bash
    python3 manage.py import_sites
    ```

6.  **Create a Superuser (Optional):**
    To access the Django admin interface:
    ```bash
    python3 manage.py createsuperuser
    ```

## Running the Application

1.  **Start the development server:**
    ```bash
    python3 manage.py runserver
    ```

2.  **Access the site:**
    Open your web browser and go to `http://127.0.0.1:8000/`.

## Usage

-   **Sign Up/Login:** Click "Sign Up" to create an account, or "Login" if you already have one.
-   **Map:** Click markers to see site details and update your status. Markers will change color based on status (Green = Visited, Gold = Want to Visit).
-   **Filter:** Use the sidebar to search for sites by name or use the **Country Filter** dropdown to see sites for a specific country.
-   **Metrics:** Once logged in, a metrics dashboard will appear below the map showing your progress.

## Tech Stack

-   **Backend:** Django, Python
-   **Frontend:** HTML, Bootstrap 5, Leaflet.js (Map)
-   **Database:** SQLite (default)
