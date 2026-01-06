# Fridge Temperature Monitoring System

A Django-based application for monitoring real-time temperature and humidity data from fridges and freezers. Features a modern, responsive dashboard with interactive charts.

## Features

- **Real-time Monitoring**: Live dashboard showing current temperature and status for all connected devices.
- **Interactive Charts**: Visual history of temperature fluctuations over the last 24 hours using Chart.js.
- **Unified Device Management**: Support for multiple device types (Fridges, Freezers) with specific monitoring logic.
- **Alert System**: (Backend support) Tracking for temperature alerts and door events.
- **Dummy Data Generator**: Built-in command to simulate realistic sensor data for testing.

## Tech Stack

- **Backend**: Django 6.0, Django REST Framework
- **Database**: PostgreSQL
- **Frontend**: HTML5, Vanilla CSS, Chart.js
- **Development**: python-dotenv for configuration

## Setup & Installation

1.  **Clone the repository**
2.  **Create a virtual environment**:
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```
3.  **Install dependencies**:
    ```bash
    pip install -r backend/requirements.txt
    ```
4.  **Configure Environment**:
    Copy `backend/.env.example` to `backend/.env` and update the values:
    ```bash
    cp backend/.env.example backend/.env
    ```
5.  **Initialize Database**:
    ```bash
    cd backend
    python manage.py makemigrations tracker
    python manage.py migrate
    ```

## Usage

### Generating Test Data

Populate the database with 24 hours of simulated reading data:

```bash
python manage.py generate_dummy_data
```

### Running the Server

Start the Django development server:

```bash
python manage.py runserver
```

Visit the dashboard at [http://localhost:8000/](http://localhost:8000/).

### API Endpoints

- Devices: `/api/devices/`
- Readings: `/api/readings/`
- Alerts: `/api/alerts/`
