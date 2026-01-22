# 💱 Currency Exchange Rate Tracker

A simple, efficient Python-based currency exchange rate tracker that fetches real-time data from a free API and presents it in a clean, readable format.

## 🚀 Features
- **Real-time Data**: Fetches the latest exchange rates using the [ExchangeRate-API](https://www.exchangerate-api.com/).
- **Lightweight**: Zero external dependencies (uses built-in `urllib` and `json`).
- **Formatted Output**: Displays rates in a clear, sorted table.
- **Support for 160+ Currencies**: Comprehensive global coverage.

---

## 🏗️ Software Development Life Cycle (SDLC)

This project followed a streamlined **Agile SDLC** approach:

### 1. Planning & Requirement Analysis
- **Goal**: Create a tool to view global exchange rates.
- **Constraints**: Must use a free API, run in Python, and require no complex setup.
- **Tech Stack**: Python 3.x, ExchangeRate-API (V4).

### 2. Design
- **Architecture**: A single-module script designed for modularity.
- **Components**:
    - `get_exchange_rates`: Handles API communication and JSON parsing.
    - `display_rates`: Handles data transformation and terminal UI formatting.
- **UI Design**: Clean CLI table with header and footer summaries.

### 3. Implementation (Development)
- Developed the Python script `exchange_rates.py`.
- Implemented robust error handling for network requests and JSON decoding.
- Focused on the "Base USD" logic with flexibility for expansion.

### 4. Testing
- **Unit Testing**: Verified API response integrity.
- **Integration Testing**: Confirmed the script correctly formats data from the live endpoint.
- **Edge Case Handling**: Verified behavior during network failures or invalid statuses.

### 5. Deployment & Maintenance
- **Version Control**: Initialized with Git for tracking.
- **Documentation**: Comprehensive README for user guidance.
- **Maintenance**: The code is structured to allow easy swapping of API providers if needed.

---

## 🛠️ Requirements
- **Python 3.6+**

## 🏃 Getting Started

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd exchangerate_py
   ```

2. **Run the program**:
   ```bash
   python3 exchange_rates.py
   ```

## 📄 License
This project is open-source and available under the MIT License.
