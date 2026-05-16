# Grama Bazaar Arbitrage Engine

## Project Overview
Small-scale farmers in Karnataka typically sell their harvest at the nearest local market. However, market prices can fluctuate significantly between nearby markets. The Grama Bazaar Arbitrage Engine is a Geospatial Arbitrage Insight Hub that helps farmers identify the most profitable markets by calculating "True Net Profit," accounting for transportation costs and market fees.

## Features
- **BigQuery Ingestion**: Standardized price data from various markets.
- **Arbitrage Logic**: Real-time calculation of Net Profit: `(Market Price * Quantity) - (Distance * Fuel Rate) - Market Entry Fee`.
- **Looker Visualization**: Interactive dashboard with Profit Heatmaps and "Top 3 Most Profitable Markets" recommendations.
- **Unit Standardization**: Automatically converts "Bags" and "Quintals" to a standard KG unit.

## Dashboard Visualization
The interactive dashboard for this project is hosted on Looker Studio. It provides real-time arbitrage insights, profit heatmaps, and market recommendations.

### [View Interactive Dashboard Here](https://datastudio.google.com/reporting/ec6a94b0-4411-44d0-ae7c-77c4c27a0716)

### Features shown in the Dashboard:
- **Geospatial Profit Heatmap**: Visualizes the most profitable markets based on the farmer's location.
- **Top 3 Recommendations**: Dynamically ranks markets by "True Net Profit."
- **Cost Analysis**: Breakdown of transportation costs vs. market fees.
- **Price Trends**: Historical price analysis for selected crops.

---

## Data Structure
- `market_prices.csv`: Daily price data for different crops and units.
- `market_registry.csv`: Information about markets, including geographic coordinates and entry fees.
- `distance_matrix.csv`: Distance data from origin villages to markets.
- `grama_bazaar.lkml`: LookML model for Looker integration.

## How to Use
1. **BigQuery**: Load the CSV files into BigQuery and create the `Arbitrage_Insights` view using the provided SQL logic.
2. **Looker Studio**: Connect to the BigQuery view and create the dashboard using the recommended charts and parameters.
3. **Parameters**: Users can adjust `Harvest Quantity` and `Fuel Rate` to get personalized profit insights.
