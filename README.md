# Grama Bazaar Arbitrage Engine

## Project Overview
Small-scale farmers in Karnataka typically sell their harvest at the nearest local market. However, market prices can fluctuate significantly between nearby markets. The Grama Bazaar Arbitrage Engine is a Geospatial Arbitrage Insight Hub that helps farmers identify the most profitable markets by calculating "True Net Profit," accounting for transportation costs and market fees.

## Features
- **BigQuery Ingestion**: Standardized price data from various markets.
- **Arbitrage Logic**: Real-time calculation of Net Profit: `(Market Price * Quantity) - (Distance * Fuel Rate) - Market Entry Fee`.
- **Looker Visualization**: Interactive dashboard with Profit Heatmaps and "Top 3 Most Profitable Markets" recommendations.
- **Unit Standardization**: Automatically converts "Bags" and "Quintals" to a standard KG unit.

## Data Structure
- `market_prices.csv`: Daily price data for different crops and units.
- `market_registry.csv`: Information about markets, including geographic coordinates and entry fees.
- `distance_matrix.csv`: Distance data from origin villages to markets.
- `grama_bazaar.lkml`: LookML model for Looker integration.

## How to Use
1. **BigQuery**: Load the CSV files into BigQuery and create the `Arbitrage_Insights` view using the provided SQL logic.
2. **Looker Studio**: Connect to the BigQuery view and create the dashboard using the recommended charts and parameters.
3. **Parameters**: Users can adjust `Harvest Quantity` and `Fuel Rate` to get personalized profit insights.
