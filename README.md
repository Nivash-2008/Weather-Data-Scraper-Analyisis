# Weather Data Scraper & Analyzer

A complete web application for scraping, analyzing, and visualizing weather data from around the world.

## Features

- 🌍 **Real-time Weather Scraping**: Fetch current weather data for any city worldwide
- 📊 **Comprehensive Analysis**: Analyze temperature, humidity, pressure, wind speed, and more
- 💾 **Data Export**: Export collected data to CSV format
- 📈 **Statistics Dashboard**: View aggregated statistics and insights
- 🎨 **User-friendly Interface**: Intuitive web-based UI for easy navigation
- 🔗 **Proper Navigation**: Complete index page with navigation to all sections

## Directory Structure

```
Weather Data Scraper & Analyzer/
├── app.py                    # Main Flask application
├── requirements.txt          # Python dependencies
├── README.md                 # This file
├── templates/                # HTML templates
│   ├── base.html            # Base template with navigation
│   ├── index.html           # Home page
│   ├── scraper.html         # Weather scraper interface
│   ├── analysis.html        # Data analysis page
│   └── about.html           # About page
└── static/                   # Static files
    ├── css/
    │   └── style.css        # All styling
    └── js/
        ├── script.js        # General utilities
        ├── scraper.js       # Scraper page functionality
        └── analysis.js      # Analysis page functionality
```

## Installation & Setup

### 1. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Application
```bash
python app.py
```

### 3. Access the Application
Open your browser and navigate to:
```
http://localhost:5000
```

## Usage Guide

### Home Page (Index)
- Welcome page with project overview
- Quick access buttons to Scraper and Analysis
- Feature highlights
- Quick start guide

### Navigation
The application has a sticky navigation bar at the top with links to:
- **Home** - Main index page
- **Scraper** - Weather data scraping interface
- **Analysis** - Data analysis and statistics
- **About** - Project information and API documentation

### Scraper Page
1. Enter a city name in the input field
2. Click "Scrape Weather" button or press Enter
3. Weather data will be fetched and displayed in the table
4. Repeat for multiple cities to build your dataset
5. Use "Export to CSV" to download data
6. Use "Clear All Data" to reset the data

### Analysis Page
1. View statistics and metrics for scraped data
2. See average, max, and min temperatures
3. View humidity and wind speed analysis
4. See list of unique cities analyzed
5. Detailed analysis summary with all metrics

### About Page
- Project overview and features
- Technology stack information
- How to use guide
- Complete API endpoint documentation
- Requirements and setup instructions

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Home/Index page |
| `/scraper` | GET | Weather scraper page |
| `/analysis` | GET | Data analysis page |
| `/about` | GET | About page |
| `/api/scrape-weather` | POST | Scrape weather data for a city |
| `/api/get-data` | GET | Get all scraped weather data |
| `/api/analyze` | GET | Get analysis of weather data |
| `/api/export-csv` | GET | Export data to CSV file |
| `/api/clear-data` | POST | Clear all collected data |

## Technology Stack

### Backend
- Python 3.8+
- Flask Web Framework
- Requests Library
- Pandas for Data Analysis

### Frontend
- HTML5
- CSS3
- JavaScript (Vanilla)
- Fetch API

### Data Source
- OpenWeatherMap API (Free Tier)

## Requirements

- Python 3.8 or higher
- Flask framework
- Pandas library
- Requests library
- Modern web browser (Chrome, Firefox, Safari, Edge, etc.)

## Features Detailed

### Weather Data Collection
- Search weather for any city
- Real-time data from OpenWeatherMap API
- Multiple parameters tracked:
  - Temperature
  - Feels like temperature
  - Humidity
  - Atmospheric pressure
  - Weather conditions
  - Wind speed
  - Cloud coverage

### Data Analysis
- Total records count
- Average temperature calculation
- Maximum and minimum temperatures
- Average humidity levels
- Average wind speed
- List of unique cities analyzed
- Timestamp tracking for all entries

### Data Management
- Persistent data storage during session
- View all scraped data in table format
- Export to CSV for external analysis
- Clear all data with one click

## Browser Compatibility

- Chrome (Latest)
- Firefox (Latest)
- Safari (Latest)
- Microsoft Edge (Latest)

## Responsive Design

The application is fully responsive and works on:
- Desktop computers
- Tablets
- Mobile devices

## Notes

- Data is stored in memory and will be cleared when the application restarts
- For production use, consider implementing database storage
- The free tier OpenWeatherMap API has rate limiting
- All timestamps are in your local timezone

## Future Enhancements

- Database integration for persistent storage
- Historical data tracking
- Weather forecasting
- Advanced data visualization (charts/graphs)
- User authentication
- API rate limiting handling
- Multiple weather data sources

## Support

For issues or questions, please refer to the About page for detailed API documentation.

## License

This project is open source and available for educational and personal use.

---

**Enjoy analyzing weather data!** 🌤️
