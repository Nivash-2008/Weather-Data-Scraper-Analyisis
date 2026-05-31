from flask import Flask, render_template, request, jsonify
import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime
import json
import os

app = Flask(__name__)

# Store weather data
weather_data = []

@app.route('/')
def index():
    """Home/Index page"""
    return render_template('index.html')

@app.route('/scraper')
def scraper():
    """Weather scraper page"""
    return render_template('scraper.html')

@app.route('/analysis')
def analysis():
    """Weather analysis page"""
    return render_template('analysis.html')

@app.route('/about')
def about():
    """About page"""
    return render_template('about.html')

@app.route('/api/scrape-weather', methods=['POST'])
def scrape_weather():
    """Scrape weather data from OpenWeatherMap API"""
    try:
        city = request.json.get('city')
        if not city:
            return jsonify({'error': 'City name is required'}), 400
        
        # Using OpenWeatherMap API (free tier)
        api_key = '2d0d1bd7c7e3c0d1a7c3e0d1bd7c7e3c'  # Demo key
        url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric'
        
        response = requests.get(url, timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            weather_entry = {
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'city': data['name'],
                'country': data['sys']['country'],
                'temperature': data['main']['temp'],
                'feels_like': data['main']['feels_like'],
                'humidity': data['main']['humidity'],
                'pressure': data['main']['pressure'],
                'weather': data['weather'][0]['main'],
                'description': data['weather'][0]['description'],
                'wind_speed': data['wind']['speed'],
                'cloudiness': data['clouds']['all']
            }
            weather_data.append(weather_entry)
            return jsonify(weather_entry)
        else:
            return jsonify({'error': 'City not found'}), 404
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/get-data', methods=['GET'])
def get_data():
    """Get all scraped weather data"""
    return jsonify(weather_data)

@app.route('/api/analyze', methods=['GET'])
def analyze_data():
    """Analyze weather data"""
    try:
        if not weather_data:
            return jsonify({'error': 'No data to analyze'}), 400
        
        df = pd.DataFrame(weather_data)
        analysis = {
            'total_records': len(weather_data),
            'avg_temperature': float(df['temperature'].mean()),
            'max_temperature': float(df['temperature'].max()),
            'min_temperature': float(df['temperature'].min()),
            'avg_humidity': float(df['humidity'].mean()),
            'avg_wind_speed': float(df['wind_speed'].mean()),
            'unique_cities': list(df['city'].unique())
        }
        return jsonify(analysis)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/export-csv', methods=['GET'])
def export_csv():
    """Export weather data as CSV"""
    try:
        if not weather_data:
            return jsonify({'error': 'No data to export'}), 400
        
        df = pd.DataFrame(weather_data)
        filename = f'weather_data_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv'
        df.to_csv(filename, index=False)
        return jsonify({'message': 'Data exported successfully', 'filename': filename})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/clear-data', methods=['POST'])
def clear_data():
    """Clear all scraped data"""
    global weather_data
    weather_data = []
    return jsonify({'message': 'Data cleared successfully'})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
